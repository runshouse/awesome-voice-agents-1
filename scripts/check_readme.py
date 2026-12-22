#!/usr/bin/env python3
"""Check README.md and README.vi.md against the rules in CONTRIBUTING.md.

    python3 scripts/check_readme.py            format checks only (no network)
    python3 scripts/check_readme.py --github   also ask GitHub and Hugging Face whether each
                                               linked repository, model or dataset still exists

Exits 1 when it finds a problem. Repositories without a push in 18 months are reported
as warnings only: a few older projects stay on purpose.

README.vi.md is a Vietnamese guide, not a full copy: its Vietnamese section must list the
same entries, in the same order, as the Vietnamese section of README.md. Only the
descriptions differ.
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# file -> (table header, contents heading, Vietnamese section heading)
FILES = {
    "README.md": ("| Name | Stars | License | Description |", "## Contents", "## Vietnamese voice"),
    "README.vi.md": ("| Tên | Sao | Giấy phép | Mô tả |", "## Mục lục", "## Giọng nói tiếng Việt"),
}
STALE_DAYS = 548  # about 18 months
# Labels that mean the same as one CONTRIBUTING.md defines -> the one to use.
LICENSE_LABELS = {
    "custom": "Other", "proprietary": "Commercial", "paid": "Commercial", "noassertion": "Other",
    "none": "Not stated", "unknown": "Not stated", "unlicensed": "Not stated", "n/a": "–", "-": "–",
}
GITHUB_REPO = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")
# A model or dataset page, not a Space, course or doc.
HF_REPO = re.compile(r"https://huggingface\.co/(?!spaces/|learn/|docs/|blog/)(datasets/)?([\w.-]+/[\w.-]+)")

errors: list[str] = []
warnings: list[str] = []


def error(file: str, line: int, msg: str) -> None:
    errors.append(f"{file}:{line}: {msg}")


def slug(heading: str) -> str:
    """GitHub's heading anchor: lowercase, drop punctuation except - and _, spaces to -."""
    s = re.sub(r"[^\w\- ]", "", heading.strip().lower())
    return s.replace(" ", "-")


def split_row(row: str) -> list[str]:
    return [c.strip() for c in row.strip().strip("|").split(" | ")]


