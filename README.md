<div align="center">

<a href="#contents">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="Two sound waves around a glowing orb: the user speaks, the agent thinks, the agent answers" src="assets/banner-light.svg" width="100%">
  </picture>
</a>

# Awesome Voice Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**Open-source frameworks, models, tools and guides for building AI agents you can talk to,**<br>
**from phone bots to AI toys, robots and smart-home devices, including Vietnamese.**

[![Last commit](https://img.shields.io/github/last-commit/vectornguyen76/awesome-voice-agents?style=flat&label=updated&color=0891b2)](https://github.com/vectornguyen76/awesome-voice-agents/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-e11d48?style=flat)](CONTRIBUTING.md)

**[Start here](#start-here)** · **[How it works](#how-a-voice-agent-works)** · **[Contents](#contents)** · **[Vietnamese voice](#vietnamese-voice)** · **[Contribute](CONTRIBUTING.md)**

🇬🇧 **English** · 🇻🇳 [Tiếng Việt](README.vi.md)

</div>

A voice agent listens, thinks and answers out loud quickly enough to feel like a conversation. Building one means more than an LLM: you need audio transport, voice activity detection, streaming speech recognition, turn detection, speech synthesis, interruption handling and a way to test it all. This list collects the open-source projects and services we found useful for each of those parts, including Vietnamese speech, devices and IoT (XiaoZhi ESP32, AI toys, robots, wearables, smart home) and speaker recognition (voiceprint).

> [!NOTE]
> **Every entry was checked before it went in:** each GitHub repository exists under its current name and is not archived, and each Hugging Face model or dataset is live. CI re-checks them every week. A few projects without recent commits stay because they are still common references. Licences are mentioned when the model weights are more restrictive than the code. Maintained by [Vector Nguyen](https://github.com/vectornguyen76).

## Contents

<table align="center">
  <tr>
    <td align="center" width="25%"><a href="#how-a-voice-agent-works">🧭<br><b>How it works</b></a><br><sub>The cascade, step by step</sub></td>
    <td align="center" width="25%"><a href="#start-here">🚀<br><b>Start here</b></a><br><sub>One pick for each need</sub></td>
    <td align="center" width="25%"><a href="#comparing-providers">⚖️<br><b>Comparing providers</b></a><br><sub>Pricing and leaderboards</sub></td>
    <td align="center" width="25%"><a href="#frameworks">🧩<br><b>Frameworks</b></a><br><sub>Agent loops, platforms, SDKs</sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><a href="#telephony-and-transport">📞<br><b>Telephony</b></a><br><sub>SIP, WebRTC, WebSocket</sub></td>
    <td align="center" width="25%"><a href="#voice-activity-detection-and-audio-cleanup">🎚️<br><b>VAD and cleanup</b></a><br><sub>Speech, echo and noise</sub></td>
    <td align="center" width="25%"><a href="#turn-detection">⏱️<br><b>Turn detection</b></a><br><sub>Knowing when to reply</sub></td>
    <td align="center" width="25%"><a href="#speaker-recognition-voiceprint">🪪<br><b>Speaker recognition</b></a><br><sub>Voiceprints, diarization</sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><a href="#speech-to-text">👂<br><b>Speech-to-text</b></a><br><sub>Models, servers, on-device</sub></td>
    <td align="center" width="25%"><a href="#text-to-speech">🗣️<br><b>Text-to-speech</b></a><br><sub>Fast, expressive, cloning</sub></td>
    <td align="center" width="25%"><a href="#speech-to-speech-models">🔁<br><b>Speech-to-speech</b></a><br><sub>Full duplex and realtime</sub></td>
    <td align="center" width="25%"><a href="#wake-word">🔔<br><b>Wake word</b></a><br><sub>Always-on keyword spotting</sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><a href="#devices-and-iot">🤖<br><b>Devices and IoT</b></a><br><sub>ESP32, toys, robots, home</sub></td>
    <td align="center" width="25%"><a href="#vietnamese-voice">🇻🇳<br><b>Vietnamese voice</b></a><br><sub>STT, TTS, data, local APIs</sub></td>
    <td align="center" width="25%"><a href="#voice-for-coding-agents">⌨️<br><b>Coding agents</b></a><br><sub>Talk to your coding agent</sub></td>
    <td align="center" width="25%"><a href="#commercial-speech-apis">☁️<br><b>Commercial APIs</b></a><br><sub>Hosted STT, TTS, platforms</sub></td>
  </tr>
  <tr>
    <td align="center" width="25%"><a href="#evaluation-and-benchmarks">📊<br><b>Evaluation</b></a><br><sub>Test before you launch</sub></td>
    <td align="center" width="25%"><a href="#learning-resources">📚<br><b>Learning</b></a><br><sub>Guides and courses</sub></td>
    <td align="center" width="25%"><a href="#related-lists">🔗<br><b>Related lists</b></a><br><sub>More curated lists</sub></td>
    <td align="center" width="25%"><a href="#contributing">🤝<br><b>Contributing</b></a><br><sub>Add or fix an entry</sub></td>
  </tr>
</table>

<details>
<summary><b>Full contents</b></summary>

- [How a voice agent works](#how-a-voice-agent-works)
- [Start here](#start-here)
- [Comparing providers](#comparing-providers)
- [Frameworks](#frameworks)
  - [Agent frameworks](#agent-frameworks)
  - [Self-hosted platforms](#self-hosted-platforms)
  - [Client SDKs and UI](#client-sdks-and-ui)
  - [Starters and examples](#starters-and-examples)
- [Telephony and transport](#telephony-and-transport)
- [Voice activity detection and audio cleanup](#voice-activity-detection-and-audio-cleanup)
  - [Voice activity detection](#voice-activity-detection)
  - [Echo cancellation](#echo-cancellation)
  - [Noise suppression and voice isolation](#noise-suppression-and-voice-isolation)
- [Turn detection](#turn-detection)
- [Speaker recognition (voiceprint)](#speaker-recognition-voiceprint)
  - [Speaker verification and voiceprints](#speaker-verification-and-voiceprints)
  - [Speaker diarization](#speaker-diarization)
  - [Spoofing detection and watermarking](#spoofing-detection-and-watermarking)
  - [Speaker datasets](#speaker-datasets)
- [Speech-to-text](#speech-to-text)
  - [Choosing an open STT model](#choosing-an-open-stt-model)
  - [Models and toolkits](#models-and-toolkits)
  - [Streaming servers](#streaming-servers)
  - [On-device runtimes](#on-device-runtimes)
- [Text-to-speech](#text-to-speech)
  - [Choosing an open TTS model](#choosing-an-open-tts-model)
  - [Fast and streaming models](#fast-and-streaming-models)
  - [Expressive and voice-cloning models](#expressive-and-voice-cloning-models)
  - [Serving](#serving)
- [Speech-to-speech models](#speech-to-speech-models)
  - [Choosing an open model](#choosing-an-open-model)
  - [Full-duplex and speech-to-speech](#full-duplex-and-speech-to-speech)
  - [Commercial realtime APIs](#commercial-realtime-apis)
- [Wake word](#wake-word)
- [Devices and IoT](#devices-and-iot)
  - [XiaoZhi ecosystem](#xiaozhi-ecosystem)
  - [ESP32 and microcontroller SDKs](#esp32-and-microcontroller-sdks)
  - [AI toys and companions](#ai-toys-and-companions)
  - [Robots](#robots)
  - [Wearables](#wearables)
  - [Smart home](#smart-home)
  - [Desktops, phones and local servers](#desktops-phones-and-local-servers)
- [Vietnamese voice](#vietnamese-voice)
  - [Vietnamese speech-to-text](#vietnamese-speech-to-text)
  - [Vietnamese text-to-speech](#vietnamese-text-to-speech)
  - [Vietnamese datasets and benchmarks](#vietnamese-datasets-and-benchmarks)
  - [Vietnamese tools](#vietnamese-tools)
  - [Vietnamese commercial APIs](#vietnamese-commercial-apis)
- [Voice for coding agents](#voice-for-coding-agents)
- [Commercial speech APIs](#commercial-speech-apis)
  - [Hosted speech-to-text](#hosted-speech-to-text)
  - [Hosted text-to-speech](#hosted-text-to-speech)
  - [Voice agent platforms](#voice-agent-platforms)
- [Evaluation and benchmarks](#evaluation-and-benchmarks)
- [Learning resources](#learning-resources)
- [Related lists](#related-lists)
- [Contributing](#contributing)

</details>

## How a voice agent works

Most production agents are a **cascade**: separate models for hearing, thinking and speaking, connected by streams so each stage starts before the previous one finishes.

```mermaid
flowchart LR
    U(["User: browser, app, phone or device"]) <-- audio --> T["Transport<br/>WebRTC, WebSocket, SIP"]
    T --> V[VAD and noise suppression]
    V --> S[Streaming STT]
    S --> D{Turn detection}
    D -- user finished --> L[LLM and tools]
    L -- text stream --> X[Streaming TTS]
    X -- audio --> T
    V -.->|"barge-in: user talks over the agent"| X

    classDef edge fill:#334155,stroke:#94a3b8,color:#ffffff
    classDef listen fill:#0e7490,stroke:#22d3ee,color:#ffffff
    classDef think fill:#6d28d9,stroke:#a78bfa,color:#ffffff
    classDef speak fill:#be123c,stroke:#fb7185,color:#ffffff
    class U,T edge
    class V,S listen
    class D,L think
    class X speak
```

- **Transport** carries audio both ways. WebRTC handles jitter and echo cancellation for browsers and apps; on your own hardware you need your own [echo cancellation](#echo-cancellation). Phone calls arrive over SIP or a media-stream WebSocket. See [Telephony and transport](#telephony-and-transport).
- **[VAD](#voice-activity-detection-and-audio-cleanup)** detects speech. It decides what to send to STT and notices when the user interrupts, so the agent can stop talking (barge-in).
- **[STT](#speech-to-text)** turns speech into text, ideally streaming partial results while the user is still talking.
- **[Turn detection](#turn-detection)** decides the user has finished. Waiting for a fixed silence feels slow or cuts people off; semantic and audio-based models do better.
- **LLM** writes the reply and calls tools. Streaming its tokens into TTS sentence by sentence hides most of its latency. See [how to choose one](#comparing-providers).
- **[TTS](#text-to-speech)** speaks the reply. Time to first audio matters more than total synthesis time.
- **[Speaker recognition](#speaker-recognition-voiceprint)** (optional) tells who is talking, so the agent can personalise answers, ignore other voices or label speakers in a meeting.

The alternative is a **[speech-to-speech model](#speech-to-speech-models)** that hears and speaks directly. It is faster and keeps tone of voice, but you get less control over exactly what is said, and fewer choices of model and voice. A newer variant splits the work: a full-duplex voice model keeps talking with the user while it delegates reasoning and tools to a separate backend model or to your own agent (see "Live or realtime?" under [Speech-to-speech models](#speech-to-speech-models)).

Latency adds up across every stage, plus the network. Measure it end to end, from the moment the user stops speaking to the first audio they hear, and see [Evaluation and benchmarks](#evaluation-and-benchmarks) for tools that do it.

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Start here

Common starting points for each need, not a ranking. Each name links to its entry's project; the section link has alternatives.

| You need | Start with | See also |
| :--- | :--- | :--- |
| An agent framework | [Pipecat](https://github.com/pipecat-ai/pipecat) or [LiveKit Agents](https://github.com/livekit/agents) | [Frameworks](#frameworks) |
| A quick local prototype | [FastRTC](https://github.com/gradio-app/fastrtc) or [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | [Starters and examples](#starters-and-examples) |
| Voice activity detection | [Silero VAD](https://github.com/snakers4/silero-vad) | [VAD](#voice-activity-detection-and-audio-cleanup) |
| Turn detection | [Smart Turn](https://github.com/pipecat-ai/smart-turn), or the [detector built into LiveKit Agents](https://docs.livekit.io/agents/logic/turns/turn-detector/) | [Turn detection](#turn-detection) |
| Streaming speech-to-text on your own GPU | [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) or [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) | [Choosing an open STT model](#choosing-an-open-stt-model) |
| Speech-to-text on a device | [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [whisper.cpp](https://github.com/ggml-org/whisper.cpp) or [Moonshine](https://github.com/moonshine-ai/moonshine) | [On-device runtimes](#on-device-runtimes) |
| Text-to-speech on a CPU | [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) or [Kitten TTS](https://github.com/KittenML/KittenTTS) | [Choosing an open TTS model](#choosing-an-open-tts-model) |
| Text-to-speech with voice cloning | [CosyVoice](https://github.com/QwenAudio/CosyVoice), or [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) with [faster-qwen3-tts](https://github.com/andimarafioti/faster-qwen3-tts) for streaming | [Choosing an open TTS model](#choosing-an-open-tts-model) |
| One model that listens and speaks | [OpenAI Realtime](https://developers.openai.com/api/docs/guides/realtime), [Gemini Live](https://aistudio.google.com/docs/live-api), or [Moshi](https://github.com/kyutai-labs/moshi) to self-host | [Speech-to-speech models](#speech-to-speech-models) |
| A phone number | [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams) or [jambonz](https://github.com/jambonz/jambonz-feature-server) to self-host | [Telephony and transport](#telephony-and-transport) |
| Knowing who is speaking | [WeSpeaker](https://github.com/wenet-e2e/wespeaker) for voiceprints, [pyannote.audio](https://github.com/pyannote/pyannote-audio) for diarization | [Speaker recognition](#speaker-recognition-voiceprint) |
| An ESP32 speaker, toy or robot | [XiaoZhi ESP32](https://github.com/78/xiaozhi-esp32) with [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) | [Devices and IoT](#devices-and-iot) |
| Vietnamese | [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) on a GPU or [Moonshine](https://github.com/moonshine-ai/moonshine) Tiny Streaming on a CPU to listen, [Smart Turn](https://github.com/pipecat-ai/smart-turn) to detect turns, [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) to speak; [Soniox](https://soniox.com/platform/vietnamese) as a hosted streaming API for both | [Vietnamese voice](#vietnamese-voice) |
| Tests before launch | [τ²-bench](https://github.com/sierra-research/tau2-bench) for tasks, [voicetest](https://github.com/voicetestdev/voicetest) for simulated calls | [Evaluation and benchmarks](#evaluation-and-benchmarks) |

> [!TIP]
> **Reading the License column.** It shows the code licence, or the model-weights licence when that is stricter (for example `CC-BY-NC (weights)`). "Other" means a custom licence, with its main restriction in the description: read it before shipping. "Not stated" means the project gives no licence, so by default you have no permission to reuse it. "Commercial" marks paid services; "Commercial, free tier" ones are free within limits.

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Comparing providers

> [!NOTE]
> Prices and benchmark results change too often to keep in a list. Check each provider's own pricing page and the leaderboards below when you choose.

- **Compare like for like.** Speech-to-text is billed per hour of audio or per hour of connection, text-to-speech per character, token or minute of speech, and speech-to-speech per audio token or per minute. Work out the cost of one minute of conversation, including add-ons such as diarization.
- **Check streaming.** An agent needs speech-to-text that returns partial results and text-to-speech that streams audio and can start from partial text.
- **Choose the LLM on speed as well as accuracy.** It is often the slowest stage, and what counts is the time to its first sentence, not its total time. Pipecat's benchmark treats about 700 ms to the first answer token as the limit for most voice agents. Reasoning before the answer adds to every reply, so test with it off or low, and check that tool calls and instructions still hold up late in a long conversation.
- **Self-hosted open models** have no per-minute fee: you pay for the hardware and for running them.
- **Test on your own audio,** from the region you deploy in: latency and accuracy depend on language, accent, noise and network. For Vietnamese, build a small test set from real calls with several accents and some background noise.

Leaderboards to start from:

- [Coval benchmarks](https://github.com/coval-ai/benchmarks): continuously updated latency and accuracy results for speech-to-text, text-to-speech and speech-to-speech providers, with an open methodology.
- [Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard): word error rate and speed of open speech recognition models.
- [TTS Arena](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2): blind listener votes on text-to-speech models and services.
- [Pipecat voice readiness](https://www.pipecat.ai/benchmarks/voice-readiness): LLMs in 30-turn conversations with tools, ranked by accuracy and by time to the first answer.
- [LiveKit LLM latency](https://livekit.com/benchmarks/latency): time to first token and first complete sentence for hosted LLMs, measured continuously.

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Frameworks

Open-source code for building the agent itself: the loop that moves audio through speech recognition, an LLM and speech synthesis, handles interruptions and calls tools.

### Agent frameworks

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Pipecat](https://github.com/pipecat-ai/pipecat) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat) | BSD-2-Clause | Python framework for voice and multimodal agents built as a pipeline of frames. Dozens of STT, LLM, TTS and transport plugins. Built by Daily; in October 2026 Daily announced that Deepgram is acquiring it and that Pipecat will move to an independent foundation. |
| [LiveKit Agents](https://github.com/livekit/agents) | ![GitHub stars](https://badgen.net/github/stars/livekit/agents) | Apache-2.0 | Python framework for realtime agents that join LiveKit rooms over WebRTC. Built-in turn detection, telephony through LiveKit SIP and a large plugin set. |
| [LiveKit Agents JS](https://github.com/livekit/agents-js) | ![GitHub stars](https://badgen.net/github/stars/livekit/agents-js) | Apache-2.0 | Node.js version of LiveKit Agents. |
| [TEN Framework](https://github.com/TEN-framework/ten-framework) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-framework) | Other | Graph-based framework for realtime voice, vision and avatar agents, backed by Agora. Ships its own VAD and turn-detection models. Apache-2.0 with extra conditions: no deploying it on end-user devices or in a way that competes with Agora. |
| [OpenAI Agents SDK (Python)](https://github.com/openai/openai-agents-python) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-agents-python) | MIT | Multi-agent framework with a voice pipeline and Realtime API sessions, handoffs and guardrails. |
| [OpenAI Agents SDK (JS)](https://github.com/openai/openai-agents-js) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-agents-js) | MIT | TypeScript version, including realtime voice agents in the browser over WebRTC. |
| [Google ADK](https://github.com/google/adk-python) | ![GitHub stars](https://badgen.net/github/stars/google/adk-python) | Apache-2.0 | Google's Agent Development Kit; supports bidirectional audio streaming with the Gemini Live API. |
| [Stream Agents](https://github.com/GetStream/Agents) | ![GitHub stars](https://badgen.net/github/stars/GetStream/Agents) | Apache-2.0 | Text, voice and video agents with a Go backend and SDKs for many platforms, running on Stream's edge network. Formerly Vision Agents. |
| [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/qwen-audio-agent) | Apache-2.0 | Realtime voice runtime from the Qwen audio team that keeps an agent talking while it works on tools in the background. |
| [FastRTC](https://github.com/gradio-app/fastrtc) | ![GitHub stars](https://badgen.net/github/stars/gradio-app/fastrtc) | MIT | Turns a Python function into a realtime audio/video stream over WebRTC or WebSocket, with built-in pause detection and a Gradio UI. |
| [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | ![GitHub stars](https://badgen.net/github/stars/huggingface/speech-to-speech) | Apache-2.0 | Modular VAD → STT → LLM → TTS pipeline that runs on your own computer with open models. Its server speaks the OpenAI Realtime protocol over WebSocket and WebRTC, so clients written for that API can use it. |
| [Unmute](https://github.com/kyutai-labs/unmute) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/unmute) | MIT | Wraps any text LLM with Kyutai's streaming STT and TTS to make a low-latency voice agent. |
| [RealtimeVoiceChat](https://github.com/KoljaB/RealtimeVoiceChat) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeVoiceChat) | Apache-2.0 | Browser-to-Python stack for natural spoken conversation with local LLMs, built on RealtimeSTT and RealtimeTTS. |
| [NeMo Voice Agent](https://github.com/NVIDIA-NeMo/labs-Voice-Agent) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA-NeMo/labs-Voice-Agent) | Apache-2.0 | NVIDIA's open framework for building and evaluating voice agents on open models. |
| [Vocode](https://github.com/vocodedev/vocode-core) | ![GitHub stars](https://badgen.net/github/stars/vocodedev/vocode-core) | MIT | Early modular library for voice LLM agents over phone and Zoom. Little activity since 2024. |
| [ADK-Rust](https://github.com/zavora-ai/adk-rust) | ![GitHub stars](https://badgen.net/github/stars/zavora-ai/adk-rust) | Apache-2.0 | Agent Development Kit in Rust with realtime voice support. |
| [flowcat](https://github.com/AreevAI/flowcat) | ![GitHub stars](https://badgen.net/github/stars/AreevAI/flowcat) | Apache-2.0 | Native Rust runtime for realtime voice agents, shipped as a single self-hosted binary with in-process SIP/RTP; Pipecat-compatible pipeline. |
| [SLNG Unmute](https://github.com/slng-ai/unmute) | ![GitHub stars](https://badgen.net/github/stars/slng-ai/unmute) | MIT | Describe a voice agent once in YAML and compile it to Pipecat or LiveKit code you own. |
| [LLMRTC](https://github.com/llmrtc/llmrtc) | ![GitHub stars](https://badgen.net/github/stars/llmrtc/llmrtc) | Apache-2.0 | TypeScript SDK for realtime voice and vision agents over WebRTC, with server-side VAD and barge-in. |

### Self-hosted platforms

Full products with a dashboard, phone numbers and workflow builders: open-source alternatives to hosted platforms such as Vapi and Retell.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Dograh](https://github.com/dograh-hq/dograh) | ![GitHub stars](https://badgen.net/github/stars/dograh-hq/dograh) | BSD-2-Clause | Visual drag-and-drop workflow builder for voice agents, with telephony, bring-your-own-keys and MCP support. |
| [Bolna](https://github.com/bolna-ai/bolna) | ![GitHub stars](https://badgen.net/github/stars/bolna-ai/bolna) | MIT | Voice agents defined in JSON config, with Twilio and Plivo telephony. |
| [Rapida](https://github.com/rapidaai/voice-ai) | ![GitHub stars](https://badgen.net/github/stars/rapidaai/voice-ai) | Other | End-to-end orchestration platform connecting STT, LLM and TTS providers for production voice agents. GPL-2.0 with an extra condition that the Rapida logo stays visible in UI components; a commercial licence is available. |
| [Patter](https://github.com/PatterAI/Patter) | ![GitHub stars](https://badgen.net/github/stars/PatterAI/Patter) | MIT | Python and TypeScript SDK that gives an agent a phone number through Twilio, Telnyx or Plivo, with a cascade, a realtime model or a mix of both. Includes a local tunnel, a dashboard and simulated calls. |
| [QuickVoice](https://github.com/allgpt-co/QuickVoice) | ![GitHub stars](https://badgen.net/github/stars/allgpt-co/QuickVoice) | MIT | Self-hostable platform for building and operating AI phone agents. |
| [AI Native Call Center](https://github.com/rasonyang/ai-native-callcenter) | ![GitHub stars](https://badgen.net/github/stars/rasonyang/ai-native-callcenter) | Apache-2.0 | API-first AI call center on FreeSWITCH: AI answers calls on your SIP trunk with any realtime model, and humans can take over mid-call. |
| [EchoKit Server](https://github.com/second-state/echokit_server) | ![GitHub stars](https://badgen.net/github/stars/second-state/echokit_server) | GPL-3.0 | Voice agent server that chains STT, LLM and TTS for EchoKit devices and other clients. |
| [feros](https://github.com/ferosai/feros) | ![GitHub stars](https://badgen.net/github/stars/ferosai/feros) | Apache-2.0 | Voice agent runtime in Rust with a self-hosted control plane for telephony and integrations. |
| [Rasa](https://github.com/RasaHQ/rasa) | ![GitHub stars](https://badgen.net/github/stars/RasaHQ/rasa) | Apache-2.0 | Long-standing open-source framework for text and voice assistants; its CALM engine combines LLMs with business logic. |

### Client SDKs and UI

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Pipecat Client Web](https://github.com/pipecat-ai/pipecat-client-web) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-client-web) | BSD-2-Clause | Web SDK for connecting a browser to a Pipecat agent. |
| [Pipecat Voice UI Kit](https://github.com/pipecat-ai/voice-ui-kit) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/voice-ui-kit) | BSD-2-Clause | React components, hooks and templates for voice apps. |
| [LiveKit Swift SDK](https://github.com/livekit/client-sdk-swift) | ![GitHub stars](https://badgen.net/github/stars/livekit/client-sdk-swift) | Apache-2.0 | LiveKit client for iOS, macOS and visionOS; pairs with LiveKit Agents. SDKs for Android, Flutter, React Native and Unity are in the same org. |
| [LiveKit Components](https://github.com/livekit/components-js) | ![GitHub stars](https://badgen.net/github/stars/livekit/components-js) | Apache-2.0 | React components for LiveKit apps, including Agents UI, a set of shadcn components for voice agents. |
| [Agents Kit](https://github.com/agents-ui/agents-kit) | ![GitHub stars](https://badgen.net/github/stars/agents-ui/agents-kit) | Other | React components for voice agents on LiveKit, ElevenLabs and other providers. Its licence forbids commercial use. |
| [Live API Web Console](https://github.com/google-gemini/live-api-web-console) | ![GitHub stars](https://badgen.net/github/stars/google-gemini/live-api-web-console) | Apache-2.0 | React starter for the Gemini Live API over WebSockets. |
| [OpenAI Realtime Console](https://github.com/openai/openai-realtime-console) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-realtime-console) | MIT | React app for inspecting and debugging Realtime API sessions. |

### Starters and examples

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Pipecat examples](https://github.com/pipecat-ai/pipecat-examples) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-examples) | BSD-2-Clause | Example apps covering phone bots, multimodal agents and deployment patterns. |
| [LiveKit agent starter](https://github.com/livekit-examples/agent-starter-python) | ![GitHub stars](https://badgen.net/github/stars/livekit-examples/agent-starter-python) | MIT | Complete Python starter for LiveKit Agents, with tests and a Dockerfile. |
| [OpenAI Realtime Agents](https://github.com/openai/openai-realtime-agents) | ![GitHub stars](https://badgen.net/github/stars/openai/openai-realtime-agents) | MIT | Agentic patterns such as handoffs and supervisor models on the Realtime API. |
| [Gemini Live API examples](https://github.com/google-gemini/gemini-live-api-examples) | ![GitHub stars](https://badgen.net/github/stars/google-gemini/gemini-live-api-examples) | Not stated | Official examples for voice agents on the Gemini Live API. |
| [Twilio + OpenAI Realtime](https://github.com/twilio-samples/speech-assistant-openai-realtime-api-python) | ![GitHub stars](https://badgen.net/github/stars/twilio-samples/speech-assistant-openai-realtime-api-python) | MIT | Minimal phone assistant bridging Twilio Media Streams to the OpenAI Realtime API. |
| [Realtime phone agents course](https://github.com/neural-maze/realtime-phone-agents-course) | ![GitHub stars](https://badgen.net/github/stars/neural-maze/realtime-phone-agents-course) | MIT | Hands-on course on building phone agents with FastRTC and Twilio. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Telephony and transport

How audio gets to the agent: WebRTC for browsers and apps, SIP for the phone network.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [LiveKit server](https://github.com/livekit/livekit) | ![GitHub stars](https://badgen.net/github/stars/livekit/livekit) | Apache-2.0 | Open-source WebRTC SFU; the media server under LiveKit Agents, with SIP and egress add-ons. |
| [LiveKit SIP](https://github.com/livekit/sip) | ![GitHub stars](https://badgen.net/github/stars/livekit/sip) | Apache-2.0 | Bridges phone calls from a SIP trunk into LiveKit rooms, inbound and outbound, with DTMF. |
| [Pion WebRTC](https://github.com/pion/webrtc) | ![GitHub stars](https://badgen.net/github/stars/pion/webrtc) | MIT | Pure Go WebRTC implementation, used by many voice backends. |
| [jambonz](https://github.com/jambonz/jambonz-feature-server) | ![GitHub stars](https://badgen.net/github/stars/jambonz/jambonz-feature-server) | MIT | Open-source CPaaS for voice: SIP, call control and AI-agent integrations, self-hosted. |
| [Agent Voice Response](https://github.com/agentvoiceresponse/avr-infra) | ![GitHub stars](https://badgen.net/github/stars/agentvoiceresponse/avr-infra) | MIT | Docker setup that connects Asterisk to STT, LLM and TTS services for AI phone agents. |
| [AVA](https://github.com/hkjarral/AVA-AI-Voice-Agent-for-Asterisk) | ![GitHub stars](https://badgen.net/github/stars/hkjarral/AVA-AI-Voice-Agent-for-Asterisk) | MIT | AI voice agent for Asterisk/FreePBX over AudioSocket or RTP. The optional AVA Bot service is under the Elastic License 2.0. |
| [rvoip](https://github.com/eisenzopf/rvoip) | ![GitHub stars](https://badgen.net/github/stars/eisenzopf/rvoip) | MIT | Rust SIP/VoIP stack covering SIP, WebRTC, SRTP and AI voice agents. |
| [VoiceBlender](https://github.com/VoiceBlender/voiceblender) | ![GitHub stars](https://badgen.net/github/stars/VoiceBlender/voiceblender) | MIT | SIP and WebRTC call control with mixing, recording and pluggable AI agents behind a REST API. |
| [sipgate SIP Stream Bridge](https://github.com/sipgate/sipgate-sip-stream-bridge) | ![GitHub stars](https://badgen.net/github/stars/sipgate/sipgate-sip-stream-bridge) | MIT | Speaks the Twilio Media Streams WebSocket protocol on plain SIP, so Twilio-targeted agents run on any SIP trunk. |
| [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams) | – | Commercial | Streams raw call audio over WebSocket; the most common way to put an agent on a phone number. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Voice activity detection and audio cleanup

Deciding when someone is speaking, and cleaning the audio before STT hears it.

### Voice activity detection

Voice activity detection (VAD) tells speech from silence and noise. It gates STT, starts barge-in, and feeds turn detection.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Silero VAD](https://github.com/snakers4/silero-vad) | ![GitHub stars](https://badgen.net/github/stars/snakers4/silero-vad) | MIT | Small, fast and accurate VAD; the default in most frameworks. |
| [TEN VAD](https://github.com/TEN-framework/ten-vad) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-vad) | Other | Low-latency frame-level streaming VAD from the TEN team. Apache-2.0 with an extra condition: no deploying it in a way that competes with Agora. |
| [vad-web](https://github.com/ricky0123/vad) | ![GitHub stars](https://badgen.net/github/stars/ricky0123/vad) | ISC | Silero VAD in the browser through ONNX Runtime Web, with a React package. |
| [py-webrtcvad](https://github.com/wiseman/py-webrtcvad) | ![GitHub stars](https://badgen.net/github/stars/wiseman/py-webrtcvad) | MIT | Python bindings for the classic WebRTC VAD. Fast but easily fooled by noise; unmaintained. |
| [SAA SDK](https://github.com/attenlabs/saa-sdk) | ![GitHub stars](https://badgen.net/github/stars/attenlabs/saa-sdk) | Commercial | Detects whether speech is addressed to the device, so side conversations and the agent's own echo don't trigger it. Runs before STT. A hosted service with an API key: the model runs on the vendor's servers, and only the client SDKs are Apache-2.0. |

### Echo cancellation

On a loudspeaker the microphone also picks up the agent's own voice, and without echo cancellation the agent interrupts itself. Browsers do this for you when you capture audio with `echoCancellation` on, and WebRTC mobile SDKs usually do too. On your own hardware, or in a native app that opens the microphone directly, you have to add it. A canceller needs the audio being played as a reference signal, closely aligned in time with the microphone, and it runs before noise suppression, VAD and STT.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [WebRTC audio processing](https://webrtc.googlesource.com/src/+/refs/heads/main/modules/audio_processing/) | – | BSD-3-Clause | The audio module inside WebRTC, with the AEC3 echo canceller, noise suppression and gain control. The usual reference point, and what Hugging Face speech-to-speech uses through Python bindings. |
| [LocalVQE](https://github.com/localai-org/LocalVQE) | ![GitHub stars](https://badgen.net/github/stars/localai-org/LocalVQE) | Apache-2.0 | Small neural models that remove echo, noise and reverberation from 16 kHz speech in real time on a CPU, with 16 ms of latency. Echo-only versions go down to 2,700 parameters. |
| [SpeexDSP](https://github.com/xiph/speexdsp) | ![GitHub stars](https://badgen.net/github/stars/xiph/speexdsp) | BSD-3-Clause | Classic C library with an echo canceller, noise suppressor and resampler; light enough for embedded devices. |

For ESP32 boards, echo cancellation is part of the audio front end in [ESP-SR](#wake-word), which [ESP-ADF](#esp32-and-microcontroller-sdks) can switch on in its audio capture service.

### Noise suppression and voice isolation

Noise suppression removes sounds that are not speech: traffic, fans, keyboards. Voice isolation also removes other people talking, such as a TV, a call centre floor or a crowded room, and keeps only the main speaker. For an agent the second matters as much as the first: background voices get transcribed and set off false barge-in. Run it before VAD and STT, check that it streams in small frames, and test it on your own audio: a model trained on 48 kHz speech may help less on 8 kHz phone calls, and aggressive cleaning can make some speech-to-text models less accurate.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [VoxLock](https://github.com/arbazsiddiqui/voxlock) | ![GitHub stars](https://badgen.net/github/stars/arbazsiddiqui/voxlock) | Apache-2.0 | Isolates the caller's voice and removes other voices before STT. |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | ![GitHub stars](https://badgen.net/github/stars/Rikorose/DeepFilterNet) | MIT, Apache-2.0 | Real-time speech enhancement and noise suppression for full-band audio. |
| [RNNoise](https://github.com/xiph/rnnoise) | ![GitHub stars](https://badgen.net/github/stars/xiph/rnnoise) | BSD-3-Clause | Tiny recurrent noise suppressor from Xiph; runs anywhere. |
| [HarmoChrono](https://github.com/vovanphuc/HarmoChrono) | ![GitHub stars](https://badgen.net/github/stars/vovanphuc/HarmoChrono) | CC-BY-NC-SA (weights) | Streaming 48 kHz voice isolator that removes background talkers, reverb and noise in 10 ms frames. Pure ONNX on CPU, GPU or in the browser (WebGPU/WASM), with Pipecat, LiveKit and AudioWorklet integrations. Code Apache-2.0, weights non-commercial. |
| [Inworld Voice Isolator](https://github.com/inworld-ai/voice-isolator) | ![GitHub stars](https://badgen.net/github/stars/inworld-ai/voice-isolator) | Apache-2.0 | 48 kHz voice isolation in two PyTorch checkpoints: an offline model for recordings and a causal realtime model with 20 ms of look-ahead for live audio. Code and weights Apache-2.0. |
| [GTCRN](https://github.com/Xiaobin-Rong/gtcrn) | ![GitHub stars](https://badgen.net/github/stars/Xiaobin-Rong/gtcrn) | MIT | Ultra-light 16 kHz speech enhancement model (about 50k parameters) with a streaming version; built into sherpa-onnx. |
| [FastEnhancer](https://github.com/aask1357/fastenhancer) | ![GitHub stars](https://badgen.net/github/stars/aask1357/fastenhancer) | MIT | Streaming speech enhancement network tuned for speed on a single CPU thread, with ONNX models for streaming inference. |
| [Krisp](https://krisp.ai/) | – | Commercial | Commercial noise and background-voice cancellation, with a server SDK for voice agents. |
| [ai-coustics](https://docs.ai-coustics.com/) | – | Commercial | On-device speech enhancement SDK tuned to improve STT for voice agents, with voice-focus models that also suppress background speakers. Available as a Pipecat filter and in LiveKit. |
| [LiveKit docs: noise cancellation](https://docs.livekit.io/transport/media/noise-cancellation/) | – | – | Explains noise suppression versus voice isolation and when to apply each in a voice agent. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Turn detection

Deciding when the user has finished speaking. A fixed silence timeout either cuts people off or feels slow; these models use the words, the audio, or both.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Smart Turn](https://github.com/pipecat-ai/smart-turn) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/smart-turn) | BSD-2-Clause | Open audio-based end-of-turn model from Pipecat: about 8M parameters, fast enough for a CPU, and 23 languages including Vietnamese. |
| [LiveKit turn detector (text)](https://huggingface.co/livekit/turn-detector) | Hugging Face | LiveKit Model License | LiveKit's original end-of-utterance model, which reads the transcript. LiveKit has deprecated it and will drop it in version 2.0 of the Agents SDK; it remains the option with open weights. For its replacement, see the docs below. |
| [TEN Turn Detection](https://github.com/TEN-framework/ten-turn-detection) | ![GitHub stars](https://badgen.net/github/stars/TEN-framework/ten-turn-detection) | Other | Text-only classifier based on Qwen2.5-7B that labels an utterance finished, unfinished or a request to wait. Apache-2.0 with extra conditions: no deploying it on end-user devices or in a way that competes with Agora. |
| [DuplexJev](https://github.com/adventists-ai/duplexjev) | ![GitHub stars](https://badgen.net/github/stars/adventists-ai/duplexjev) | Apache-2.0 | Large (27B) speech decision model for full-duplex agents, served with vLLM. |
| [Fish Audio Realtime1-Mini ATD](https://huggingface.co/fishaudio/realtime1-mini-atd) | Hugging Face | Other | Audio turn detector that decides every 320 ms whether the user ended a turn, interrupted, or only said "uh-huh", given whether the agent is speaking. 4.9B parameters, about 9.3 GiB of GPU memory; 10 languages, not Vietnamese. Fish Audio Community License: commercial use is free only below USD 500,000 annual revenue, and offering it to others as an inference API is not licensed. |
| [LiveKit docs: turn detection](https://docs.livekit.io/agents/logic/turns/turn-detector/) | – | – | How VAD, STT endpointing and turn detection combine, with tuning advice. Covers the audio turn detector built into LiveKit Agents: `v1` is hosted by LiveKit, `v1-mini` runs free on your own CPU. 14 languages, not Vietnamese. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Speaker recognition (voiceprint)

Telling who is speaking. Agents use it to greet a known user, answer only the device owner and ignore the TV, or label speakers in a meeting.

> [!WARNING]
> A voiceprint should not be the only check before a sensitive action: the voice-cloning models in [Text-to-speech](#text-to-speech) can fool many of them, so pair it with spoofing detection or a second factor.

### Speaker verification and voiceprints

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [WeSpeaker](https://github.com/wenet-e2e/wespeaker) | ![GitHub stars](https://badgen.net/github/stars/wenet-e2e/wespeaker) | Apache-2.0 | Toolkit for training and serving speaker embeddings (ResNet, ECAPA-TDNN, CAM++), with pretrained models; pyannote uses its embeddings. |
| [3D-Speaker](https://github.com/modelscope/3D-Speaker) | ![GitHub stars](https://badgen.net/github/stars/modelscope/3D-Speaker) | Apache-2.0 | Speaker verification, identification and diarization with CAM++ and ERes2Net models; strong on Chinese. |
| [SpeechBrain ECAPA-TDNN](https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb) | Hugging Face | Apache-2.0 | The most widely used open speaker-embedding model, trained on VoxCeleb. |
| [NVIDIA TitaNet-Large](https://huggingface.co/nvidia/speakerverification_en_titanet_large) | Hugging Face | CC-BY-4.0 | Speaker embedding model from NeMo for verification and diarization. |
| [ReDimNet2](https://github.com/PalabraAI/redimnet2) | ![GitHub stars](https://badgen.net/github/stars/PalabraAI/redimnet2) | MIT | Speaker verification models scaled on many corpora, with pretrained weights. |
| [ReDimNet](https://github.com/IDRnD/redimnet) | ![GitHub stars](https://badgen.net/github/stars/IDRnD/redimnet) | MIT | Compact, accurate speaker embedding models from ID R&D, in sizes down to about 1M parameters. |
| [Alkove](https://github.com/alkove-ai/alkove) | ![GitHub stars](https://badgen.net/github/stars/alkove-ai/alkove) | Apache-2.0 | On-device voiceprints, wake words, VAD and voice isolation for the browser, Python, Android and iOS. Code and weights Apache-2.0. |
| [voiceprint-api](https://github.com/xinnan-tech/voiceprint-api) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/voiceprint-api) | Apache-2.0 | 3D-Speaker HTTP service that tells the XiaoZhi server which enrolled person is talking. |
| [VoiceprintRecognition-Pytorch](https://github.com/yeyupiaoling/VoiceprintRecognition-Pytorch) | ![GitHub stars](https://badgen.net/github/stars/yeyupiaoling/VoiceprintRecognition-Pytorch) | Apache-2.0 | Train and run ECAPA-TDNN, CAM++, ERes2Net and other voiceprint models, with enrollment and recognition scripts (docs in Chinese). |
| [Resemblyzer](https://github.com/resemble-ai/Resemblyzer) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/Resemblyzer) | Apache-2.0 | Simple voice comparison with d-vectors. No longer developed; useful for quick experiments. |
| [Picovoice Eagle](https://github.com/Picovoice/eagle) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/eagle) | Commercial, free tier | Commercial on-device speaker recognition engine, free for personal use. |

### Speaker diarization

Who spoke when, for multi-party calls and meetings. Streaming models can label speakers live.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [pyannote.audio](https://github.com/pyannote/pyannote-audio) | ![GitHub stars](https://badgen.net/github/stars/pyannote/pyannote-audio) | MIT | The standard open diarization toolkit. Code MIT; the community-1 pipeline is CC-BY-4.0 behind a Hugging Face access form. |
| [Nemotron 3 Diarization](https://huggingface.co/nvidia/Nemotron-3-Diarization) | Hugging Face | OpenMDW-1.1 | Streaming and offline diarization for up to eight speakers, with buffers down to 80 ms. |
| [Streaming Sortformer](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1) | Hugging Face | NVIDIA Open Model License | NVIDIA's streaming diarization model for up to four speakers. This is v2.1; the older [v2](https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2) is CC-BY-4.0. |
| [DiariZen](https://github.com/BUTSpeechFIT/DiariZen) | ![GitHub stars](https://badgen.net/github/stars/BUTSpeechFIT/DiariZen) | CC-BY-NC (weights) | WavLM-based pipeline from Brno University of Technology, among the most accurate open systems. Code MIT; the pretrained weights are CC-BY-NC. |
| [diart](https://github.com/juanmc2005/diart) | ![GitHub stars](https://badgen.net/github/stars/juanmc2005/diart) | MIT | Real-time streaming diarization built on pyannote models. |
| [MOSS-Transcribe-Diarize](https://github.com/OpenMOSS/MOSS-Transcribe-Diarize) | ![GitHub stars](https://badgen.net/github/stars/OpenMOSS/MOSS-Transcribe-Diarize) | Apache-2.0 | 0.9B model that transcribes long audio in 50+ languages with speaker labels and timestamps. |
| [whisper-diarization](https://github.com/MahmoudAshraf97/whisper-diarization) | ![GitHub stars](https://badgen.net/github/stars/MahmoudAshraf97/whisper-diarization) | BSD-2-Clause | Offline Whisper transcription with speaker labels. |
| [Picovoice Falcon](https://github.com/Picovoice/falcon) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/falcon) | Commercial, free tier | Commercial on-device speaker diarization. |
| [pyannoteAI](https://www.pyannote.ai/) | – | Commercial | Hosted diarization and voiceprint API from the pyannote authors. |

### Spoofing detection and watermarking

Detect synthetic or replayed voices, and mark your own agent's audio so it can be recognised later.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [DeepFense](https://github.com/Yaselley/deepfense-framework) | ![GitHub stars](https://badgen.net/github/stars/Yaselley/deepfense-framework) | Apache-2.0 | Modular toolkit for audio deepfake detection, with 100+ recipes combining SSL front ends (wav2vec 2.0, WavLM, Whisper) and back ends such as AASIST. |
| [AASIST](https://github.com/clovaai/aasist) | ![GitHub stars](https://badgen.net/github/stars/clovaai/aasist) | MIT | Widely used anti-spoofing baseline from the ASVspoof challenges. Not updated since 2023. |
| [SSL anti-spoofing](https://github.com/TakHemlata/SSL_Anti-spoofing) | ![GitHub stars](https://badgen.net/github/stars/TakHemlata/SSL_Anti-spoofing) | MIT | wav2vec 2.0 XLS-R front end with AASIST, a strong reference detector. Not updated since 2023. |
| [Speech DeepFake Arena](https://huggingface.co/spaces/Speech-Arena-2025/Speech-DF-Arena) | – | – | Leaderboard comparing deepfake detectors on many public test sets. |
| [ASVspoof](https://www.asvspoof.org/) | – | – | Challenge series and datasets for spoofing-robust speaker verification. |
| [AudioSeal](https://github.com/facebookresearch/audioseal) | ![GitHub stars](https://badgen.net/github/stars/facebookresearch/audioseal) | MIT | Watermarks generated speech and finds it again down to the segment, with a fast detector. |
| [Perth](https://github.com/resemble-ai/Perth) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/Perth) | MIT | Neural audio watermarker that Chatterbox applies to its output. |
| [audiowmark](https://github.com/swesterfeld/audiowmark) | ![GitHub stars](https://badgen.net/github/stars/swesterfeld/audiowmark) | GPL-3.0 | Robust classic audio watermarking tool. |
| [Pindrop](https://www.pindrop.com/) | – | Commercial | Commercial voice authentication and deepfake detection for call centres. |

### Speaker datasets

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [VoxCeleb](https://www.robots.ox.ac.uk/~vgg/data/voxceleb/) | – | – | The standard benchmark for speaker recognition: over 7,000 celebrities from YouTube interviews. |
| [CN-Celeb](https://www.openslr.org/82/) | – | CC-BY-SA-4.0 | Chinese speaker recognition corpus from Tsinghua University, recorded across many genres such as interviews, singing and vlogs; harder than VoxCeleb. |

Vietnamese speaker datasets (Vietnam-Celeb, VoxVietnam) are under [Vietnamese datasets and benchmarks](#vietnamese-datasets-and-benchmarks).

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Speech-to-text

For agents, streaming matters as much as accuracy: partial results while the user speaks and a fast final result when they stop.

### Choosing an open STT model

Checked against each project's README, model card and licence on 2026-12-17 (tinyasr on 2026-12-22). "Not stated" means the project does not say; speeds are the project's own, and the hardware is named only where the cell gives it. Accuracy is left out on purpose: each project scores itself on different test sets, so compare on your own audio or with the [leaderboards](#comparing-providers) and, for Vietnamese, [vi-asr-bench](#vietnamese-datasets-and-benchmarks).

**Streaming** says how the text arrives. *Native* means the model is built to hear audio as it comes, in small chunks or with a fixed delay, and gives partial text while the user is still talking. *Chunked* means an offline model run again on overlapping windows: it works, but costs more compute and its partial text can change. *Sentence by sentence* means it waits for VAD to close each sentence. *Offline* means it needs the whole recording.

| Model | Size | Streaming | Real time on CPU | Vietnamese | Output | Weights for commercial use |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | 0.6B | Native, cache-aware; chunks of 80 ms to 1.12 s | Not stated for this model; built for NVIDIA GPUs | Yes (one of 40 locales) | Punctuation and capitals | Yes (OpenMDW-1.1) |
| [Moonshine streaming models](https://github.com/moonshine-ai/moonshine) | 27M to 245M | Native; final text 69–269 ms after speech ends on a Linux x86 PC for the English models, none published for Vietnamese | Yes, on device down to a Raspberry Pi 5 | Yes: Tiny Streaming (27M) | Word timestamps | Yes (MIT); only the older non-streaming models in other languages are non-commercial |
| [Voxtral Mini 4B Realtime](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) | 4B | Native; delay you choose up to 2.4 s, 480 ms recommended | Not stated; one GPU with 16 GB, with vLLM or Transformers | Not listed (13 languages) | Not stated | Yes (Apache-2.0) |
| [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) | 1B, 2.6B | Native; 0.5 s delay (1B, with semantic VAD) or 2.5 s (2.6B) | No CPU claim; 400 streams on one H100, and an MLX build of the 2.6B for Mac and iPhone | No (English and French, or English) | Punctuation, capitals, word timestamps | Yes, with attribution (CC-BY-4.0) |
| [Paraformer streaming (FunASR)](https://huggingface.co/funasr/paraformer-zh-streaming) | 220M | Native; 600 ms chunks | Not stated | No (Chinese and English) | Punctuation through a separate model | Yes (Apache-2.0 on the card) |
| [VibeVoice-ASR-Streaming](https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-7B) | About 8.7B | Native; text once per chunk | No: needs an NVIDIA GPU | No (10 languages) | Speaker labels, custom hotwords | MIT, but Microsoft does not recommend commercial use |
| [Vosk](https://alphacephei.com/vosk/models) | Vietnamese downloads of 32 MB and 78 MB | Native; claims zero latency, no figure | Yes: the 32 MB model on Raspberry Pi and phones; the 78 MB one is for servers | Yes: 2 models | Not stated | Vietnamese models: yes (Apache-2.0); other Vosk models vary |
| [VietNote ASR](https://github.com/kaisye/vietnote-asr) | 78M | Native; 640 ms chunks | Yes: about 27× real time on one M1 Max core | Yes, Vietnamese only, catches English words mixed in | Lower case, numbers as words; add-on steps restore digits, punctuation and capitals | No (CC-BY-NC-SA since 2026-11-25) |
| [Eliana-ASR 2.0](https://huggingface.co/nhathoangdev/Eliana-ASR-2.0-vi) | 363M | Native; 0.48 s chunks | Yes: about 3× real time on an M4 | Yes, Vietnamese only | Lower case, no punctuation, numbers as words | No (CC-BY-NC-SA) |
| [VieGem-ASR](https://huggingface.co/5CD-AI/VieGem-ASR) | 359M | Native; 0.48 s chunks | Not stated; examples use a GPU | Yes, Vietnamese only, tuned for English terms mixed in | Lower case, no punctuation, numbers as words | No (CC-BY-NC-SA, plus the Gemma terms) |
| [Gipformer](https://github.com/ggroup-ai-lab/gipformer) | 68M | Native in the 1.5 Streaming model; 640 ms chunks (the other checkpoints decode offline) | Not stated; ships int8 ONNX for sherpa-onnx | Yes, Vietnamese only, tuned for call centres | Not stated | No (CC-BY-NC-4.0 since 2026-12-17) |
| [ViStreamASR](https://github.com/nguyenvulebinh/ViStreamASR) | About 2.7 GB of weights | Native; 640 ms chunks | Yes: 0.3–0.4 real-time factor | Yes, Vietnamese only | Not stated | Not stated for the weights (code MIT) |
| [VietASR](https://github.com/dangvansam/viet-asr) | 86M | Sentence by sentence after VAD, with partial text for the sentence in progress | Yes: 28× real time on one EPYC core, 6.7× with partials | Yes, Vietnamese only | Capitals, punctuation, written numbers, word timestamps | Yes (Apache-2.0) |
| [tinyasr](https://github.com/dkaraush/tinyasr) | 30–38 MiB per language group | Live partial text for the sentence in progress, then a second pass over the finished recording; chunk size not stated | Yes: about 48× real time on a recent Android phone, in second-pass mode | Yes (one of 75) | Punctuation, capitals, word timestamps; Silero VAD and end-of-turn detection built in | GPL-3.0, models included: an app you distribute with them must release its source |
| [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) | 0.6B, 1.7B | Chunked: every 2 s it re-decodes all audio so far; vLLM backend only | No: GPU | Yes (one of 30 languages and 22 Chinese dialects) | Timestamps only through a separate aligner that does not cover Vietnamese, and none while streaming | Yes (Apache-2.0) |
| [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | 0.6B | Chunked: buffered windows (2 s in the example) | Not stated; built for NVIDIA GPUs | No (25 European languages) | Punctuation, capitals, word timestamps | Yes, with attribution (CC-BY-4.0) |
| Cohere Transcribe [2](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), [2 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) | 2B, 450M | Offline; vLLM can stream VAD segments | No claim; community GGUF builds run on CPU | Yes (one of 14) | Optional word timestamps | Yes (Apache-2.0) |
| [Parakeet CTC 0.6B Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese) | 0.6B | Not stated | Not stated; built for NVIDIA GPUs | Yes, with English mixed in | Timestamps; trained on text with punctuation and capitals | Yes (NVIDIA Open Model License) |
| [ChunkFormer (Vietnamese)](https://github.com/khanld/chunkformer) | 110M, 113M | Chunked long-form decoding with the large models; the ONNX export adds a native streaming session | Not stated | Yes, Vietnamese only | Timestamps | RNN-T weights: yes (CC-BY-4.0). CTC weights: no |
| Whisper [large-v3](https://huggingface.co/openai/whisper-large-v3), [turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | 1.55B, 809M | Offline (30 s window); wrappers such as [SimulStreaming](#streaming-servers) add streaming on top | No: GPU with about 10 or 6 GB | Yes (one of about 99) | Timestamps | Yes (MIT; the large-v3 card says Apache-2.0) |
| [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) | 39M to 1.55B | Offline | Not stated | Yes, Vietnamese only | Not stated | Yes (BSD-3-Clause); gated download |
| [VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR) | About 8.7B | Offline, up to 60 minutes in one pass | A separate BitNet build: real time on 3 CPU threads | Yes (one of 50+) | Speakers and timestamps | MIT, but Microsoft calls VibeVoice research-only |
| [Zipformer 30M RNNT (6000h)](https://huggingface.co/hynt/Zipformer-30M-RNNT-Streaming-6000h) | 30M | Native in the Streaming 6000h model; chunks of 16, 32 or 64 frames (0.32 to 1.28 s); the other checkpoint decodes offline | Yes: 12 s of audio in 0.3 s on Hugging Face's basic CPU tier | Yes, Vietnamese only | Not stated | No (CC-BY-NC-ND) |

For a Vietnamese agent, three models stream natively, list Vietnamese and can go into a closed-source commercial product: Nemotron 3.5 ASR Streaming on a GPU, Moonshine Tiny Streaming on a device, and Vosk's Vietnamese models. Most of the others come with a catch:

- **Non-commercial:** VietNote, Eliana, VieGem, Gipformer and hynt's Zipformer 30M. ViStreamASR states no licence for its weights.
- **Copyleft:** tinyasr is small enough for a phone or a browser, but its GPL-3.0 licence covers the models too.
- **Not streaming in the strict sense:** VietASR and Qwen3-ASR allow commercial use, but VietASR commits text only when a sentence ends and Qwen3-ASR re-decodes everything it has heard so far.
- **Extra work:** ChunkFormer's RNN-T weights allow commercial use, but native streaming needs its ONNX export.

Accuracy differs widely between these, so measure on your own calls.

### Models and toolkits

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Whisper](https://github.com/openai/whisper) | ![GitHub stars](https://badgen.net/github/stars/openai/whisper) | MIT | OpenAI's multilingual ASR model; the base for many of the projects below. Not streaming by design. |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | ![GitHub stars](https://badgen.net/github/stars/SYSTRAN/faster-whisper) | MIT | Whisper on CTranslate2: several times faster with less memory. |
| [WhisperX](https://github.com/m-bain/whisperX) | ![GitHub stars](https://badgen.net/github/stars/m-bain/whisperX) | BSD-2-Clause | Whisper with word-level timestamps and speaker diarization. |
| [Distil-Whisper](https://github.com/huggingface/distil-whisper) | ![GitHub stars](https://badgen.net/github/stars/huggingface/distil-whisper) | MIT | Distilled Whisper: much faster, near the original accuracy for English. |
| [NVIDIA Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | Hugging Face | CC-BY-4.0 | Fast, accurate ASR for 25 European languages, with timestamps. |
| [NVIDIA NeMo](https://github.com/NVIDIA-NeMo/Speech) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA-NeMo/Speech) | Apache-2.0 | Toolkit behind the Parakeet and Canary ASR models, with training and streaming inference. |
| [Qwen3-ASR](https://github.com/QwenLM/Qwen3-ASR) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-ASR) | Apache-2.0 | Multilingual ASR models from the Qwen team: 30 languages including Vietnamese, plus 22 Chinese dialects. Streams only on the vLLM backend. |
| [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/delayed-streams-modeling) | CC-BY-4.0 (weights) | Streaming STT (and TTS) built for realtime use, with semantic VAD. Code Apache-2.0 or MIT; the STT weights are CC-BY-4.0, so commercial use needs attribution. |
| [Moonshine](https://github.com/moonshine-ai/moonshine) | ![GitHub stars](https://badgen.net/github/stars/moonshine-ai/moonshine) | MIT | Very fast ASR for edge devices; compute scales with audio length instead of a fixed 30 s window. Streaming models, including Vietnamese Tiny, are MIT; the legacy non-streaming models for languages other than English stay under the non-commercial Moonshine Community License. |
| [SenseVoice](https://github.com/QwenAudio/SenseVoice) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/SenseVoice) | MIT | Fast multilingual ASR with emotion and audio-event tags; strong on Chinese, Japanese and Korean. |
| [FunASR](https://github.com/modelscope/FunASR) | ![GitHub stars](https://badgen.net/github/stars/modelscope/FunASR) | MIT | Industrial ASR toolkit with streaming Paraformer, VAD and punctuation models. |
| [Vosk](https://github.com/alphacep/vosk-api) | ![GitHub stars](https://badgen.net/github/stars/alphacep/vosk-api) | Apache-2.0 | Offline ASR for 20+ languages, including Vietnamese, on Raspberry Pi, Android and iOS, with a streaming API. Small models, modest accuracy. |
| [Voxtral](https://mistral.ai/news/voxtral/) | – | Apache-2.0 | Mistral's open-weight audio LLMs for transcription and spoken Q&A. Voxtral Mini 4B Realtime streams with a delay you choose (480 ms recommended) on one 16 GB GPU. |
| [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | Hugging Face | OpenMDW-1.1 | Multilingual streaming ASR with cache-aware chunks from 80 ms to 1.12 s and built-in punctuation and capitals; Vietnamese is one of its 40 locales. Built for NVIDIA GPUs; cleared for commercial use. |

### Streaming servers

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [WhisperLiveKit](https://github.com/QuentinFuxa/WhisperLiveKit) | ![GitHub stars](https://badgen.net/github/stars/QuentinFuxa/WhisperLiveKit) | Apache-2.0 | Local realtime STT server with streaming policies, diarization and a web UI. |
| [WhisperLive](https://github.com/collabora/WhisperLive) | ![GitHub stars](https://badgen.net/github/stars/collabora/WhisperLive) | MIT | Near-live Whisper transcription over WebSockets, with faster-whisper and TensorRT backends. |
| [SimulStreaming](https://github.com/ufal/SimulStreaming) | ![GitHub stars](https://badgen.net/github/stars/ufal/SimulStreaming) | MIT | Streaming Whisper for transcription and translation, from the authors of whisper_streaming, which it replaces. Runs about five times faster than its predecessor, according to the project. |
| [RealtimeSTT](https://github.com/KoljaB/RealtimeSTT) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeSTT) | Apache-2.0 | Low-latency STT library with VAD and wake word built in. |
| [Speaches](https://github.com/speaches-ai/speaches) | ![GitHub stars](https://badgen.net/github/stars/speaches-ai/speaches) | MIT | OpenAI-API-compatible server for faster-whisper, Kokoro and Piper, including a realtime endpoint. |

### On-device runtimes

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | ![GitHub stars](https://badgen.net/github/stars/ggml-org/whisper.cpp) | MIT | Whisper in C/C++; runs on CPUs, Apple Silicon, Android and in WebAssembly. |
| [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | ![GitHub stars](https://badgen.net/github/stars/k2-fsa/sherpa-onnx) | Apache-2.0 | Offline STT, TTS, VAD, wake word and diarization on ONNX Runtime, for every platform including Raspberry Pi and RISC-V. |
| [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp) | ![GitHub stars](https://badgen.net/github/stars/handy-computer/transcribe.cpp) | MIT | ggml inference for 16+ speech-to-text model families. |
| [audio.cpp](https://github.com/0xShug0/audio.cpp) | ![GitHub stars](https://badgen.net/github/stars/0xShug0/audio.cpp) | Apache-2.0 | Pure C++ ggml engine for TTS, STT, VAD and voice conversion models. Model weights keep their own licences. |
| [FluidAudio](https://github.com/FluidInference/FluidAudio) | ![GitHub stars](https://badgen.net/github/stars/FluidInference/FluidAudio) | Apache-2.0 | Swift package running STT, TTS, VAD and diarization models on Core ML. |
| [speech-swift](https://github.com/soniqo/speech-swift) | ![GitHub stars](https://badgen.net/github/stars/soniqo/speech-swift) | Apache-2.0 | ASR, TTS, VAD and diarization for Apple Silicon on MLX and Core ML. |
| [mlx-audio](https://github.com/Neywa-Labs/mlx-audio) | ![GitHub stars](https://badgen.net/github/stars/Neywa-Labs/mlx-audio) | MIT | TTS, STT and speech-to-speech on Apple's MLX. |
| [tinyasr](https://github.com/dkaraush/tinyasr) | ![GitHub stars](https://badgen.net/github/stars/dkaraush/tinyasr) | GPL-3.0 | Speech recognition for phones, desktops and browsers in 75 languages including Vietnamese, with models of 30–38 MiB. Live partial results, VAD and end-of-turn detection built in. The GPL covers the models too, so an app you distribute with them must release its source. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Text-to-speech

For agents, look at time to first audio, streaming input (start speaking before the LLM has finished), and the licence of the weights, which is often stricter than the code's.

### Choosing an open TTS model

Checked against each project's README, model card and licence on 2026-12-17 (ZONOS3-Mini and ZeroTTS on 2026-12-22). "Not stated" means the project does not say, not that the model cannot do it; first-audio times are the project's own, and the hardware is named only where the cell gives it. "Not listed" means the card does not name Vietnamese, and a listed language can still be weak: listen before you choose.

**Streaming** says how soon audio can start. *Text in* means the model takes the LLM's tokens as they arrive and can start speaking before the sentence is finished. *Audio out* means it plays the first chunk while it generates the rest, but needs the text first. *Sentence by sentence* means it waits for each sentence.

| Model | Size | Streaming | Real time on CPU | Voice cloning | Vietnamese | Weights for commercial use |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [MOSS-TTS-Realtime](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Realtime) | 1.7B | Text in and audio out; first audio in 180 ms on an L20 GPU, after warm-up | Not stated | Yes | Not listed (20 languages) | Yes (Apache-2.0) |
| [Fun-CosyVoice 3](https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512) | 0.5B | Text in and audio out; as low as 150 ms | Not stated | Yes | Not listed (9 languages and Chinese dialects) | Yes (Apache-2.0) |
| [VibeVoice-Realtime](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) | 0.5B LLM, about 1B in all | Audio out, first audio in about 200–300 ms; text in is advertised, but the project's own to-do list marks it unfinished | Real time on an NVIDIA T4 and an M4 Pro Mac; no CPU-only claim | No: 25 bundled voices, by design | No: English, plus 9 experimental languages | MIT, but Microsoft does not recommend commercial use and marks every output with an audible disclaimer and a watermark |
| [Orpheus TTS](https://github.com/canopyai/Orpheus-TTS) | 3B (Llama 3.2) | Audio out, about 200 ms; text in mentioned but not documented | Through orpheus-cpp; no speed stated | Claimed, but only by prompting the pretrained model, which was not trained for it; the tuned model has 8 preset voices | Not listed (English; 7 more as research releases) | Apache-2.0 on the cards; built on Llama 3.2 3B, which the README does not discuss |
| [VieNeu-TTS v3 Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo) | About 130M | Audio out; first audio in 115 ms on an RTX 3060, and on CPU about 300 ms (fp32, the default) or 140 ms (int8, needs a CPU with VNNI) | Yes: about 2× real time on a 12th-gen Core i5 | Yes, from 3–8 s | Yes (Vietnamese and English) | Yes (Apache-2.0); v4 is API-only |
| [ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini) | 100M active | Audio out, on the GPU server and on the C++ server that also runs on CPU; first-audio time not stated | Runs on CPU through C++/ggml, speed not stated; the project's "real time on phones and laptops" does not say whether that is on the CPU or the GPU | Yes, from a reference clip | Yes (one of 43) | Yes (Apache-2.0; code MIT) |
| [ZeroTTS](https://github.com/zeroweight-ai/ZeroTTS) | 202M | Audio out; first audio in about 70 ms on 8 CPU threads | Yes: about 2× real time | Not in the open release: 8 preset voices, and others can only be made on the maker's platform | Yes, Vietnamese only | Yes (MIT) |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) | 100M; English-only models down to 2M | Audio out, about 200 ms | Yes: about 6× real time on 2 cores of an M4 MacBook Air | Yes | Not listed (7 European languages) | Yes, with attribution (CC-BY-4.0), but some bundled voices are non-commercial; gated download, cloning only with consent |
| [NeuTTS Air, Nano](https://github.com/neuphonic/neutts) | Air 360M active (552M in all), Nano 120M active (229M) | Audio out (GGUF builds) | Yes on laptops; on a mid-range phone the published speed falls short of real time | Yes, from 3 s | Not listed (English; Nano also French, German, Spanish) | Air: yes (Apache-2.0). Nano: free only below USD 5 million annual revenue |
| [Vui](https://github.com/fluxions-ai/vui) | 219M active | Audio out, in about 80 ms frames on a GPU or Mac; chunked on the CPU build | Yes, with its C engine; first audio about 1 s in | Yes, 30 s or more recommended; 4 preset voices sound better | No (English) | Yes (Apache-2.0) |
| [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) | 2B | Audio out | Not stated; about 8 GB of GPU memory, and a community build is slower than real time on an M4 Pro GPU | Yes | Yes (one of 30) | Yes (Apache-2.0) |
| [MOSS-TTS v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5) | 8B; 4B Local Transformer | Audio out with the 4B Local Transformer; no streaming claim for the 8B | Not stated | Yes | Yes (one of 31) | Yes (Apache-2.0) |
| [Fish Audio Drama 3](https://huggingface.co/fishaudio/drama-3) | 35B MoE, 3B active | Audio out, under 100 ms on an H200 | Not stated; benchmarked on H200 GPUs | Yes | Listed on the card | Free while you and your affiliates (and a client you deploy for) stay below USD 500,000 annual revenue; your agent's spoken replies are allowed, offering TTS to others as a service is not; the older S2 Pro is non-commercial |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Small VITS voices | Sentence by sentence; voices split for streaming can start within a sentence (C API) | Not stated | No: preset voices | Yes: 3 voices | Per voice: of the Vietnamese ones only `vais1000-medium` is on Piper's commercial-use list (retrained copy only); engine GPL-3.0 |
| [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) | 99M | Not stated | Yes, no GPU needed | No: 10 preset voices | Yes (one of 31) | Yes (OpenRAIL-M: its use restrictions pass on to your users); repository archived |
| [Magpie TTS Multilingual](https://huggingface.co/nvidia/magpie_tts_multilingual_357m) | 364M | Not stated | Not stated; supported hardware is NVIDIA GPUs | No: 5 preset voices | Yes (one of 12) | Yes (NVIDIA Open Model License) |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | 0.6B, 1.7B | Claimed (as low as 97 ms), but the open-source package says it does not yet stream input or output | Not stated | Yes, from 3 s (Base models) | Not listed (10 languages) | Yes (Apache-2.0) |
| [Kokoro](https://github.com/hexgrad/kokoro) | 82M | Chunks per sentence; no streaming claim | Not stated | No: 54 preset voices | Not listed (8 languages) | Yes (Apache-2.0) |
| [Kitten TTS 2](https://github.com/KittenML/KittenTTS) | 7M to 82M; 1.7B | Chunks of about 380 characters; short replies do not stream | Yes, down to one phone CPU thread | 1.7B: yes, from 5–30 s; not stated for the small models | Not listed (8 to 20 languages by size) | Small models: yes (Apache-2.0). 1.7B: free only until annual revenue or total funding passes USD 1 million |
| [Chatterbox](https://github.com/resemble-ai/chatterbox) | 110M to 500M | Not stated | Nano: 3× real time on 8 cores | Yes | Not listed (23 languages) | Yes (MIT); every output watermarked; retired in August 2026 |
| [IndexTTS-2.5](https://github.com/index-tts/index-tts) | About 0.8B | Not stated | No: about 6 GB NVIDIA GPU | Yes | No (5 languages) | Yes, unless you or an affiliate pass 100 million monthly active users or RMB 1 billion annual revenue (bilibili licence) |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice) | About 0.6B | Not stated | Not stated | Yes, 3–10 s reference recommended | Yes (one of 600+) | No (CC-BY-NC) |
| [F5-TTS v1 Base](https://github.com/SWivid/F5-TTS) | Not stated | Not stated | Not stated | Yes | Not listed (trained on Chinese and English) | No (CC-BY-NC) |

For a Vietnamese agent, start from what you need:

- **Real time on a CPU, streaming, commercial use:** VieNeu-TTS v3 Turbo and ZeroTTS, both built for Vietnamese. VieNeu also clones voices; ZeroTTS has eight preset ones.
- **GPU, streaming, cloning, commercial use:** ZONOS3-Mini (also runs on a CPU, but measure its speed there first), VoxCPM2 and MOSS-TTS v1.5 (its 4B checkpoint), and Fish Audio Drama 3 under a revenue cap.
- **Fixed voices:** Supertonic 3, Magpie and Piper.
- **Non-commercial:** OmniVoice, and most of the fine-tunes in [Vietnamese text-to-speech](#vietnamese-text-to-speech).

Listen to each one with your own sentences before you choose, including names, numbers and English words.

### Fast and streaming models

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Kokoro](https://github.com/hexgrad/kokoro) | ![GitHub stars](https://badgen.net/github/stars/hexgrad/kokoro) | Apache-2.0 | 82M-parameter TTS with quality far above its size, and 54 preset voices in 8 languages. Fast enough to synthesise sentence by sentence; it does not stream within a sentence. |
| [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-TTS) | Apache-2.0 | Multilingual TTS with voice cloning from 3 s and voice design. Low-latency streaming is claimed, but the open-source package does not yet stream input or output; [faster-qwen3-tts](#serving) adds streaming. |
| [CosyVoice](https://github.com/QwenAudio/CosyVoice) | ![GitHub stars](https://badgen.net/github/stars/QwenAudio/CosyVoice) | Apache-2.0 | Multilingual streaming TTS with low first-packet latency. |
| [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/pocket-tts) | CC-BY-4.0 (weights) | Small TTS from Kyutai that runs in real time on CPU. Code MIT; the weights are CC-BY-4.0 behind a Hugging Face access form, and some bundled voices are non-commercial. |
| [KittenTTS](https://github.com/KittenML/KittenTTS) | ![GitHub stars](https://badgen.net/github/stars/KittenML/KittenTTS) | Apache-2.0 | Tiny TTS (and now ASR) models for CPU and edge devices. The small models are Apache-2.0; the 1.7B Kitten TTS 2 is under a community licence that ends once annual revenue or total funding passes USD 1 million. |
| [NeuTTS](https://github.com/neuphonic/neutts) | ![GitHub stars](https://badgen.net/github/stars/neuphonic/neutts) | Other | On-device TTS with instant voice cloning; GGUF builds run on phones. NeuTTS Air is Apache-2.0; Nano and 2E are under Neuphonic's own licence, free for commercial use only below USD 5 million annual revenue. |
| [Vui](https://github.com/fluxions-ai/vui) | ![GitHub stars](https://badgen.net/github/stars/fluxions-ai/vui) | Apache-2.0 | Small conversational TTS trained on real conversations; streams on CPU and ships with a reference voice assistant. |
| [Orpheus TTS](https://github.com/canopyai/Orpheus-TTS) | ![GitHub stars](https://badgen.net/github/stars/canopyai/Orpheus-TTS) | Apache-2.0 | Llama-based TTS with emotion tags and streaming. |
| [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | ![GitHub stars](https://badgen.net/github/stars/OpenMOSS/MOSS-TTS) | Apache-2.0 | Model family for long-form speech, dialogue and real-time streaming TTS. |
| [VibeVoice](https://github.com/microsoft/VibeVoice) | ![GitHub stars](https://badgen.net/github/stars/microsoft/VibeVoice) | MIT | Microsoft's open voice models: Realtime-0.5B for streaming TTS, plus offline and streaming speech recognition. The code for the older long-form, multi-speaker TTS was removed in September 2025. Microsoft does not recommend commercial use, and the realtime TTS marks every output with an audible disclaimer and a watermark. |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/piper1-gpl) | GPL-3.0 | Fast local TTS used by Home Assistant; dozens of languages, runs on a Raspberry Pi. GPL-3.0 (the older MIT repo is archived). |
| [RealtimeTTS](https://github.com/KoljaB/RealtimeTTS) | ![GitHub stars](https://badgen.net/github/stars/KoljaB/RealtimeTTS) | Apache-2.0 | Low-latency wrapper that streams text into many TTS engines. |

### Expressive and voice-cloning models

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [OmniVoice](https://github.com/k2-fsa/OmniVoice) | ![GitHub stars](https://badgen.net/github/stars/k2-fsa/OmniVoice) | CC-BY-NC (weights) | Zero-shot voice-cloning TTS for 600+ languages. Code Apache-2.0; the maintainers say the pretrained weights are CC-BY-NC and no commercial checkpoint exists yet. |
| [VoxCPM](https://github.com/OpenBMB/VoxCPM) | ![GitHub stars](https://badgen.net/github/stars/OpenBMB/VoxCPM) | Apache-2.0 | Tokenizer-free multilingual TTS with voice design and cloning. |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | ![GitHub stars](https://badgen.net/github/stars/SWivid/F5-TTS) | CC-BY-NC (weights) | Flow-matching zero-shot TTS. Code MIT; the base weights are CC-BY-NC. |
| [Fish Speech](https://github.com/fishaudio/fish-speech) | ![GitHub stars](https://badgen.net/github/stars/fishaudio/fish-speech) | Other (weights) | Multilingual TTS with strong voice cloning; the flagship is now Drama 3 (35B MoE, 3B active). Its weights are under the Fish Audio Community License: free while you and your affiliates stay below USD 500,000 annual revenue; an agent's own spoken replies are allowed, but offering TTS to others as a service is not. The older S2 Pro weights stay non-commercial. |
| [IndexTTS](https://github.com/index-tts/index-tts) | ![GitHub stars](https://badgen.net/github/stars/index-tts/index-tts) | Other | Zero-shot TTS with emotion and speed control, from bilibili; IndexTTS-2.5 speaks Chinese, English, Japanese, Spanish and Arabic. Its licence allows commercial use unless you or an affiliate exceed 100 million monthly active users or RMB 1 billion annual revenue. |
| [Dia](https://github.com/nari-labs/dia) | ![GitHub stars](https://badgen.net/github/stars/nari-labs/dia) | Apache-2.0 | Generates realistic two-speaker dialogue, including laughs and pauses, in one pass. |
| [Sesame CSM](https://github.com/SesameAILabs/csm) | ![GitHub stars](https://badgen.net/github/stars/SesameAILabs/csm) | Apache-2.0 | Conversational speech model that uses the dialogue context to choose prosody. No commits since May 2025. |
| [Higgs Audio](https://github.com/boson-ai/higgs-audio) | ![GitHub stars](https://badgen.net/github/stars/boson-ai/higgs-audio) | Other (weights) | Text-audio foundation model for expressive speech and multi-speaker dialogue. This repository holds v2; the newer v3 (4B) is released separately under a research and non-commercial licence, and production use needs a licence from Boson AI. |
| [ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini) | ![GitHub stars](https://badgen.net/github/stars/Zyphra/ZONOS3-Mini) | MIT, Apache-2.0 (weights) | Compact TTS (100M active parameters) with voice cloning, voice design by age, accent and texture, and emotion and pace control down to single words. Runs in real time on phones, laptops and in the browser, streams through SGLang-Omni or its own servers, and its card lists Vietnamese. Successor to [Zonos](https://github.com/Zyphra/Zonos). |
| [ChatTTS](https://github.com/2noise/ChatTTS) | ![GitHub stars](https://badgen.net/github/stars/2noise/ChatTTS) | CC-BY-NC (weights) | Conversational TTS for Chinese and English. Code AGPL-3.0, weights non-commercial. |
| [Coqui TTS (Idiap fork)](https://github.com/idiap/coqui-ai-TTS) | ![GitHub stars](https://badgen.net/github/stars/idiap/coqui-ai-TTS) | CPML (XTTS weights) | Maintained fork of Coqui TTS, home of XTTS-v2. XTTS weights use the non-commercial CPML. |
| [Chatterbox](https://github.com/resemble-ai/chatterbox) | ![GitHub stars](https://badgen.net/github/stars/resemble-ai/chatterbox) | MIT | Expressive TTS with zero-shot voice cloning and emotion control, including the faster Turbo; no streaming claim. Retired in August 2026: still available, no longer maintained. Every output carries a PerTh watermark. |

### Serving

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Chatterbox TTS API](https://github.com/travisvn/chatterbox-tts-api) | ![GitHub stars](https://badgen.net/github/stars/travisvn/chatterbox-tts-api) | AGPL-3.0 | OpenAI-compatible local API for Chatterbox. |
| [faster-qwen3-tts](https://github.com/andimarafioti/faster-qwen3-tts) | ![GitHub stars](https://badgen.net/github/stars/andimarafioti/faster-qwen3-tts) | MIT | Real-time streaming inference for Qwen3-TTS. |
| [SGLang-Omni](https://github.com/sgl-project/sglang-omni) | ![GitHub stars](https://badgen.net/github/stars/sgl-project/sglang-omni) | Apache-2.0 | High-throughput serving runtime for omni and speech models. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Speech-to-speech models

One model listens and speaks directly, without a separate STT → LLM → TTS chain. That cuts latency and keeps tone of voice, at the cost of less control over what the agent says.

**Live or realtime?** The names are vendor branding, not architecture: Gemini *Live* (`gemini-live-1`) works like OpenAI *Realtime*, Gemini Live Duplex (`gemini-live-duplex-1`, beta) listens while it speaks, and Azure Voice *Live* is something else again. What matters is who decides when to speak, where reasoning and tools run, and what tells you a reply is finished:

| Shape | Examples | Turns | Reasoning and tools | End of a reply |
| :--- | :--- | :--- | :--- | :--- |
| Turn-based speech-to-speech | OpenAI Realtime API, Gemini Live API (`gemini-live-1`), xAI Grok Voice | The provider's VAD ends the user's turn; push-to-talk clients can commit audio or mark activity themselves | Inside the same voice model | A per-response event (`response.done`, `turn_complete`) |
| Full duplex with delegation | OpenAI GPT-Live | The model listens while it speaks and decides when to talk; stream audio continuously and never commit | A separate backend: a Responses model with tools, or your own agent | No per-reply audio event: track playback on the client |
| Managed voice layer | Azure Voice Live | Server-side turn detection, noise suppression and echo cancellation | A realtime model, or a text model wrapped in Azure speech-to-text and text-to-speech | Realtime-style events, mostly compatible with the Azure OpenAI Realtime API |

A turn-based session is the simplest: speech, reasoning and tool calls happen in one place. Delegation fits when tools, permissions and state already live in a backend you run, and you want a voice that can overlap with the user in front of it. Interrupting the voice does not cancel delegated work, so ask for confirmation before tools that change anything. Moving between them is a migration, not a model swap: the events, tool flow and completion signals differ (see OpenAI's [migration guide](https://developers.openai.com/api/docs/guides/live-migration)).

**What "speech-to-speech" can mean.** Model cards use the term for different designs, and the difference decides what else you still have to build:

- **Speaks itself.** One model takes audio in and produces audio out (Moshi, PersonaPlex, Sophon-Realtime). The voices are the ones the model supports.
- **Hears directly, answers in text.** The model replaces speech-to-text but not text-to-speech (Ultravox, Fish Audio Realtime1-Mini). You keep your own TTS and its voices. AmphionLive sits in between: its listening model writes text, and a separate Talker model it ships speaks it.
- **Full duplex or turn-based.** A full-duplex model listens while it speaks and decides itself when to talk and when to stop. A turn-based one still needs [VAD](#voice-activity-detection-and-audio-cleanup) and [turn detection](#turn-detection) around it, as a cascade does. Fish Audio ships its turn detector as a separate model.

### Choosing an open model

Checked against each project's README, model card and licence on 2026-12-17. "Not listed" means the card does not name the language, not that the model fails at it, and a listed language can still be weak: test on your own recordings. Memory needs are in the entries below where the project states them.

| Model | Speaks itself | Turns | Size | Tools | Vietnamese | Weights for commercial use |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [Sophon-Realtime v2](https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B) | Yes | Full duplex | 29B | Yes | One of 14 languages | Yes (Apache-2.0) |
| [AmphionLive 1.0](https://github.com/AmphionTeam/AmphionLive) | Through its separate 2.2B Talker | Full duplex | 0.6B to 9B | Yes | Not listed | Yes (Apache-2.0) |
| [MiniCPM-o 4.5](https://huggingface.co/openbmb/MiniCPM-o-4_5) | Yes | Full or half duplex | 9B | Not stated | Not listed (speech in English and Chinese) | Yes (Apache-2.0) |
| [Moshi](https://github.com/kyutai-labs/moshi) | Yes | Full duplex | 7B | No | Not listed (English) | Yes, with attribution (CC-BY 4.0) |
| [MoshiRAG](https://github.com/kyutai-labs/moshi-rag) | Yes | Full duplex | 7.7B plus a retrieval LLM | Retrieval only | Not listed (English) | Yes, with attribution (CC-BY 4.0) |
| [PersonaPlex](https://huggingface.co/nvidia/personaplex-7b-v1) | Yes | Full duplex | 8B | Not stated | Not listed (English) | Yes (NVIDIA Open Model License) |
| [FLM-Audio](https://github.com/cofe-ai/flm-audio) | Yes | Full duplex | 8B | Not stated | Not listed (Chinese and English) | No: research use, ask the authors |
| [Fish Audio Realtime1-Mini](https://huggingface.co/fishaudio/realtime1-mini-thinker) | No: text out, add a TTS | Full duplex with its separate turn detector | 35B MoE, 3B active | Yes | Not listed; the turn detector covers 10 languages, not Vietnamese | Commercial use free only below USD 500,000 revenue a year; not licensed as an inference API for others |
| [Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) | Instruct checkpoint only | Turn-based | 30B MoE, 3B active | Yes | Hears it, does not speak it | Yes (Apache-2.0) |
| [Step-Audio 2 mini](https://huggingface.co/stepfun-ai/Step-Audio-2-mini) | Yes | Turn-based | 8B | Yes | Not listed (English and Chinese) | Yes (Apache-2.0) |
| [Ultravox](https://github.com/fixie-ai/ultravox) | No: text out, add a TTS | Turn-based | Adapter on a separate LLM, 8B and up | Not stated | Hears it (listed on the card) | Adapter MIT; the base LLM keeps its own licence |
| [Kimi-Audio](https://github.com/MoonshotAI/Kimi-Audio) | Yes | Turn-based | About 10B | Not stated | Not listed (English and Chinese) | Yes (MIT on the card; Qwen-derived parts Apache-2.0) |
| [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) | Yes | Turn-based | 9B | Not stated | Not listed (Chinese and English) | After registering with Zhipu |
| [Mini-Omni2](https://github.com/gpt-omni/mini-omni2) | Yes | Turn-based | 0.5B backbone | Not stated | Not listed (English) | Yes (MIT) |

### Full-duplex and speech-to-speech

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Sophon-Realtime](https://github.com/adventists-ai/sophon-realtime) | ![GitHub stars](https://badgen.net/github/stars/adventists-ai/sophon-realtime) | Apache-2.0 | Full-duplex voice model (v2, 29B) that keeps reasoning in a parallel stream while it talks and calls tools itself. Its authors list 14 languages including Vietnamese; one 80 GB GPU, 32 GB at 4-bit, or about 23 GB on an Apple-silicon Mac. |
| [AmphionLive](https://github.com/AmphionTeam/AmphionLive) | ![GitHub stars](https://badgen.net/github/stars/AmphionTeam/AmphionLive) | Apache-2.0 | Full-duplex voice agent from the Amphion team: a 0.6B to 9B model listens in 80 ms frames, calls tools and hands longer work to coding agents, and a separate 2.2B Talker speaks. The 9B needs about 28 GiB in BF16; a 4-bit MLX build runs on a Mac. |
| [MiniCPM-o](https://github.com/OpenBMB/MiniCPM-V) | ![GitHub stars](https://badgen.net/github/stars/OpenBMB/MiniCPM-V) | Apache-2.0 | 9B omni model (MiniCPM-o 4.5) that sees, listens and speaks at once, in full- or half-duplex mode; spoken conversation in English and Chinese. With llama.cpp-omni it runs half duplex on a 16 GB Apple-silicon Mac. |
| [Moshi](https://github.com/kyutai-labs/moshi) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/moshi) | Apache-2.0, CC-BY-4.0 (weights) | Full-duplex speech-text model from Kyutai: listens and speaks at the same time, with about 200 ms latency. English only; the PyTorch version needs a 24 GB GPU, and there are MLX and Rust versions. |
| [MoshiRAG](https://github.com/kyutai-labs/moshi-rag) | ![GitHub stars](https://badgen.net/github/stars/kyutai-labs/moshi-rag) | Apache-2.0, CC-BY-4.0 (weights) | Moshi that looks things up while it talks: a separate text LLM answers retrieval requests in the background. English, one female voice. |
| [PersonaPlex](https://github.com/NVIDIA/personaplex) | ![GitHub stars](https://badgen.net/github/stars/NVIDIA/personaplex) | NVIDIA Open Model License (weights) | NVIDIA's full-duplex speech-to-speech model with controllable voice and role, built on Moshi's weights. English only. Weights under the NVIDIA Open Model License, which allows commercial use. |
| [FLM-Audio](https://github.com/cofe-ai/flm-audio) | ![GitHub stars](https://badgen.net/github/stars/cofe-ai/flm-audio) | Other (weights) | 8B natively full-duplex model for Chinese and English; needs at least 20 GB of GPU memory. The code is Apache-2.0, but the README and model card limit the weights to research use. |
| [Fish Audio Realtime1-Mini](https://huggingface.co/fishaudio/realtime1-mini-thinker) | Hugging Face | Other | Hears speech directly and answers in text or tool calls (35B MoE, 3B active); pair it with a streaming TTS to speak and with its separate [turn detector](#turn-detection) for full duplex. Needs Fish Audio's own runtime code. Fish Audio Community License: commercial use is free only below USD 500,000 annual revenue, and offering the model to others as an inference API is not licensed (running it inside your own application is). |
| [Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) | ![GitHub stars](https://badgen.net/github/stars/QwenLM/Qwen3-Omni) | Apache-2.0 | End-to-end omni-modal model (text, audio, image, video) with streaming speech output and audio function calls. Hears 19 languages including Vietnamese but speaks 10, not Vietnamese; only the Instruct checkpoint speaks. |
| [Step-Audio 2](https://github.com/stepfun-ai/Step-Audio2) | ![GitHub stars](https://badgen.net/github/stars/stepfun-ai/Step-Audio2) | Apache-2.0 | End-to-end speech-to-speech model from StepFun with paralinguistic understanding and tool calling. Open weights are the 8B mini only. |
| [Ultravox](https://github.com/fixie-ai/ultravox) | ![GitHub stars](https://badgen.net/github/stars/fixie-ai/ultravox) | MIT | Multimodal LLM that takes speech directly, without a separate STT step, and answers in text for your TTS to speak. Open weights on Llama, Gemma, Qwen and GLM backbones, each under its own licence. |
| [Kimi-Audio](https://github.com/MoonshotAI/Kimi-Audio) | ![GitHub stars](https://badgen.net/github/stars/MoonshotAI/Kimi-Audio) | MIT | 7B audio foundation model for ASR, audio understanding and voice chat. The README puts the Qwen-derived code under Apache-2.0 and the rest under MIT. |
| [GLM-4-Voice](https://github.com/zai-org/GLM-4-Voice) | ![GitHub stars](https://badgen.net/github/stars/zai-org/GLM-4-Voice) | Other (weights) | End-to-end Chinese-English voice chat model from Zhipu. Code under Apache-2.0; commercial use of the weights requires registering with Zhipu. |
| [Mini-Omni2](https://github.com/gpt-omni/mini-omni2) | ![GitHub stars](https://badgen.net/github/stars/gpt-omni/mini-omni2) | MIT | Small open model (0.5B backbone) with vision and speech in and speech out, trained on English only. Interruption is listed as a feature, but its roadmap still marks it unfinished. |

### Commercial realtime APIs

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [OpenAI Realtime API](https://developers.openai.com/api/docs/guides/realtime) | – | Commercial | Speech-to-speech over WebRTC, WebSocket or SIP, with tool calling. |
| [OpenAI GPT-Live](https://developers.openai.com/api/docs/guides/live) | – | Commercial | Full-duplex voice model that listens while it speaks and hands reasoning and tools to a Responses model or to your own agent. Separate API and events from the Realtime API. |
| [Gemini Live API](https://aistudio.google.com/docs/live-api) | – | Commercial | Bidirectional voice and video with native audio and tool use: the turn-based `gemini-live-1`, and `gemini-live-duplex-1` (beta), a full-duplex model over WebRTC or WebSocket. |
| [Amazon Nova Sonic](https://aws.amazon.com/nova/models/) | – | Commercial | Speech-to-speech model on Bedrock. Nova 2 Sonic has voices in seven languages, not Vietnamese. |
| [Ultravox Realtime](https://www.ultravox.ai/) | – | Commercial | Hosted Ultravox with telephony. |
| [xAI Grok Voice](https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech) | – | Commercial | Grok speech-to-speech over a Realtime-style WebSocket, with server VAD, function calling and hosted search tools. |
| [Azure Voice Live](https://learn.microsoft.com/azure/ai-services/speech-service/voice-live) | – | Commercial | Managed voice layer on Azure: realtime models or text models with Azure speech around them, plus server-side noise suppression, echo cancellation and avatars. |
| [Soniox Omnio](https://soniox.com/omnio) | – | Commercial | Full-duplex realtime interaction model that takes speech, text, on-screen state and app events, and answers by voice, by calling tools in parallel or by updating your interface, without an external LLM. More than 60 languages, including Vietnamese. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Wake word

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [openWakeWord](https://github.com/dscripka/openWakeWord) | ![GitHub stars](https://badgen.net/github/stars/dscripka/openWakeWord) | Apache-2.0 | Open wake-word detection, trainable on synthetic speech. |
| [microWakeWord](https://github.com/OHF-Voice/micro-wake-word) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/micro-wake-word) | Apache-2.0 | Wake-word training framework for microcontrollers; used by ESPHome voice devices. |
| [ESP-SR](https://github.com/espressif/esp-sr) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-sr) | Other | Espressif's speech library: WakeNet wake words, MultiNet commands and an audio front end. Espressif's MIT-style licence covers use on Espressif chips only. |
| [Porcupine](https://github.com/Picovoice/porcupine) | ![GitHub stars](https://badgen.net/github/stars/Picovoice/porcupine) | Commercial, free tier | Commercial on-device wake-word engine, free for personal use. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Devices and IoT

Voice agents in hardware: AI toys and companions, desktop robots (embodied AI), wearables, smart speakers and other smart-home and IoT devices (AIoT). Most designs keep the microphone, wake word, echo cancellation and audio codec on the device and stream audio to a server that runs STT, the LLM and TTS (or a speech-to-speech model). The device then exposes its hardware (volume, lights, servos, camera) as tools the LLM can call, increasingly over MCP.

### XiaoZhi ecosystem

[XiaoZhi](https://github.com/78/xiaozhi-esp32) is the most widely used open firmware for ESP32 voice assistants, and other projects reuse its protocol. How the pieces fit:

- **Device:** wakes on a keyword with ESP-SR, encodes speech as Opus (16 kHz, 60 ms frames) and streams it over **WebSocket** or **MQTT + UDP**. Boards with hardware echo cancellation support full-duplex conversation, so the user can interrupt.
- **Server:** receives the audio, runs a cascade or a realtime model, and streams Opus back with JSON messages for the transcript, subtitles and the face to show (`stt`, `tts`, `llm` with an emotion).
- **Device MCP:** the firmware is an MCP server. The backend calls `tools/list` and `tools/call` over the same connection to turn the volume, move servos or take a photo.
- **Cloud MCP endpoint:** tools on your computer or server connect to an MCP endpoint, so the LLM can also send email, search a knowledge base or control a smart home.
- **OTA endpoint:** on boot the device fetches its WebSocket or MQTT address, activation code and firmware updates from an HTTP endpoint, which is how you point it at a self-hosted server.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [XiaoZhi ESP32](https://github.com/78/xiaozhi-esp32) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-esp32) | MIT | MIT firmware for ESP32, C3, C5, C6, S3 and P4: offline wake word, WebSocket or MQTT + UDP transport, full-duplex on boards with echo cancellation, device-side MCP, speaker ID with 3D-Speaker, screens, cameras and 4G. Over 130 boards, including the Otto and ElectronBot robots and the ESP-Hi robot dog. |
| [xiaozhi-sf32](https://github.com/78/xiaozhi-sf32) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-sf32) | MIT | XiaoZhi on SiFli SF32 Bluetooth chips. |
| [XiaoZhi guides](https://docs.xiaozhi.me/en/) | – | – | Official documentation: flashing firmware, breadboard builds and the console at xiaozhi.me. |
| [WebSocket protocol](https://github.com/78/xiaozhi-esp32/blob/main/docs/websocket.md) | – | – | The device–server protocol: hello handshake, Opus audio frames, listen/stt/tts/llm messages and MCP payloads. The starting point for writing a compatible server or client. |
| [Device MCP guide](https://github.com/78/xiaozhi-esp32/blob/main/docs/mcp-usage.md) | – | – | How to register tools on the device (`AddTool`, user-only tools) and how the backend discovers and calls them. |
| [Custom board guide](https://github.com/78/xiaozhi-esp32/blob/main/docs/custom-board.md) | – | – | How to add your own hardware: audio codec, display, buttons and LEDs. |
| [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/xiaozhi-esp32-server) | MIT | The most complete self-hosted server (Python, with a Java/Vue management console): pluggable ASR, LLM, vision LLM and TTS, multi-user voiceprint recognition, memory, RAGFlow knowledge base, MCP endpoint and MQTT + UDP gateway. Docs mainly in Chinese. |
| [xiaozhi-esp32-server-java](https://github.com/joey-zhou/xiaozhi-esp32-server-java) | ![GitHub stars](https://badgen.net/github/stars/joey-zhou/xiaozhi-esp32-server-java) | MIT | Java server and management platform: device monitoring, custom voices, role switching and conversation history. |
| [xiaozhi-esp32-server-golang](https://github.com/hackers365/xiaozhi-esp32-server-golang) | ![GitHub stars](https://badgen.net/github/stars/hackers365/xiaozhi-esp32-server-golang) | MIT | Go server with WebSocket and MQTT + UDP, voiceprint recognition, voice cloning, knowledge base and remote MCP. |
| [xiaozhi-server-go](https://github.com/AnimeAIChat/xiaozhi-server-go) | ![GitHub stars](https://badgen.net/github/stars/AnimeAIChat/xiaozhi-server-go) | Other | Another Go implementation of the XiaoZhi server. Apache-2.0 with extra conditions: no multi-tenant service without permission, and the console's logo must stay. |
| [xiaozhi-mqtt-gateway](https://github.com/78/xiaozhi-mqtt-gateway) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-mqtt-gateway) | MIT | MQTT + UDP gateway that load-balances devices across WebSocket backends. |
| [py-xiaozhi](https://github.com/huangjunsen0406/py-xiaozhi) | ![GitHub stars](https://badgen.net/github/stars/huangjunsen0406/py-xiaozhi) | MIT | Python client that turns a desktop or Linux board into a XiaoZhi device, with MCP tools and IoT control. |
| [xiaozhi-android-client](https://github.com/TOM88812/xiaozhi-android-client) | ![GitHub stars](https://badgen.net/github/stars/TOM88812/xiaozhi-android-client) | Apache-2.0 | Flutter voice client for Android and iOS that speaks the XiaoZhi protocol. |
| [xiaozhi-ios](https://github.com/goodko/xiaozhi-ios) | ![GitHub stars](https://badgen.net/github/stars/goodko/xiaozhi-ios) | MIT | SwiftUI client with a Live2D avatar, realtime voice and MCP tools. |
| [xiaozhi-linux](https://github.com/100askTeam/xiaozhi-linux) | ![GitHub stars](https://badgen.net/github/stars/100askTeam/xiaozhi-linux) | Not stated | XiaoZhi client for embedded Linux boards. |
| [solution-xiaozhiAI](https://github.com/QuecPython/solution-xiaozhiAI) | ![GitHub stars](https://badgen.net/github/stars/QuecPython/solution-xiaozhiAI) | Apache-2.0 | XiaoZhi on Quectel 4G modules with QuecPython. |
| [mcp-calculator](https://github.com/78/mcp-calculator) | ![GitHub stars](https://badgen.net/github/stars/78/mcp-calculator) | MIT | Sample that connects local MCP tools to a XiaoZhi MCP endpoint over WebSocket. |
| [mcp-endpoint-server](https://github.com/xinnan-tech/mcp-endpoint-server) | ![GitHub stars](https://badgen.net/github/stars/xinnan-tech/mcp-endpoint-server) | MIT | Self-hosted MCP endpoint, so your own tools can register with a self-hosted XiaoZhi server. |
| [xiaozhi-mcphub](https://github.com/huangjunsen0406/xiaozhi-mcphub) | ![GitHub stars](https://badgen.net/github/stars/huangjunsen0406/xiaozhi-mcphub) | Apache-2.0 | MCP bridge that connects many MCP servers to XiaoZhi. |
| [ha-mcp-for-xiaozhi](https://github.com/c1pher-cn/ha-mcp-for-xiaozhi) | ![GitHub stars](https://badgen.net/github/stars/c1pher-cn/ha-mcp-for-xiaozhi) | MIT | Home Assistant integration that exposes your home to XiaoZhi as MCP tools. |
| [xiaozhi-esphome](https://github.com/RealDeco/xiaozhi-esphome) | ![GitHub stars](https://badgen.net/github/stars/RealDeco/xiaozhi-esphome) | MIT | ESPHome configs that turn XiaoZhi hardware into Home Assistant voice satellites. |
| [xiaozhi-hub-server](https://github.com/justhalfbit/xiaozhi-hub-server) | ![GitHub stars](https://badgen.net/github/stars/justhalfbit/xiaozhi-hub-server) | MIT | Voice hub that routes requests by name to Claude Code or different LLMs, with a management console. |
| [xiaozhi-assets-generator](https://github.com/78/xiaozhi-assets-generator) | ![GitHub stars](https://badgen.net/github/stars/78/xiaozhi-assets-generator) | MIT | Web tool for custom wake words, fonts, emoji and backgrounds. |
| [Assistant Core xiaozhi-esp32](https://github.com/assistant-core/xiaozhi-esp32) | ![GitHub stars](https://badgen.net/github/stars/assistant-core/xiaozhi-esp32) | MIT | XiaoZhi fork with Vietnamese defaults and extra boards, configured for the Assistant Core voice service; changes live on the `assistantcore` branch. From the maintainers of this list. |
| [Assistant Core esp-wifi-connect](https://github.com/assistant-core/esp-wifi-connect) | ![GitHub stars](https://badgen.net/github/stars/assistant-core/esp-wifi-connect) | MIT | Fork of the XiaoZhi Wi-Fi setup portal, Vietnamese by default. From the maintainers of this list. |

### ESP32 and microcontroller SDKs

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [LiveKit ESP32 SDK](https://github.com/livekit/client-sdk-esp32) | ![GitHub stars](https://badgen.net/github/stars/livekit/client-sdk-esp32) | Apache-2.0 | Puts an ESP32-S3 or P4 in a LiveKit room to talk to LiveKit Agents. Developer preview. |
| [Pipecat ESP32](https://github.com/pipecat-ai/pipecat-esp32) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/pipecat-esp32) | MIT | Pipecat client SDK for ESP32 over WebRTC. |
| [ESP WebRTC Solution](https://github.com/espressif/esp-webrtc-solution) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-webrtc-solution) | Not stated | Espressif's WebRTC stack for ESP32, with demos for the OpenAI Realtime API and Agora voice agents. |
| [ESP-ADF](https://github.com/espressif/esp-adf) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-adf) | Other | Espressif's audio framework: codecs, pipelines and echo cancellation. Espressif's MIT-style licence covers use on Espressif chips only. |
| [ESP-Skainet](https://github.com/espressif/esp-skainet) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-skainet) | Other | Espressif's offline voice assistant reference. Espressif's MIT-style licence covers use on Espressif chips only. |
| [ESP-BOX](https://github.com/espressif/esp-box) | ![GitHub stars](https://badgen.net/github/stars/espressif/esp-box) | Apache-2.0 | Espressif's ESP32-S3-BOX development kit, with microphones, speaker and screen: a common first target for XiaoZhi and other voice firmware. |
| [EchoKit Box](https://github.com/second-state/echokit_box) | ![GitHub stars](https://badgen.net/github/stars/second-state/echokit_box) | GPL-3.0 | ESP32 firmware for the EchoKit voice device; pairs with EchoKit Server. |
| [StackFlow](https://github.com/m5stack/StackFlow) | ![GitHub stars](https://badgen.net/github/stars/m5stack/StackFlow) | MIT | M5Stack's on-device AI framework (ASR, LLM, TTS) for its LLM modules. |
| [TuyaOpen](https://github.com/tuya/TuyaOpen) | ![GitHub stars](https://badgen.net/github/stars/tuya/TuyaOpen) | Apache-2.0 | Tuya's open AI + IoT SDK for its T-series chips and ESP32: wake word, ASR, TTS and LLM agents, with Tuya Cloud for remote control and OTA. |

### AI toys and companions

Talking plush toys, desk companions and kids' devices. Most stream to a cloud model.

> [!CAUTION]
> Check what audio leaves the device and who stores it before building one for children.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [ElatoAI](https://github.com/akdeb/ElatoAI) | ![GitHub stars](https://badgen.net/github/stars/akdeb/ElatoAI) | MIT | ESP32 firmware and server for AI toys and companions on OpenAI, Gemini, ElevenLabs and other realtime APIs. |
| [OpenToys](https://github.com/akdeb/OpenToys) | ![GitHub stars](https://badgen.net/github/stars/akdeb/OpenToys) | MIT | Local-first AI toys and companions: an ESP32 talks to models running on your own Mac. |
| [FoloToy self-hosting](https://github.com/FoloToy/folotoy-server-self-hosting) | ![GitHub stars](https://badgen.net/github/stars/FoloToy/folotoy-server-self-hosting) | GPL-3.0 | Configs for running the server behind FoloToy's AI toys yourself, with your own STT, LLM and TTS. |

### Robots

Desktop and companion robots, where the agent also moves: the LLM calls tools for motors, expressions and the camera.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Reachy Mini conversation app](https://github.com/pollen-robotics/reachy_mini_conversation_app) | ![GitHub stars](https://badgen.net/github/stars/pollen-robotics/reachy_mini_conversation_app) | Apache-2.0 | Realtime voice and vision for the Reachy Mini desktop robot, with personality-aware tools and choreographed motion. |
| [Reachy Mini SDK](https://github.com/pollen-robotics/reachy_mini) | ![GitHub stars](https://badgen.net/github/stars/pollen-robotics/reachy_mini) | Apache-2.0 | Python SDK for Pollen Robotics and Hugging Face's open-source desktop robot. |
| [Reachy Mini talks with an open realtime voice](https://pollen-robotics.com/reachy-mini/blog/open-realtime-voice/) | – | – | How Pollen moved the conversation app to an open speech-to-speech stack. |
| [StackChan (M5Stack)](https://github.com/m5stack/StackChan) | ![GitHub stars](https://badgen.net/github/stars/m5stack/StackChan) | Not stated | Official firmware, app and server for M5Stack's CoreS3-based desktop robot with an AI agent, expressions and two servos. |
| [Stack-chan](https://github.com/stack-chan/stack-chan) | ![GitHub stars](https://badgen.net/github/stars/stack-chan/stack-chan) | Apache-2.0 | The original community M5Stack robot, programmed in JavaScript. |
| [AI Stack-chan Ex](https://github.com/ronron-gh/AI_StackChan_Ex) | ![GitHub stars](https://badgen.net/github/stars/ronron-gh/AI_StackChan_Ex) | MIT | Stack-chan firmware with many AI and speech services and YAML configuration (docs in Japanese). |
| [stackchan-mcp](https://github.com/kisaragi-mochi/stackchan-mcp) | ![GitHub stars](https://badgen.net/github/stars/kisaragi-mochi/stackchan-mcp) | MIT | MCP gateway that lets any MCP client move, see through and speak with a StackChan running XiaoZhi. An optional servo library in the firmware is GPL-3.0. |
| [Otto + XiaoZhi](https://github.com/txp666/ottodiy-docs) | ![GitHub stars](https://badgen.net/github/stars/txp666/ottodiy-docs) | MIT | Docs for the open Otto walking robot driven by XiaoZhi voice and MCP. |
| [wire-pod](https://github.com/kercre123/wire-pod) | ![GitHub stars](https://badgen.net/github/stars/kercre123/wire-pod) | MIT | Free server that brings voice commands back to Anki Vector robots, with optional LLM answers. |

### Wearables

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Omi](https://github.com/BasedHardware/omi) | ![GitHub stars](https://badgen.net/github/stars/BasedHardware/omi) | MIT | Open-source AI wearable (nRF pendant firmware, ESP32-S3 glasses) and apps that transcribe conversations into searchable memory, with an API and MCP server. |
| [Assistant Core watch](https://github.com/assistant-core/watch) | ![GitHub stars](https://badgen.net/github/stars/assistant-core/watch) | MIT | Voice assistant apps for HarmonyOS and Wear OS smartwatches; talk to a hosted assistant over its Voice API (needs an Assistant Core account). From the maintainers of this list. |

### Smart home

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Home Assistant Assist](https://www.home-assistant.io/voice_control/) | – | – | Local voice control with pluggable STT, TTS and LLM conversation agents. |
| [Home Assistant Voice PE](https://github.com/esphome/home-assistant-voice-pe) | ![GitHub stars](https://badgen.net/github/stars/esphome/home-assistant-voice-pe) | GPL-3.0, MIT | ESPHome firmware for the open Home Assistant Voice Preview Edition speaker. C++ code is GPL-3.0, the rest MIT. |
| [Wyoming protocol](https://github.com/OHF-Voice/wyoming) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/wyoming) | MIT | Simple peer-to-peer protocol that connects wake word, STT and TTS services to Home Assistant. |
| [Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant) | ![GitHub stars](https://badgen.net/github/stars/OHF-Voice/linux-voice-assistant) | Apache-2.0 | Voice satellite for Home Assistant on Linux using the ESPHome protocol. |
| [OpenVoiceOS](https://github.com/OpenVoiceOS/ovos-core) | ![GitHub stars](https://badgen.net/github/stars/OpenVoiceOS/ovos-core) | Apache-2.0 | Open voice assistant platform, successor to Mycroft. |

### Desktops, phones and local servers

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [RunAnywhere](https://github.com/RunanywhereAI/runanywhere-sdks) | ![GitHub stars](https://badgen.net/github/stars/RunanywhereAI/runanywhere-sdks) | Other | SDKs for running STT, LLM and TTS locally on iOS, Android and desktop. Free for companies only while both total funding and annual revenue are below USD 1 million. |
| [Izwi](https://github.com/izwi-ai/izwi) | ![GitHub stars](https://badgen.net/github/stars/izwi-ai/izwi) | Apache-2.0 | Local STT, TTS, voice cloning and voice chat behind an OpenAI-compatible API. |
| [Parlor](https://github.com/fikrikarim/parlor) | ![GitHub stars](https://badgen.net/github/stars/fikrikarim/parlor) | Apache-2.0 | On-device realtime multimodal voice assistant. |
| [AIRI](https://github.com/moeru-ai/airi) | ![GitHub stars](https://badgen.net/github/stars/moeru-ai/airi) | MIT | Self-hosted AI companion with realtime voice chat and Live2D/VRM avatars. |
| [Mochi (web)](https://github.com/assistant-core/character-web) | ![GitHub stars](https://badgen.net/github/stars/assistant-core/character-web) | MIT | Voice-first 3D character for the browser, with a small broker that gives the page a one-time session so the API key stays on the server (needs an Assistant Core account). From the maintainers of this list. |
| [Mochi (iOS)](https://github.com/assistant-core/character-ios) | ![GitHub stars](https://badgen.net/github/stars/assistant-core/character-ios) | MIT | Native SwiftUI and Metal port of the same character. From the maintainers of this list. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Vietnamese voice

Models, data and services for Vietnamese agents.

> [!IMPORTANT]
> Check each model card before commercial use: several of the best Vietnamese models are non-commercial.

This section is also in the [Vietnamese guide](README.vi.md#giọng-nói-tiếng-việt).

**Hosted models with Vietnamese support:** [Soniox](https://soniox.com/platform/vietnamese) for streaming STT and TTS, [ElevenLabs](https://elevenlabs.io/) for STT (Scribe) and low-latency TTS (Flash), and the speech-to-speech APIs [Gemini Live](https://aistudio.google.com/docs/live-api), [OpenAI Realtime](https://developers.openai.com/api/docs/guides/realtime) and [Soniox Omnio](https://soniox.com/omnio) (full duplex). Try them on your own recordings: accuracy varies with accent, background noise and vocabulary.

**Multilingual open models whose cards list Vietnamese.** Listing a language is not the same as handling it well, so test before you choose. Sizes, streaming and licences are compared in the tables for [STT](#choosing-an-open-stt-model), [TTS](#choosing-an-open-tts-model) and [speech-to-speech](#choosing-an-open-model).

- **Speech-to-text, streaming:** [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b), [Moonshine](https://github.com/moonshine-ai/moonshine) (Tiny Streaming), [Vosk](https://alphacephei.com/vosk/models) and [tinyasr](https://github.com/dkaraush/tinyasr) (GPL-3.0).
- **Speech-to-text, offline or chunked:** [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B), [VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR), [Cohere Transcribe 2](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), [Whisper](https://github.com/openai/whisper) and a [Zipformer for sherpa-onnx](https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-vi-2025-04-20).
- **Turn detection:** [Smart Turn](https://github.com/pipecat-ai/smart-turn). The detectors from LiveKit and Fish Audio do not list Vietnamese.
- **Text-to-speech with voice cloning:** [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2), [MOSS-TTS v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5), [ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini), [Fish Audio Drama 3](https://huggingface.co/fishaudio/drama-3) (free below a revenue cap) and [OmniVoice](https://github.com/k2-fsa/OmniVoice) (non-commercial).
- **Text-to-speech with preset voices:** [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), [Piper](https://huggingface.co/rhasspy/piper-voices/tree/main/vi/vi_VN) (vi_VN voices) and [Magpie TTS Multilingual](https://huggingface.co/nvidia/magpie_tts_multilingual_357m) (five English speakers' voices; can be fine-tuned with NeMo).
- **Speech into an LLM, text out:** [Ultravox](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b).
- **Speech-to-speech:** [Sophon-Realtime](https://github.com/adventists-ai/sophon-realtime) (full duplex). [Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) understands Vietnamese but answers aloud only in 10 other languages.

### Vietnamese speech-to-text

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) | Hugging Face | BSD-3-Clause | Whisper fine-tuned by VinAI on 844 hours of Vietnamese across accents. Sizes from tiny to large. |
| [VietASR](https://github.com/dangvansam/viet-asr) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-asr) | Apache-2.0 | Zipformer transducer (86M) that outputs casing, punctuation and numbers in one pass. |
| [Gipformer](https://github.com/ggroup-ai-lab/gipformer) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gipformer) | CC-BY-NC-4.0 | 68M Zipformer transducer tuned for noisy call-center audio across regional accents; version 1.5 adds a streaming model with 640 ms chunks, shipped as ONNX for sherpa-onnx. All checkpoints moved from MIT to non-commercial CC BY-NC 4.0 on 2026-12-17. |
| [Zipformer 30M RNNT (6000h)](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h) | Hugging Face | CC-BY-NC-ND-4.0 | Small 30M transducer trained on 6,000 hours of Vietnamese, fast on CPU. A [streaming checkpoint](https://huggingface.co/hynt/Zipformer-30M-RNNT-Streaming-6000h) decodes in chunks of 16, 32 or 64 frames. |
| [ViStreamASR](https://github.com/nguyenvulebinh/ViStreamASR) | ![GitHub stars](https://badgen.net/github/stars/nguyenvulebinh/ViStreamASR) | MIT | Realtime streaming Vietnamese ASR. No commits since July 2025. The code is MIT; no licence is stated for the weights. |
| [wav2vec2 Vietnamese 250h](https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h) | Hugging Face | CC-BY-NC-4.0 | wav2vec 2.0 fine-tuned on 250 hours of Vietnamese. |
| [QUAN-Transcribe](https://github.com/qnguyen3/QUAN-Transcribe) | ![GitHub stars](https://badgen.net/github/stars/qnguyen3/QUAN-Transcribe) | Gemma (weights) | Fast Vietnamese ASR on an EmbeddingGemma backbone. Gated weights under the Gemma Terms of Use. |
| [Parakeet CTC 0.6B Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese) | Hugging Face | NVIDIA Open Model License | NVIDIA's Vietnamese–English code-switching ASR, trained on more than 2,000 hours, with punctuation and capitalisation; cleared for commercial use. |
| [VietNote ASR](https://github.com/kaisye/vietnote-asr) | ![GitHub stars](https://badgen.net/github/stars/kaisye/vietnote-asr) | CC-BY-NC-SA-4.0 (weights) | Streaming Zipformer (78M) that runs on a single CPU core and catches English words mixed into Vietnamese; its companion models add digits, punctuation and capitals. Runs on sherpa-onnx. The code is Apache-2.0, but the weights are non-commercial since 25 November 2026 (copies downloaded earlier stay Apache-2.0). |
| [ChunkFormer](https://github.com/khanld/chunkformer) | ![GitHub stars](https://badgen.net/github/stars/khanld/chunkformer) | CC-BY-4.0 (RNN-T weights) | Chunked Conformer for long recordings (ICASSP 2025), with Vietnamese CTC and RNN-T models, streaming and ONNX export. The CTC weights are non-commercial. |
| [MOSS-Transcribe-Diarize Vietnamese](https://huggingface.co/hynt/MOSS-Transcribe-Diarize-Vietnamese-6000h) | Hugging Face | CC-BY-NC-SA-4.0 | MOSS-Transcribe-Diarize fine-tuned on about 6,000 hours of Vietnamese: transcripts with speaker labels for multi-speaker conversations. |
| [Sherpa Vietnamese ASR](https://github.com/welcomyou/sherpa-vietnamese-asr) | ![GitHub stars](https://badgen.net/github/stars/welcomyou/sherpa-vietnamese-asr) | MIT | Offline Vietnamese transcription and speaker diarization for Windows on CPU, as a desktop app or a local web service. The desktop app uses PyQt6, which is GPL-3.0 unless you buy a Qt licence. |
| [Eliana-ASR 2.0 (vi)](https://huggingface.co/nhathoangdev/Eliana-ASR-2.0-vi) | Hugging Face | CC-BY-NC-SA-4.0 | 363M CTC model on the EmbeddingGemma 2 audio encoder, trained on about 11,400 hours; one set of weights transcribes whole files or streams in 0.48-second chunks, about 3× real time on a laptop CPU, through the `eliana-asr` Python package. Output is lower case without punctuation. From the author of vi-asr-bench. |
| [VieGem-ASR](https://huggingface.co/5CD-AI/VieGem-ASR) | Hugging Face | CC-BY-NC-SA-4.0 | 359M streaming CTC model on the EmbeddingGemma 2 audio encoder, tuned for English terms mixed into Vietnamese, with an optional KenLM language model. Output is lower case without punctuation; use must also follow the Gemma terms. |

### Vietnamese text-to-speech

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | ![GitHub stars](https://badgen.net/github/stars/pnnbao97/VieNeu-TTS) | Apache-2.0 | Vietnamese and English TTS. The open v3 Turbo model (about 130M parameters, Apache-2.0) speaks at 48 kHz, clones a voice from a 3–8 second clip, streams frame by frame through an OpenAI-compatible API, and runs on CPU through ONNX Runtime. v4 is proprietary and only available through the VieNeu API; the older 0.3B GGUF builds are non-commercial (CC-BY-NC-4.0). |
| [F5-TTS Vietnamese](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice) | Hugging Face | CC-BY-NC-SA-4.0 | F5-TTS fine-tuned on the viVoice dataset; natural zero-shot cloning. |
| [VietTTS](https://github.com/dangvansam/viet-tts) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-tts) | Apache-2.0 | Vietnamese TTS with voice cloning and an OpenAI-compatible API. |
| [viXTTS](https://huggingface.co/capleaf/viXTTS) | Hugging Face | CPML | XTTS-v2 fine-tuned for Vietnamese. Inherits the non-commercial CPML licence. |
| [IndexTTS-2 Vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese) | Hugging Face | Apache-2.0 | IndexTTS-2 fine-tuned for Vietnamese. The card says Apache-2.0 but also that commercial use needs permission from the IndexTTS authors, whose base weights are under bilibili's own licence. |
| [vietTTS](https://github.com/NTT123/vietTTS) | ![GitHub stars](https://badgen.net/github/stars/NTT123/vietTTS) | MIT | Early Vietnamese TTS (duration model + HiFi-GAN); useful as a reference. |
| [ZeroTTS](https://github.com/zeroweight-ai/ZeroTTS) | ![GitHub stars](https://badgen.net/github/stars/zeroweight-ai/ZeroTTS) | MIT | Vietnamese TTS (202M parameters) with eight preset voices at 48 kHz; streams faster than real time on CPU through ONNX Runtime. The open release cannot clone a voice: the encoder is unpublished, so new voices are made on the maker's platform and imported. |
| [OmniVoice Vietnamese](https://huggingface.co/splendor1811/omnivoice-vietnamese) | Hugging Face | Apache-2.0 | OmniVoice fine-tuned on 1,000 hours of Vietnamese for voice cloning. It was trained on Dolly-Audio, whose licence is non-commercial, and the OmniVoice base weights are CC-BY-NC, so the card's Apache-2.0 does not clear commercial use. |
| [Kokoro Vietnamese](https://github.com/iamdinhthuan/Kokoro-Vietnamese) | ![GitHub stars](https://badgen.net/github/stars/iamdinhthuan/Kokoro-Vietnamese) | Apache-2.0 | Kokoro fine-tuned for Vietnamese, with PyTorch and ONNX checkpoints and several voice packs. |
| [ZipVoice Vietnamese](https://huggingface.co/hynt/ZipVoice-Vietnamese-2500h) | Hugging Face | CC-BY-NC-SA-4.0 | ZipVoice (123M, flow matching) fine-tuned on 2,500 hours of Vietnamese for zero-shot voice cloning. |
| [V-TTS](https://github.com/tronghieuit/v-tts) | ![GitHub stars](https://badgen.net/github/stars/tronghieuit/v-tts) | CC-BY-NC-4.0 | Small Vietnamese TTS (74.8M parameters) that runs on CPU, with five built-in Northern and Southern voices and zero-shot cloning from a few seconds of audio. |
| [Gwen-TTS](https://github.com/ggroup-ai-lab/gwen-tts) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gwen-tts) | MIT | Qwen3-TTS 0.6B fine-tuned for Vietnamese voice cloning, from the team behind Gipformer. Trained on about 1,000 hours of audio collected from TikTok. |
| [ViZipVoice](https://github.com/iamdinhthuan/ViZipvoice) | ![GitHub stars](https://badgen.net/github/stars/iamdinhthuan/ViZipvoice) | Apache-2.0 | ZipVoice fine-tuned on about 6,500 hours of Vietnamese and 500 of English for zero-shot voice cloning, with Vietnamese text normalisation built in. The card does not say where the training data came from. |

### Vietnamese datasets and benchmarks

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [viVoice](https://huggingface.co/datasets/capleaf/viVoice) | Hugging Face | CC-BY-NC-SA-4.0 | About 1,000 hours of cleaned Vietnamese speech from YouTube for TTS. |
| [PhoAudiobook](https://huggingface.co/datasets/thivux/phoaudiobook) | Hugging Face | Other | Large Vietnamese audiobook corpus for long-form TTS. Gated: research or educational use only, no redistribution. |
| [Dolly-Audio](https://huggingface.co/datasets/dolly-vn/dolly-audio-1000h-vietnamese) | Hugging Face | CC-BY-NC-SA-4.0 | About 1,000 hours of multi-speaker Vietnamese speech for TTS. Research use only. |
| [DongLaoAudio](https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h) | Hugging Face | Apache-2.0, CC-BY-4.0 (Vi-En) | Synthetic speech with transcripts for TTS and voice cloning: about 5,000 hours of Vietnamese at 48 kHz, plus a separate [Vi-En set](https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h) with 2,000 hours of mixed Vietnamese and English sentences at 24 kHz. No real person's voice, according to the cards, which do not name the TTS model that generated it. |
| [Bud500](https://huggingface.co/datasets/linhtran92/viet_bud500) | Hugging Face | CC-BY-NC-SA-4.0 | About 500 hours of diverse Vietnamese ASR data. |
| [VLSP 2020 (100h)](https://huggingface.co/datasets/doof-ferb/vlsp2020_vinai_100h) | Hugging Face | CC-BY-4.0 | 100 hours of Vietnamese ASR data released for VLSP 2020. |
| [VIVOS](https://huggingface.co/datasets/AILAB-VNUHCM/vivos) | Hugging Face | CC-BY-NC-SA-4.0 | Classic 15-hour read-speech corpus from VNU-HCM. |
| [VietMed](https://huggingface.co/datasets/leduckhai/VietMed) | Hugging Face | MIT | Vietnamese medical speech recognition dataset. |
| [ViMD](https://huggingface.co/datasets/nguyendv02/ViMD_Dataset) | Hugging Face | CC-BY-NC-ND-4.0 | Multi-dialect Vietnamese speech covering all 63 provinces. |
| [Common Voice (Vietnamese)](https://commonvoice.mozilla.org/vi) | – | CC0-1.0 | Crowd-sourced Vietnamese recordings from Mozilla. |
| [VietSpeech](https://huggingface.co/datasets/NhutP/VietSpeech) | Hugging Face | Apache-2.0 | About 1,100 hours of Vietnamese ASR data from social media, covering Northern, Central and Southern accents. Access needs a sign-in on Hugging Face. |
| [Vietnam-Celeb](https://github.com/thanhpv2102/Vietnam-Celeb.Interspeech) | ![GitHub stars](https://badgen.net/github/stars/thanhpv2102/Vietnam-Celeb.Interspeech) | Not stated | Speaker recognition dataset: about 87,000 noisy, spontaneous utterances from 1,000 speakers across the three main dialects (Interspeech 2023). |
| [VoxVietnam](https://huggingface.co/datasets/hustep-lab/VoxVietnam-Dataset) | Hugging Face | CC-BY-NC-4.0 | Multi-genre speaker recognition dataset: about 187,000 utterances from 1,406 speakers. |
| [FLEURS](https://huggingface.co/datasets/google/fleurs) | Hugging Face | CC-BY-4.0 | Multilingual benchmark with a Vietnamese (vi_vn) split. |
| [Vietnamese ASR leaderboard](https://huggingface.co/datasets/VietAudio-team/Vietnamese-asr-leaderboard) | Hugging Face | Apache-2.0 | Results of open and commercial ASR systems on Vietnamese test sets. |
| [vi-asr-bench](https://github.com/nhathoang0110/vi-asr-bench) | ![GitHub stars](https://badgen.net/github/stars/nhathoang0110/vi-asr-bench) | Apache-2.0 | Reproducible Vietnamese ASR evaluation: 14 public test sets, one text normaliser, and the published transcripts of every open model and API it scores (31 so far). It checks that streaming models really stream and marks test sets a model was trained on. |

### Vietnamese tools

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [wyoming-vietnamese](https://github.com/luuquangvu/wyoming-vietnamese) | ![GitHub stars](https://badgen.net/github/stars/luuquangvu/wyoming-vietnamese) | MIT | Vietnamese STT and TTS for Home Assistant over the Wyoming protocol. |
| [Bắp](https://github.com/vietanhdev/bap) | ![GitHub stars](https://badgen.net/github/stars/vietanhdev/bap) | MIT | Vietnamese voice assistant firmware for the SenseCAP Watcher (ESP32-S3) that talks straight to Gemini Live, with on-device tools and OTA updates. |

### Vietnamese commercial APIs

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [FPT.AI](https://fpt.ai/) | – | Commercial | STT and TTS with regional accents, plus a voice bot platform. |
| [Viettel AI](https://viettelai.vn/) | – | Commercial | STT, TTS and call-center voice bots. |
| [VNPT SmartVoice](https://smartvoice.vnpt.vn/en) | – | Commercial | STT, TTS and voice biometrics via API and SDK. |
| [Vbee](https://vbee.vn/en) | – | Commercial | TTS with many Vietnamese voices and an API. |
| [Zalo AI](https://ai.zalo.solutions/) | – | Commercial | Vietnamese TTS and ASR from VNG. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Voice for coding agents

Talk to Claude Code, Codex and other coding agents, and hear them answer.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [VoiceMode](https://github.com/mbailey/voicemode) | ![GitHub stars](https://badgen.net/github/stars/mbailey/voicemode) | MIT | MCP server for two-way voice conversations with Claude Code, using local or cloud STT and TTS. |
| [Heard](https://github.com/heardlabs/heard) | ![GitHub stars](https://badgen.net/github/stars/heardlabs/heard) | Apache-2.0 | Reads a coding agent's progress aloud as short spoken notifications on macOS, with local Kokoro voices. |
| [mcp-tts](https://github.com/blacktop/mcp-tts) | ![GitHub stars](https://badgen.net/github/stars/blacktop/mcp-tts) | MIT | MCP server that speaks text through system, OpenAI, ElevenLabs or Google voices. |
| [Handy](https://github.com/cjpais/Handy) | ![GitHub stars](https://badgen.net/github/stars/cjpais/Handy) | MIT | Offline push-to-talk dictation for the desktop that types into any text field, built on Whisper and Parakeet. |
| [Voicebox](https://github.com/jamiepine/voicebox) | ![GitHub stars](https://badgen.net/github/stars/jamiepine/voicebox) | MIT | Open-source voice studio for cloning voices, dictation and speech generation. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Commercial speech APIs

Hosted STT and TTS commonly plugged into the frameworks above. The list is not exhaustive and not an endorsement.

### Hosted speech-to-text

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Deepgram](https://deepgram.com/) | – | Commercial | Streaming STT (Nova, Flux with built-in end-of-turn detection) and TTS. |
| [AssemblyAI](https://www.assemblyai.com/) | – | Commercial | Streaming STT with turn detection, plus a voice agent API. |
| [Speechmatics](https://www.speechmatics.com/) | – | Commercial | Multilingual realtime STT with a mode for voice agents that detects the end of a turn, plus TTS. |
| [Soniox](https://soniox.com/) | – | Commercial | Realtime multilingual STT, TTS and translation in one API, including Vietnamese. STT v6 can take your agent's replies as context and removes the agent's own voice from the transcript. |
| [Gladia](https://www.gladia.io/) | – | Commercial | Realtime multilingual STT with code-switching. |
| [Azure Speech](https://azure.microsoft.com/en-us/products/ai-foundry/tools/speech) | – | Commercial | STT, TTS and custom neural voices from Microsoft, now part of Foundry Tools. |
| [Google Cloud Speech-to-Text](https://cloud.google.com/speech-to-text) | – | Commercial | Chirp models for streaming and batch STT. |

### Hosted text-to-speech

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [ElevenLabs](https://elevenlabs.io/) | – | Commercial | Expressive TTS and voice cloning, plus a conversational agents platform. |
| [Gradium](https://gradium.ai/) | – | Commercial | Streaming TTS and STT over WebSocket, with voice cloning and voice design. |
| [Inworld](https://docs.inworld.ai/introduction) | – | Commercial | Realtime TTS with voice cloning, plus STT and a realtime speech-to-speech API. |
| [Rime](https://docs.rime.ai/) | – | Commercial | TTS built for voice agents, plus STT. |
| [Cartesia](https://www.cartesia.ai/) | – | Commercial | Low-latency streaming TTS (Sonic) and STT, built for agents. |
| [60db](https://60db.ai/) | – | Commercial | Streaming TTS and realtime STT on one API, with phone numbers for phone agents. |
| [Magic Hour](https://magichour.ai/products/ai-voice-generator) | – | Commercial | Hosted text-to-speech platform with a REST [API](https://docs.magichour.ai/api-reference/audio-projects/ai-voice-generator) and official SDKs for integrating generated voice audio into applications and agents. |

### Voice agent platforms

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Vapi](https://vapi.ai/) | – | Commercial | Developer platform for phone and web voice agents. |
| [Retell AI](https://www.retellai.com/) | – | Commercial | Platform for building, testing and running phone agents. |
| [Bland](https://www.bland.ai/) | – | Commercial | Enterprise phone agents. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Evaluation and benchmarks

Measure what users feel: time to first audio, interruptions handled, tasks completed. Tool-call accuracy alone does not tell you that.

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [τ²-bench](https://github.com/sierra-research/tau2-bench) | ![GitHub stars](https://badgen.net/github/stars/sierra-research/tau2-bench) | MIT | Tool-use tasks with simulated users and verifiable outcomes, including a full-duplex voice mode. |
| [EVA](https://github.com/ServiceNow/eva) | ![GitHub stars](https://badgen.net/github/stars/ServiceNow/eva) | MIT | Scores task accuracy and spoken-conversation quality over complete voice-agent interactions. |
| [voicetest](https://github.com/voicetestdev/voicetest) | ![GitHub stars](https://badgen.net/github/stars/voicetestdev/voicetest) | Apache-2.0 | Test harness that imports agents from Retell, Vapi, Bland and LiveKit and runs simulated calls judged by LLMs. |
| [Full-Duplex-Bench](https://github.com/DanielLin94144/Full-Duplex-Bench) | ![GitHub stars](https://badgen.net/github/stars/DanielLin94144/Full-Duplex-Bench) | CC-BY-NC-4.0 | Benchmark suite for full-duplex models: pauses, backchannels, interruptions and overlapping speech, then live conversations with an automated examiner and tool use. Code and data are for non-commercial use, and some clips are gated separately. |
| [eot-bench](https://github.com/livekit/eot-bench) | ![GitHub stars](https://badgen.net/github/stars/livekit/eot-bench) | Apache-2.0 | End-of-turn detection benchmark with a dataset of real conversations between people and agents in 14 languages (not Vietnamese). Made by LiveKit to evaluate its own turn detector. |
| [STT benchmark](https://github.com/pipecat-ai/stt-benchmark) | ![GitHub stars](https://badgen.net/github/stars/pipecat-ai/stt-benchmark) | BSD-2-Clause | Compares streaming STT services on English speech by time to the final transcript and by errors that change the meaning. |
| [Multi-Turn Eval](https://github.com/kwindla/aiewf-eval) | ![GitHub stars](https://badgen.net/github/stars/kwindla/aiewf-eval) | Not stated | Runs LLMs and speech-to-speech models through scripted 30-turn conversations and scores tool calls, instruction following, grounding and time to the first answer. Behind Pipecat's voice readiness results. |
| [Coval benchmarks](https://github.com/coval-ai/benchmarks) | ![GitHub stars](https://badgen.net/github/stars/coval-ai/benchmarks) | Apache-2.0 | Reproducible latency and accuracy benchmarks for TTS, STT and speech-to-speech providers. |
| [Open ASR Leaderboard](https://github.com/huggingface/open_asr_leaderboard) | ![GitHub stars](https://badgen.net/github/stars/huggingface/open_asr_leaderboard) | Apache-2.0 | Code behind the Hugging Face Open ASR Leaderboard ([live board](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard)). |
| [TTS Arena](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2) | – | – | Blind pairwise voting on TTS models and services. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Learning resources

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [Voice AI & Voice Agents: an illustrated primer](https://voiceaiandvoiceagents.com/) | – | – | Long, practical guide to the whole stack: latency, turn detection, telephony, evaluation. |
| [Pipecat docs](https://docs.pipecat.ai/) | – | – | Guides on pipelines, interruptions, function calling and deployment. |
| [LiveKit Agents docs](https://docs.livekit.io/agents/) | – | – | Guides on turn detection, telephony and deploying agents. |
| [Hugging Face Audio Course](https://huggingface.co/learn/audio-course) | – | – | Free course on audio ML: ASR, TTS, audio classification. |
| [Turn detection and endpointing (AssemblyAI)](https://www.assemblyai.com/blog/turn-detection-endpointing-voice-agent) | – | – | How endpointing methods compare and where each fails. |
| [Using a transformer for end-of-turn detection (LiveKit)](https://blog.livekit.io/using-a-transformer-to-improve-end-of-turn-detection/) | – | – | The design behind LiveKit's first, text-based turn detector. |
| [Realtime API on ESP32 (OpenAI Cookbook)](https://developers.openai.com/cookbook/examples/voice_solutions/running_realtime_api_speech_on_esp32_arduino_edge_runtime_elatoai) | – | – | Walkthrough of a speech-to-speech agent on an ESP32. |
| [voiceai notes](https://github.com/mahimairaja/voiceai) | ![GitHub stars](https://badgen.net/github/stars/mahimairaja/voiceai) | MIT | Notes and links for people building voice agents. |
| [Voice agent architectures (OpenAI)](https://developers.openai.com/api/docs/guides/voice-agents) | – | – | When to use GPT-Live, the Realtime API or a chained STT → LLM → TTS pipeline. |
| [The voice agent latency playbook](https://huggingface.co/blog/dvalle08/voice-agent-latency-playbook) | – | – | Traces one open cascade stage by stage to show where the time goes and which settings are worth changing. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Related lists

| Name | Stars | License | Description |
| :--- | :--- | :--- | :--- |
| [speech-trident](https://github.com/ga642381/speech-trident) | ![GitHub stars](https://badgen.net/github/stars/ga642381/speech-trident) | Not stated | Speech and audio LLMs, representation learning and codec models. |
| [awesome-voice-conversion](https://github.com/JeffC0628/awesome-voice-conversion) | ![GitHub stars](https://badgen.net/github/stars/JeffC0628/awesome-voice-conversion) | Apache-2.0 | Voice conversion projects and communities. |
| [awesome-diarization](https://github.com/wq2012/awesome-diarization) | ![GitHub stars](https://badgen.net/github/stars/wq2012/awesome-diarization) | Apache-2.0 | Speaker diarization papers, libraries and datasets. |
| [awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | ![GitHub stars](https://badgen.net/github/stars/e2b-dev/awesome-ai-agents) | CC-BY-NC-SA-4.0 | AI agents in general. |
| [whobot-ai/awesome-voice-agents](https://github.com/whobot-ai/awesome-voice-agents) | ![GitHub stars](https://badgen.net/github/stars/whobot-ai/awesome-voice-agents) | CC0-1.0 | A broader voice agent list in English and Chinese, and the inspiration for this one. |
| [Awesome-Full-Duplex-SDM](https://github.com/Ruiqi-Yan/Awesome-Full-Duplex-SDM) | ![GitHub stars](https://badgen.net/github/stars/Ruiqi-Yan/Awesome-Full-Duplex-SDM) | Not stated | Papers, models, datasets and benchmarks for full-duplex spoken dialogue, updated as new models appear. |

<div align="right"><a href="#contents">↑ Back to contents</a></div>

## Contributing

Suggestions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request or an issue. Each entry needs a working link, a one-line description in your own words, and a clear connection to building voice agents.

<div align="center">

---

**If this list saved you time, a ⭐ helps others find it.**

<sub>Curated by <a href="https://github.com/vectornguyen76">Vector Nguyen</a> and contributors · <a href="#contents">↑ Back to top</a></sub>

</div>
