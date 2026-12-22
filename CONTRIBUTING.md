# Contributing

Thanks for helping keep this list useful. It is curated: we would rather list fewer projects that people can build on than everything with "voice" in its name.

## What belongs here

- Projects, models, datasets, services and guides that help someone **build, run or evaluate a voice agent**.
- Open source first. Commercial services go in the commercial sections and need a public product or docs page.
- Active projects. A new GitHub repository should have commits in the last 12 months and must not be archived. Older projects that are still common references (Whisper-era tools, early speech-to-speech models) can stay.
- Vietnamese models and datasets are welcome even when small, because there are few of them.

Projects by the maintainers of this list follow the same rules and say "From the maintainers of this list." at the end of their description. If you add your own project, say so in the pull request.

We leave out: landing pages without docs or an API, wrappers that add little to the project they wrap, and anything that imitates a real person's voice without consent.

## Adding an entry

1. Pick the most specific section. If nothing fits, say so in the pull request; don't create a section for one entry. Keep headings plain text (no emoji): other pages link to their anchors. A new top-level section also needs a card in the grid under **Contents**.
2. Add a row in the same format as its neighbours:

   ```markdown
   | [Name](https://github.com/owner/repo) | ![GitHub stars](https://badgen.net/github/stars/owner/repo) | Apache-2.0 | What it does, in one or two plain sentences. |
   ```

   - **Name:** for a repository, use its current `owner/repo` (GitHub redirects renamed repositories, but the badge doesn't).
   - **Stars:** the badge for a GitHub repository, `Hugging Face` for a Hugging Face model or dataset, `–` for anything else.
   - **License:** the licence in the repository's licence file or on the model card, or the one its README names if there is no file. GitHub shows "Other" for some standard licences it fails to recognise, so open the file. When the weights are stricter than the code, show the weights' licence, for example `CC-BY-NC (weights)`. Otherwise use one of:
     - `Other`: a custom licence. Say in the description what it restricts.
     - `Not stated`: a project, model or dataset that gives no licence.
     - `Commercial`: a paid service or SDK; `Commercial, free tier` if it is free within limits.
     - `–`: docs, articles, leaderboards and other pages where a licence does not apply.
   - **Description:** ends with a period.
3. Write the description yourself. Say what it is and why an agent builder would care; skip "state-of-the-art", "blazing fast" and emoji.
4. If the licence needs explaining (code and weights differ, non-commercial terms), add one short sentence to the description.
5. Add new rows at the end of the table unless the section is ordered by another rule.
6. Is it a speech model that fits one of the **Choosing an open … model** tables? Add a row there too, with the name linked. Fill it in from the README, model card and licence, write "Not stated" where they are silent, and check that the conclusions under the table still hold.
7. Adding to the **Vietnamese voice** section? Add the same row to the same table in [README.vi.md](README.vi.md), with the description in Vietnamese. If you don't write Vietnamese, copy the English description and a maintainer will translate it. Other sections exist only in README.md.

## Pull requests

- One topic per pull request, with a line on why each entry belongs here.
- CI must pass. Run the same checks locally:

  ```bash
  python3 scripts/check_readme.py
  ```

  ```bash
  lychee --config lychee.toml README.md
  ```

  The first checks the table format, licence labels, duplicates, the table of contents and that both READMEs list the same Vietnamese entries; add `--github` to also check that every repository still exists and is not archived. The second checks every link with [lychee](https://github.com/lycheeverse/lychee).

- Removing a dead or archived project is as welcome as adding a new one.

By contributing you agree to release your contribution under [CC0 1.0](LICENSE).