def check_format(file: str, lines: list[str]) -> list[tuple]:
    """Return (line number, url, name cell, stars cell, license cell) for every entry row."""
    header = FILES[file][0]
    entries = []
    seen: dict[str, int] = {}
    in_table = in_code = False
    for n, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        if line == header:
            in_table = True
            continue
        if in_table and line.startswith("| :---"):
            continue
        if in_table and not line.startswith("|"):
            in_table = False
        if not in_table:
            continue

        cells = split_row(line)
        if len(cells) != 4:
            error(file, n, f"expected 4 cells ({header.strip('| ')}), found {len(cells)}")
            continue
        name, stars, lic, desc = cells
        m = re.fullmatch(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", name)
        if not m:
            error(file, n, "Name must be a single link: [Name](https://...)")
            continue
        url = m.group(2)

        if url in seen:
            error(file, n, f"duplicate entry, first listed on line {seen[url]}: {url}")
        seen[url] = n

        gh = GITHUB_REPO.fullmatch(url)
        if gh:
            want = f"![GitHub stars](https://badgen.net/github/stars/{gh.group(1)})"
            if stars != want:
                error(file, n, f"Stars must be {want}")
        elif HF_REPO.fullmatch(url):
            if stars != "Hugging Face":
                error(file, n, "Stars must be 'Hugging Face' for a Hugging Face model or dataset")
        elif stars != "–":
            error(file, n, "Stars must be '–' for a link outside GitHub and Hugging Face")

        if not lic:
            error(file, n, "License must not be empty ('–' for docs and articles, 'Commercial' for paid services)")
        elif lic.lower() in LICENSE_LABELS:
            error(file, n, f"License: use '{LICENSE_LABELS[lic.lower()]}' instead of '{lic}'")
        if not desc:
            error(file, n, "Description must not be empty")
        elif not desc.endswith("."):
            error(file, n, "Description must end with a period")
        entries.append((n, url, name, stars, lic))
    return entries


def check_toc(file: str, lines: list[str]) -> None:
    contents = FILES[file][1]
    headings = []
    in_code = False
    for line in lines:
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^#{2,3} ", line) and line != contents:
            headings.append(slug(line.lstrip("#")))
    try:
        start = lines.index(contents)
    except ValueError:
        errors.append(f"{file}: missing '{contents}' section")
        return
    toc = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        m = re.match(r"^\s*- \[[^\]]+\]\(#([^)]+)\)", line)
        if m:
            toc.append(m.group(1))
    if toc != headings:
        missing = [h for h in headings if h not in toc]
        extra = [t for t in toc if t not in headings]
        detail = []
        if missing:
            detail.append("missing: " + ", ".join(missing))
        if extra:
            detail.append("no such heading: " + ", ".join(extra))
        if not detail:
            detail.append("order differs from the headings")
        errors.append(f"{file}: '{contents}' does not match the headings (" + "; ".join(detail) + ")")


def section_rows(file: str, lines: list[str], entries: list[tuple]) -> list[tuple]:
    """(name, stars, license) of the entries in the file's Vietnamese section."""
    heading = FILES[file][2]
    try:
        start = lines.index(heading) + 1
    except ValueError:
        errors.append(f"{file}: missing '{heading}' section")
        return []
    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
    return [(name, stars, lic) for n, _, name, stars, lic in entries if start < n <= end]


def check_sync(en: list[tuple], vi: list[tuple]) -> None:
    if en == vi:
        return
    en_only = [r[0] for r in en if r not in vi]
    vi_only = [r[0] for r in vi if r not in en]
    detail = []
    if en_only:
        detail.append("only in README.md: " + ", ".join(en_only))
    if vi_only:
        detail.append("only in README.vi.md: " + ", ".join(vi_only))
    if not detail:
        detail.append("same entries in a different order")
    errors.append("README.vi.md: the Vietnamese section must list the same entries as README.md, "
                  "with the same Name, Stars and License (" + "; ".join(detail) + ")")


def fetch(url: str, token: str | None) -> tuple[int, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "awesome-voice-agents-check"})
    if token and url.startswith("https://api.github.com/"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, {}
    except (urllib.error.URLError, TimeoutError) as e:
        return 0, {"error": str(getattr(e, "reason", e))}


def check_remote(entries: list[tuple]) -> None:
    """Every entry of README.md; README.vi.md only repeats some of them."""
    token = os.environ.get("GITHUB_TOKEN")
    now = datetime.datetime.now(datetime.timezone.utc)
    for n, url, *_ in entries:
        gh = GITHUB_REPO.fullmatch(url)
        if gh:
            repo = gh.group(1)
            status, data = fetch(f"https://api.github.com/repos/{repo}", token)
            if status == 404:
                error("README.md", n, f"repository not found: {repo}")
            elif status != 200:
                warnings.append(f"README.md:{n}: could not check {repo} (status {status} {data.get('error', '')})".rstrip())
            else:
                if data.get("archived"):
                    error("README.md", n, f"repository is archived: {repo}")
                if data.get("full_name", repo).lower() != repo.lower():
                    error("README.md", n, f"repository moved to {data['full_name']}: update the link and badge")
                pushed = datetime.datetime.fromisoformat(data["pushed_at"].replace("Z", "+00:00"))
                if (now - pushed).days > STALE_DAYS:
                    warnings.append(f"README.md:{n}: no push since {pushed.date()}: {repo}")
            continue
        hf = HF_REPO.fullmatch(url)
        if hf:
            kind = "datasets" if hf.group(1) else "models"
            status, data = fetch(f"https://huggingface.co/api/{kind}/{hf.group(2)}", None)
            # Hugging Face answers 401 for a missing (or private) repository.
            if status in (401, 404):
                error("README.md", n, f"Hugging Face {kind[:-1]} not found: {hf.group(2)}")
            elif status != 200:
                warnings.append(f"README.md:{n}: could not check {hf.group(2)} on Hugging Face "
                                f"(status {status} {data.get('error', '')})".rstrip())


def main() -> int:
    rows: dict[str, list[tuple]] = {}
    entries: list[tuple] = []
    for file in FILES:
        lines = (ROOT / file).read_text(encoding="utf-8").splitlines()
        found = check_format(file, lines)
        check_toc(file, lines)
        rows[file] = section_rows(file, lines, found)
        if file == "README.md":
            entries = found
    check_sync(rows["README.md"], rows["README.vi.md"])
    if "--github" in sys.argv:
        check_remote(entries)

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    in_ci = bool(os.environ.get("GITHUB_ACTIONS"))
    for w in warnings:
        print(f"::warning::{w}" if in_ci else f"warning: {w}")
    for e in errors:
        print(f"::error::{e}" if in_ci else e)
    if summary and (warnings or errors):
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### README check\n\n")
            f.writelines(f"- ❌ {e}\n" for e in errors)
            f.writelines(f"- ⚠️ {w}\n" for w in warnings)
    print(f"{len(entries)} entries, {len(rows['README.vi.md'])} in the Vietnamese guide, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
