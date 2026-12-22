<div align="center">

<a href="#mục-lục">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="Hai sóng âm quanh một quả cầu sáng: người dùng nói, agent suy nghĩ, agent trả lời" src="assets/banner-light.svg" width="100%">
  </picture>
</a>

# Awesome Voice Agents [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

**Framework, model, công cụ và tài liệu mã nguồn mở để xây AI agent nói chuyện được bằng giọng nói,**<br>
**từ bot gọi điện thoại đến đồ chơi AI, robot và thiết bị nhà thông minh.**

[![Last commit](https://img.shields.io/github/last-commit/vectornguyen76/awesome-voice-agents?style=flat&label=updated&color=0891b2)](https://github.com/vectornguyen76/awesome-voice-agents/commits/main)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-e11d48?style=flat)](CONTRIBUTING.md)

**[Bắt đầu từ đâu](#bắt-đầu-từ-đâu)** · **[Cách hoạt động](#voice-agent-hoạt-động-thế-nào)** · **[Tiếng Việt](#giọng-nói-tiếng-việt)** · **[Danh sách đầy đủ](README.md#contents)** · **[Đóng góp](CONTRIBUTING.md)**

🇬🇧 [English](README.md) · 🇻🇳 **Tiếng Việt**

</div>

Bản tiếng Việt này là **phần hướng dẫn**: giải thích cách một voice agent hoạt động, gợi ý nên bắt đầu từ đâu, và liệt kê đầy đủ tài nguyên cho tiếng Việt. Danh sách đầy đủ hơn 300 project nằm ở [bản tiếng Anh](README.md); mỗi nhóm bên dưới có link thẳng tới bảng tương ứng.

> [!NOTE]
> **Mọi mục đều được kiểm tra trước khi đưa vào:** repo GitHub còn tồn tại đúng tên và không bị archive, model và dataset trên Hugging Face còn truy cập được. CI kiểm tra lại hằng tuần. Một vài project lâu không cập nhật vẫn được giữ vì còn được tham khảo nhiều. Danh sách do [Vector Nguyen](https://github.com/vectornguyen76) duy trì.

## Mục lục

- [Voice agent hoạt động thế nào](#voice-agent-hoạt-động-thế-nào)
- [Bắt đầu từ đâu](#bắt-đầu-từ-đâu)
- [So sánh nhà cung cấp](#so-sánh-nhà-cung-cấp)
- [Các nhóm trong danh sách](#các-nhóm-trong-danh-sách)
- [Giọng nói tiếng Việt](#giọng-nói-tiếng-việt)
  - [Nhận dạng giọng nói tiếng Việt](#nhận-dạng-giọng-nói-tiếng-việt)
  - [Tổng hợp giọng nói tiếng Việt](#tổng-hợp-giọng-nói-tiếng-việt)
  - [Dữ liệu và benchmark tiếng Việt](#dữ-liệu-và-benchmark-tiếng-việt)
  - [Công cụ tiếng Việt](#công-cụ-tiếng-việt)
  - [Dịch vụ thương mại trong nước](#dịch-vụ-thương-mại-trong-nước)
- [Đóng góp](#đóng-góp)

## Voice agent hoạt động thế nào

Phần lớn voice agent chạy thực tế là một **chuỗi nối tiếp (cascade)**: mỗi khâu nghe, nghĩ, nói dùng một model riêng, nối với nhau bằng luồng dữ liệu (stream) để khâu sau bắt đầu ngay khi khâu trước còn đang chạy.

```mermaid
flowchart LR
    U(["Người dùng: trình duyệt, app, điện thoại, thiết bị"]) <-- âm thanh --> T["Truyền tải<br/>WebRTC, WebSocket, SIP"]
    T --> V[VAD và lọc nhiễu]
    V --> S[STT streaming]
    S --> D{Nhận biết lượt nói}
    D -- người dùng nói xong --> L[LLM và tool]
    L -- luồng chữ --> X[TTS streaming]
    X -- âm thanh --> T
    V -.->|"barge-in: người dùng nói chen ngang"| X

    classDef edge fill:#334155,stroke:#94a3b8,color:#ffffff
    classDef listen fill:#0e7490,stroke:#22d3ee,color:#ffffff
    classDef think fill:#6d28d9,stroke:#a78bfa,color:#ffffff
    classDef speak fill:#be123c,stroke:#fb7185,color:#ffffff
    class U,T edge
    class V,S listen
    class D,L think
    class X speak
```

- **Truyền tải (transport)** đưa âm thanh đi và về. WebRTC lo phần mạng chập chờn và khử tiếng vọng cho trình duyệt và app; với phần cứng của riêng bạn thì phải tự thêm bước [khử tiếng vọng](README.md#echo-cancellation). Cuộc gọi điện thoại đi qua SIP hoặc một WebSocket truyền luồng âm thanh cuộc gọi. Xem [Telephony and transport](README.md#telephony-and-transport).
- **VAD (phát hiện giọng nói)** phân biệt tiếng người với khoảng lặng và tiếng ồn. Nó quyết định đoạn nào gửi sang STT, và nhận ra khi người dùng nói chen để agent dừng nói (barge-in).
- **STT (nhận dạng giọng nói)** chuyển lời nói thành chữ, tốt nhất là trả kết quả từng phần ngay khi người dùng còn đang nói.
- **Nhận biết lượt nói (turn detection)** quyết định người dùng đã nói xong chưa. Chờ một khoảng im lặng cố định thì hoặc chậm, hoặc cắt lời người dùng; các model hiểu ngữ nghĩa và ngữ điệu làm tốt hơn.
- **LLM** soạn câu trả lời và gọi tool. Đẩy chữ sang TTS theo từng câu ngay khi LLM sinh ra sẽ che được phần lớn độ trễ của nó. Xem [cách chọn LLM](#so-sánh-nhà-cung-cấp).
- **TTS (tổng hợp giọng nói)** đọc câu trả lời. Thời gian đến âm thanh đầu tiên quan trọng hơn tổng thời gian tổng hợp.
- **Nhận dạng người nói (voiceprint)**, nếu cần, cho biết ai đang nói: để cá nhân hoá câu trả lời, bỏ qua giọng khác trong phòng, hoặc tách người nói trong cuộc họp.

Cách còn lại là **model speech-to-speech**: một model vừa nghe vừa nói trực tiếp. Nhanh hơn và giữ được sắc thái giọng, nhưng khó kiểm soát chính xác agent sẽ nói gì, và ít lựa chọn model và giọng hơn. Một biến thể mới hơn chia đôi công việc: model giọng nói full-duplex tiếp tục trò chuyện với người dùng, còn phần suy luận và gọi tool được giao cho một model khác ở backend hoặc cho chính agent của bạn (xem "Live or realtime?" trong [Speech-to-speech models](README.md#speech-to-speech-models)).

Độ trễ cộng dồn qua từng khâu, cộng thêm mạng. Hãy đo từ đầu đến cuối: từ lúc người dùng ngừng nói đến khi họ nghe thấy âm thanh đầu tiên. Công cụ đo nằm ở [Evaluation and benchmarks](README.md#evaluation-and-benchmarks).

<div align="right"><a href="#mục-lục">↑ Về mục lục</a></div>

## Bắt đầu từ đâu

Đây là những lựa chọn phổ biến để bắt đầu cho từng nhu cầu, không phải bảng xếp hạng. Mỗi tên dẫn tới project; cột cuối dẫn tới bảng có thêm lựa chọn khác. Bảng này chọn chung cho mọi ngôn ngữ, và một số lựa chọn, nhất là TTS, không có tiếng Việt: nếu làm agent tiếng Việt, hãy bắt đầu từ dòng **Tiếng Việt**.

| Bạn cần | Bắt đầu với | Xem thêm |
| :--- | :--- | :--- |
| Framework để xây agent | [Pipecat](https://github.com/pipecat-ai/pipecat) hoặc [LiveKit Agents](https://github.com/livekit/agents) | [Frameworks](README.md#frameworks) |
| Thử nhanh trên máy | [FastRTC](https://github.com/gradio-app/fastrtc) hoặc [Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech) | [Starters and examples](README.md#starters-and-examples) |
| Phát hiện giọng nói (VAD) | [Silero VAD](https://github.com/snakers4/silero-vad) | [VAD](README.md#voice-activity-detection-and-audio-cleanup) |
| Nhận biết lượt nói | [Smart Turn](https://github.com/pipecat-ai/smart-turn), hoặc [bộ phát hiện có sẵn trong LiveKit Agents](https://docs.livekit.io/agents/logic/turns/turn-detector/) (không hỗ trợ tiếng Việt) | [Turn detection](README.md#turn-detection) |
| STT streaming trên GPU của mình | [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) hoặc [Kyutai STT](https://github.com/kyutai-labs/delayed-streams-modeling) | [Choosing an open STT model](README.md#choosing-an-open-stt-model) |
| STT chạy trên thiết bị | [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), [whisper.cpp](https://github.com/ggml-org/whisper.cpp) hoặc [Moonshine](https://github.com/moonshine-ai/moonshine) | [On-device runtimes](README.md#on-device-runtimes) |
| TTS chạy trên CPU | [Pocket TTS](https://github.com/kyutai-labs/pocket-tts) hoặc [Kitten TTS](https://github.com/KittenML/KittenTTS) | [Choosing an open TTS model](README.md#choosing-an-open-tts-model) |
| TTS có clone giọng | [CosyVoice](https://github.com/QwenAudio/CosyVoice), hoặc [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) kèm [faster-qwen3-tts](https://github.com/andimarafioti/faster-qwen3-tts) để streaming | [Choosing an open TTS model](README.md#choosing-an-open-tts-model) |
| Một model vừa nghe vừa nói | [OpenAI Realtime](https://developers.openai.com/api/docs/guides/realtime), [Gemini Live](https://aistudio.google.com/docs/live-api), hoặc [Moshi](https://github.com/kyutai-labs/moshi) nếu muốn tự host | [Speech-to-speech models](README.md#speech-to-speech-models) |
| Số điện thoại cho agent | [Twilio Media Streams](https://www.twilio.com/docs/voice/media-streams), hoặc [jambonz](https://github.com/jambonz/jambonz-feature-server) nếu muốn tự host | [Telephony and transport](README.md#telephony-and-transport) |
| Biết ai đang nói | [WeSpeaker](https://github.com/wenet-e2e/wespeaker) cho voiceprint, [pyannote.audio](https://github.com/pyannote/pyannote-audio) để tách người nói | [Speaker recognition](README.md#speaker-recognition-voiceprint) |
| Loa, đồ chơi hay robot dùng ESP32 | [XiaoZhi ESP32](https://github.com/78/xiaozhi-esp32) với [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server) | [Devices and IoT](README.md#devices-and-iot) |
| Tiếng Việt | [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) trên GPU hoặc [Moonshine](https://github.com/moonshine-ai/moonshine) Tiny Streaming trên CPU để nghe, [Smart Turn](https://github.com/pipecat-ai/smart-turn) để nhận biết lượt nói, [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) để nói; [Soniox](https://soniox.com/platform/vietnamese) nếu cần API streaming có sẵn cho cả hai | [Giọng nói tiếng Việt](#giọng-nói-tiếng-việt) |
| Kiểm thử trước khi ra mắt | [τ²-bench](https://github.com/sierra-research/tau2-bench) để chấm nhiệm vụ, [voicetest](https://github.com/voicetestdev/voicetest) để giả lập cuộc gọi | [Evaluation and benchmarks](README.md#evaluation-and-benchmarks) |

<div align="right"><a href="#mục-lục">↑ Về mục lục</a></div>

## So sánh nhà cung cấp

> [!NOTE]
> Giá và kết quả benchmark thay đổi quá nhanh để ghi vào danh sách. Khi chọn, hãy xem trang giá của từng nhà cung cấp và các bảng xếp hạng bên dưới.

- **So cùng một đơn vị.** STT tính theo giờ âm thanh hoặc giờ kết nối, TTS theo ký tự, token hoặc phút giọng đọc, speech-to-speech theo token âm thanh hoặc theo phút. Hãy quy về chi phí cho một phút hội thoại, tính cả các tính năng cộng thêm như tách người nói.
- **Kiểm tra khả năng streaming.** Voice agent cần STT trả kết quả từng phần, và TTS stream được âm thanh và bắt đầu đọc khi văn bản mới có một phần.
- **Chọn LLM theo cả tốc độ lẫn độ chính xác.** Đây thường là khâu chậm nhất, và điều quan trọng là thời gian đến câu đầu tiên chứ không phải tổng thời gian. Benchmark của Pipecat coi khoảng 700 ms đến token trả lời đầu tiên là giới hạn cho phần lớn voice agent. Phần suy luận trước khi trả lời cộng thêm vào mọi lượt, nên hãy thử khi tắt hoặc để ở mức thấp, và kiểm tra xem LLM còn gọi tool và làm theo chỉ dẫn đúng ở cuối một cuộc hội thoại dài hay không.
- **Model mã nguồn mở tự host** không mất phí theo phút: bạn trả tiền máy và công vận hành.
- **Thử trên âm thanh của chính bạn,** từ đúng khu vực triển khai: độ trễ và độ chính xác phụ thuộc vào ngôn ngữ, giọng, tiếng ồn và mạng. Với tiếng Việt, hãy dựng một bộ test nhỏ từ cuộc gọi thật, có nhiều giọng vùng miền và một chút tiếng ồn.

Các bảng xếp hạng để bắt đầu:

- [Coval benchmarks](https://github.com/coval-ai/benchmarks): độ trễ và độ chính xác của các nhà cung cấp STT, TTS và speech-to-speech, cập nhật liên tục, phương pháp công khai.
- [Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard): tỉ lệ lỗi từ và tốc độ của model nhận dạng giọng nói mở.
- [TTS Arena](https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2): người nghe bình chọn mù giữa các model và dịch vụ TTS.
- [Pipecat voice readiness](https://www.pipecat.ai/benchmarks/voice-readiness): LLM trong hội thoại 30 lượt có gọi tool, xếp theo độ chính xác và thời gian đến câu trả lời đầu tiên.
- [LiveKit LLM latency](https://livekit.com/benchmarks/latency): thời gian đến token đầu và câu hoàn chỉnh đầu tiên của các LLM dạng dịch vụ, đo liên tục.

<div align="right"><a href="#mục-lục">↑ Về mục lục</a></div>

## Các nhóm trong danh sách

Bảng đầy đủ của từng nhóm nằm ở bản tiếng Anh.

| Nhóm | Gồm những gì |
| :--- | :--- |
| [Frameworks](README.md#frameworks) | Framework để xây agent (Pipecat, LiveKit Agents, TEN, OpenAI Agents SDK…), nền tảng tự host thay cho Vapi/Retell, SDK phía client, ví dụ mẫu. |
| [Telephony and transport](README.md#telephony-and-transport) | Đưa âm thanh tới agent: máy chủ WebRTC, SIP, Asterisk, Twilio Media Streams. |
| [Voice activity detection](README.md#voice-activity-detection-and-audio-cleanup) | VAD, khử tiếng vọng, lọc nhiễu và tách giọng (voice isolation): giữ giọng người nói chính, bỏ tiếng ồn và giọng người khác xung quanh. |
| [Turn detection](README.md#turn-detection) | Model đoán người dùng đã nói xong chưa, thay cho việc chờ im lặng cố định. |
| [Speaker recognition](README.md#speaker-recognition-voiceprint) | Voiceprint, tách người nói (diarization), phát hiện giọng giả và watermark. |
| [Speech-to-text](README.md#speech-to-text) | Model ASR, server streaming, runtime chạy trên thiết bị. |
| [Text-to-speech](README.md#text-to-speech) | TTS nhanh và streaming, TTS biểu cảm và clone giọng, công cụ phục vụ (serving). |
| [Speech-to-speech models](README.md#speech-to-speech-models) | Model full-duplex vừa nghe vừa nói, và các API realtime thương mại. |
| [Wake word](README.md#wake-word) | Phát hiện từ đánh thức như "Hey…" trên máy chủ hoặc vi điều khiển. |
| [Devices and IoT](README.md#devices-and-iot) | Hệ sinh thái XiaoZhi ESP32, SDK cho vi điều khiển, đồ chơi AI, robot, thiết bị đeo, nhà thông minh. |
| [Voice for coding agents](README.md#voice-for-coding-agents) | Nói chuyện với Claude Code, Codex và các coding agent khác. |
| [Commercial speech APIs](README.md#commercial-speech-apis) | Dịch vụ STT, TTS và nền tảng voice agent trả phí. |
| [Evaluation and benchmarks](README.md#evaluation-and-benchmarks) | Đo độ trễ, tỉ lệ hoàn thành nhiệm vụ, chất lượng hội thoại. |
| [Learning resources](README.md#learning-resources) | Hướng dẫn, khoá học và bài viết chuyên sâu. |

<div align="right"><a href="#mục-lục">↑ Về mục lục</a></div>

## Giọng nói tiếng Việt

Model, dữ liệu và dịch vụ cho voice agent tiếng Việt.

> [!IMPORTANT]
> Đọc kỹ model card trước khi dùng cho mục đích thương mại: nhiều model tiếng Việt tốt nhất chỉ cho phép dùng phi thương mại.

**Model dạng dịch vụ có hỗ trợ tiếng Việt:** [Soniox](https://soniox.com/platform/vietnamese) cho STT và TTS streaming, [ElevenLabs](https://elevenlabs.io/) cho STT (Scribe) và TTS độ trễ thấp (Flash), và các API speech-to-speech [Gemini Live](https://aistudio.google.com/docs/live-api), [OpenAI Realtime](https://developers.openai.com/api/docs/guides/realtime), [Soniox Omnio](https://soniox.com/omnio) (full duplex). Hãy thử trên chính bản ghi của bạn: độ chính xác thay đổi theo giọng vùng miền, tiếng ồn và từ vựng.

**Model mở đa ngôn ngữ có ghi tiếng Việt trong model card.** Có tên trong danh sách ngôn ngữ chưa chắc đã xử lý tốt tiếng Việt, nên hãy thử trước khi chọn. Kích thước, khả năng streaming và giấy phép được so sánh trong các bảng [STT](README.md#choosing-an-open-stt-model), [TTS](README.md#choosing-an-open-tts-model) và [speech-to-speech](README.md#choosing-an-open-model).

- **STT streaming:** [Nemotron 3.5 ASR Streaming](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b), [Moonshine](https://github.com/moonshine-ai/moonshine) (Tiny Streaming), [Vosk](https://alphacephei.com/vosk/models) và [tinyasr](https://github.com/dkaraush/tinyasr) (GPL-3.0).
- **STT offline hoặc theo đoạn:** [Qwen3-ASR](https://huggingface.co/Qwen/Qwen3-ASR-1.7B), [VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR), [Cohere Transcribe 2](https://huggingface.co/CohereLabs/cohere-transcribe-2.0), [Whisper](https://github.com/openai/whisper) và một [Zipformer cho sherpa-onnx](https://huggingface.co/csukuangfj/sherpa-onnx-zipformer-vi-2025-04-20).
- **Nhận biết lượt nói:** [Smart Turn](https://github.com/pipecat-ai/smart-turn). Model của LiveKit và Fish Audio không ghi hỗ trợ tiếng Việt.
- **TTS có clone giọng:** [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2), [MOSS-TTS v1.5](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5), [ZONOS3-Mini](https://huggingface.co/Zyphra/ZONOS3-Mini), [Fish Audio Drama 3](https://huggingface.co/fishaudio/drama-3) (miễn phí khi doanh thu dưới một mức trần) và [OmniVoice](https://github.com/k2-fsa/OmniVoice) (không dùng thương mại).
- **TTS chỉ có giọng sẵn:** [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), [Piper](https://huggingface.co/rhasspy/piper-voices/tree/main/vi/vi_VN) (giọng vi_VN) và [Magpie TTS Multilingual](https://huggingface.co/nvidia/magpie_tts_multilingual_357m) (năm giọng của người nói tiếng Anh; fine-tune được bằng NeMo).
- **Đưa giọng nói thẳng vào LLM, trả lời bằng chữ:** [Ultravox](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b).
- **Speech-to-speech:** [Sophon-Realtime](https://github.com/adventists-ai/sophon-realtime) (full-duplex). [Qwen3-Omni](https://github.com/QwenLM/Qwen3-Omni) nghe được tiếng Việt nhưng chỉ trả lời thành tiếng bằng 10 ngôn ngữ khác.

**Gợi ý chọn nhanh cho voice agent tiếng Việt:**

- **Nghe, dùng được trong sản phẩm thương mại đóng mã nguồn:** Nemotron 3.5 ASR Streaming trên GPU, Moonshine Tiny Streaming trên thiết bị, hoặc các model tiếng Việt của Vosk. Cả ba đều streaming thật sự. VietNote, Eliana, VieGem, Gipformer và Zipformer 30M của hynt cũng có bản streaming nhưng không cho dùng thương mại; tinyasr theo GPL-3.0 nên app phân phối kèm model phải mở mã nguồn.
- **Nói, thời gian thực trên CPU, streaming, dùng thương mại được:** VieNeu-TTS v3 Turbo và ZeroTTS, đều làm riêng cho tiếng Việt. VieNeu clone được giọng; ZeroTTS chỉ có tám giọng sẵn.
- **Nói, chạy trên GPU, streaming, có clone giọng, dùng thương mại được:** ZONOS3-Mini (chạy được cả trên CPU, nhưng hãy đo tốc độ trước), VoxCPM2 và MOSS-TTS v1.5 (bản 4B), hoặc Fish Audio Drama 3 nếu doanh thu dưới mức trần.

Độ chính xác và chất lượng giọng chênh nhau nhiều, nên hãy đo trên cuộc gọi thật và nghe thử với câu của chính bạn, có cả tên riêng, chữ số và từ tiếng Anh.

> [!TIP]
> Cột **Giấy phép** ghi giấy phép của code, hoặc giấy phép của weights nếu chặt hơn. "Other" là giấy phép riêng, giới hạn chính được ghi trong mô tả; hãy đọc kỹ trước khi dùng. "Not stated" là không ghi giấy phép: mặc định bạn chưa được phép dùng lại. "Commercial" là dịch vụ trả phí.

### Nhận dạng giọng nói tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [PhoWhisper](https://huggingface.co/vinai/PhoWhisper-large) | Hugging Face | BSD-3-Clause | Whisper do VinAI fine-tune trên 844 giờ tiếng Việt nhiều vùng giọng. Có các cỡ từ tiny đến large. |
| [VietASR](https://github.com/dangvansam/viet-asr) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-asr) | Apache-2.0 | Zipformer transducer (86M) xuất luôn chữ hoa, dấu câu và chữ số trong một lượt. |
| [Gipformer](https://github.com/ggroup-ai-lab/gipformer) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gipformer) | CC-BY-NC-4.0 | Zipformer transducer 68M, tối ưu cho âm thanh tổng đài nhiều nhiễu và giọng các vùng miền; bản 1.5 có thêm model streaming với chunk 640 ms, xuất ONNX cho sherpa-onnx. Từ 17/12/2026, mọi checkpoint chuyển từ MIT sang CC BY-NC 4.0, không dùng thương mại. |
| [Zipformer 30M RNNT (6000h)](https://huggingface.co/hynt/Zipformer-30M-RNNT-6000h) | Hugging Face | CC-BY-NC-ND-4.0 | Transducer nhỏ (30M), train trên 6.000 giờ tiếng Việt, chạy nhanh trên CPU. Có thêm [checkpoint streaming](https://huggingface.co/hynt/Zipformer-30M-RNNT-Streaming-6000h) giải mã theo chunk 16, 32 hoặc 64 frame. |
| [ViStreamASR](https://github.com/nguyenvulebinh/ViStreamASR) | ![GitHub stars](https://badgen.net/github/stars/nguyenvulebinh/ViStreamASR) | MIT | Nhận dạng tiếng Việt streaming theo thời gian thực. Không có commit mới từ tháng 7/2025. Code theo MIT; weights không ghi giấy phép. |
| [wav2vec2 Vietnamese 250h](https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h) | Hugging Face | CC-BY-NC-4.0 | wav2vec 2.0 fine-tune trên 250 giờ tiếng Việt. |
| [QUAN-Transcribe](https://github.com/qnguyen3/QUAN-Transcribe) | ![GitHub stars](https://badgen.net/github/stars/qnguyen3/QUAN-Transcribe) | Gemma (weights) | ASR tiếng Việt tốc độ cao, dùng backbone EmbeddingGemma. Weights cần xin quyền truy cập, theo Gemma Terms of Use. |
| [Parakeet CTC 0.6B Vietnamese](https://huggingface.co/nvidia/parakeet-ctc-0.6b-Vietnamese) | Hugging Face | NVIDIA Open Model License | ASR tiếng Việt pha tiếng Anh của NVIDIA, train trên hơn 2.000 giờ, có dấu câu và viết hoa; được phép dùng thương mại. |
| [VietNote ASR](https://github.com/kaisye/vietnote-asr) | ![GitHub stars](https://badgen.net/github/stars/kaisye/vietnote-asr) | CC-BY-NC-SA-4.0 (weights) | Zipformer streaming (78M) chạy trên một lõi CPU, nhận được từ tiếng Anh xen trong câu tiếng Việt; các model đi kèm thêm chữ số, dấu câu và chữ hoa. Chạy bằng sherpa-onnx. Code theo Apache-2.0, nhưng weights chỉ dùng phi thương mại từ ngày 25/11/2026 (bản tải trước ngày đó vẫn theo Apache-2.0). |
| [ChunkFormer](https://github.com/khanld/chunkformer) | ![GitHub stars](https://badgen.net/github/stars/khanld/chunkformer) | CC-BY-4.0 (RNN-T weights) | Conformer chia đoạn cho bản ghi dài (ICASSP 2025), có model tiếng Việt CTC và RNN-T, chạy streaming và xuất ONNX. Weights CTC chỉ dùng phi thương mại. |
| [MOSS-Transcribe-Diarize Vietnamese](https://huggingface.co/hynt/MOSS-Transcribe-Diarize-Vietnamese-6000h) | Hugging Face | CC-BY-NC-SA-4.0 | MOSS-Transcribe-Diarize fine-tune trên khoảng 6.000 giờ tiếng Việt: chép lời kèm nhãn người nói cho hội thoại nhiều người. |
| [Sherpa Vietnamese ASR](https://github.com/welcomyou/sherpa-vietnamese-asr) | ![GitHub stars](https://badgen.net/github/stars/welcomyou/sherpa-vietnamese-asr) | MIT | Ứng dụng chép lời tiếng Việt và tách người nói chạy offline trên CPU cho Windows, dạng app desktop hoặc web service nội bộ. App desktop dùng PyQt6, theo GPL-3.0 trừ khi mua giấy phép thương mại. |
| [Eliana-ASR 2.0 (vi)](https://huggingface.co/nhathoangdev/Eliana-ASR-2.0-vi) | Hugging Face | CC-BY-NC-SA-4.0 | Model CTC 363M dùng audio encoder của EmbeddingGemma 2, train trên khoảng 11.400 giờ; cùng một bộ weights vừa chép lời cả file vừa streaming theo đoạn 0,48 giây, nhanh khoảng 3 lần thời gian thực trên CPU laptop, qua gói Python `eliana-asr`. Kết quả viết thường, không dấu câu. Cùng tác giả với vi-asr-bench. |
| [VieGem-ASR](https://huggingface.co/5CD-AI/VieGem-ASR) | Hugging Face | CC-BY-NC-SA-4.0 | Model CTC streaming 359M dùng audio encoder của EmbeddingGemma 2, tối ưu cho từ tiếng Anh xen trong câu tiếng Việt, có thể dùng thêm language model KenLM. Kết quả viết thường, không dấu câu; khi dùng phải tuân theo cả điều khoản của Gemma. |

### Tổng hợp giọng nói tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) | ![GitHub stars](https://badgen.net/github/stars/pnnbao97/VieNeu-TTS) | Apache-2.0 | TTS tiếng Việt và tiếng Anh. Model mở v3 Turbo (khoảng 130M tham số, Apache-2.0) cho âm thanh 48 kHz, clone giọng từ đoạn mẫu 3–8 giây, streaming từng frame qua API tương thích OpenAI, và chạy trên CPU bằng ONNX Runtime. Bản v4 là độc quyền, chỉ dùng qua VieNeu API; các bản GGUF 0.3B cũ chỉ dùng phi thương mại (CC-BY-NC-4.0). |
| [F5-TTS Vietnamese](https://huggingface.co/hynt/F5-TTS-Vietnamese-ViVoice) | Hugging Face | CC-BY-NC-SA-4.0 | F5-TTS fine-tune trên bộ viVoice; clone giọng zero-shot tự nhiên. |
| [VietTTS](https://github.com/dangvansam/viet-tts) | ![GitHub stars](https://badgen.net/github/stars/dangvansam/viet-tts) | Apache-2.0 | TTS tiếng Việt có clone giọng và API tương thích OpenAI. |
| [viXTTS](https://huggingface.co/capleaf/viXTTS) | Hugging Face | CPML | XTTS-v2 fine-tune cho tiếng Việt. Kế thừa giấy phép CPML nên không dùng thương mại được. |
| [IndexTTS-2 Vietnamese](https://huggingface.co/dinhthuan/index-tts-2-vietnamese) | Hugging Face | Apache-2.0 | IndexTTS-2 fine-tune cho tiếng Việt. Model card ghi Apache-2.0 nhưng cũng ghi dùng thương mại cần xin phép tác giả IndexTTS; weights gốc của IndexTTS-2 dùng giấy phép riêng của bilibili. |
| [vietTTS](https://github.com/NTT123/vietTTS) | ![GitHub stars](https://badgen.net/github/stars/NTT123/vietTTS) | MIT | TTS tiếng Việt đời đầu (duration model + HiFi-GAN); hữu ích để tham khảo. |
| [ZeroTTS](https://github.com/zeroweight-ai/ZeroTTS) | ![GitHub stars](https://badgen.net/github/stars/zeroweight-ai/ZeroTTS) | MIT | TTS tiếng Việt (202M tham số) có tám giọng sẵn, âm thanh 48 kHz; streaming nhanh hơn thời gian thực trên CPU qua ONNX Runtime. Bản mở không clone giọng được: bộ mã hoá giọng chưa công bố, nên muốn có giọng mới phải tạo trên nền tảng của nhóm tác giả rồi nhập vào. |
| [OmniVoice Vietnamese](https://huggingface.co/splendor1811/omnivoice-vietnamese) | Hugging Face | Apache-2.0 | OmniVoice fine-tune trên 1.000 giờ tiếng Việt để clone giọng. Được huấn luyện trên Dolly-Audio, bộ dữ liệu không cho dùng thương mại, và weights gốc của OmniVoice là CC-BY-NC, nên nhãn Apache-2.0 trên model card không có nghĩa là được dùng thương mại. |
| [Kokoro Vietnamese](https://github.com/iamdinhthuan/Kokoro-Vietnamese) | ![GitHub stars](https://badgen.net/github/stars/iamdinhthuan/Kokoro-Vietnamese) | Apache-2.0 | Kokoro fine-tune cho tiếng Việt, có checkpoint PyTorch và ONNX cùng nhiều bộ giọng. |
| [ZipVoice Vietnamese](https://huggingface.co/hynt/ZipVoice-Vietnamese-2500h) | Hugging Face | CC-BY-NC-SA-4.0 | ZipVoice (123M, flow matching) fine-tune trên 2.500 giờ tiếng Việt để clone giọng zero-shot. |
| [V-TTS](https://github.com/tronghieuit/v-tts) | ![GitHub stars](https://badgen.net/github/stars/tronghieuit/v-tts) | CC-BY-NC-4.0 | TTS tiếng Việt nhỏ gọn (74,8M tham số) chạy trên CPU, có sẵn năm giọng miền Bắc và miền Nam, clone giọng zero-shot từ vài giây audio. |
| [Gwen-TTS](https://github.com/ggroup-ai-lab/gwen-tts) | ![GitHub stars](https://badgen.net/github/stars/ggroup-ai-lab/gwen-tts) | MIT | Qwen3-TTS 0.6B fine-tune để clone giọng tiếng Việt, của nhóm làm Gipformer. Huấn luyện trên khoảng 1.000 giờ audio thu thập từ TikTok. |
| [ViZipVoice](https://github.com/iamdinhthuan/ViZipvoice) | ![GitHub stars](https://badgen.net/github/stars/iamdinhthuan/ViZipvoice) | Apache-2.0 | ZipVoice fine-tune trên khoảng 6.500 giờ tiếng Việt và 500 giờ tiếng Anh để clone giọng zero-shot, có sẵn bước chuẩn hoá văn bản tiếng Việt. Model card không nói dữ liệu huấn luyện lấy từ đâu. |

### Dữ liệu và benchmark tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [viVoice](https://huggingface.co/datasets/capleaf/viVoice) | Hugging Face | CC-BY-NC-SA-4.0 | Khoảng 1.000 giờ giọng nói tiếng Việt đã làm sạch, lấy từ YouTube, dùng để train TTS. |
| [PhoAudiobook](https://huggingface.co/datasets/thivux/phoaudiobook) | Hugging Face | Other | Kho sách nói tiếng Việt lớn, dùng cho TTS đoạn dài. Cần xin quyền truy cập; chỉ dùng cho nghiên cứu hoặc giáo dục, không được phân phối lại. |
| [Dolly-Audio](https://huggingface.co/datasets/dolly-vn/dolly-audio-1000h-vietnamese) | Hugging Face | CC-BY-NC-SA-4.0 | Khoảng 1.000 giờ giọng nói tiếng Việt nhiều người đọc, dùng cho TTS. Chỉ dùng cho nghiên cứu. |
| [DongLaoAudio](https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-5000h) | Hugging Face | Apache-2.0, CC-BY-4.0 (Vi-En) | Giọng nói tổng hợp kèm transcript, dùng cho TTS và clone giọng: khoảng 5.000 giờ tiếng Việt 48 kHz, và [bộ Vi-En](https://huggingface.co/datasets/DongLao/DongLaoAudio-Vi-En-2000h) riêng gồm 2.000 giờ câu trộn tiếng Việt và tiếng Anh 24 kHz. Theo card, không có giọng người thật; card không nêu tên model TTS đã dùng để sinh dữ liệu. |
| [Bud500](https://huggingface.co/datasets/linhtran92/viet_bud500) | Hugging Face | CC-BY-NC-SA-4.0 | Khoảng 500 giờ dữ liệu ASR tiếng Việt đa dạng. |
| [VLSP 2020 (100h)](https://huggingface.co/datasets/doof-ferb/vlsp2020_vinai_100h) | Hugging Face | CC-BY-4.0 | 100 giờ dữ liệu ASR tiếng Việt công bố cho VLSP 2020. |
| [VIVOS](https://huggingface.co/datasets/AILAB-VNUHCM/vivos) | Hugging Face | CC-BY-NC-SA-4.0 | Bộ dữ liệu đọc văn bản 15 giờ kinh điển của ĐHQG TP.HCM. |
| [VietMed](https://huggingface.co/datasets/leduckhai/VietMed) | Hugging Face | MIT | Dữ liệu nhận dạng giọng nói tiếng Việt trong lĩnh vực y tế. |
| [ViMD](https://huggingface.co/datasets/nguyendv02/ViMD_Dataset) | Hugging Face | CC-BY-NC-ND-4.0 | Giọng nói tiếng Việt đa phương ngữ, phủ cả 63 tỉnh thành. |
| [Common Voice (Vietnamese)](https://commonvoice.mozilla.org/vi) | – | CC0-1.0 | Bản ghi tiếng Việt do cộng đồng đóng góp, thuộc dự án Common Voice của Mozilla. |
| [VietSpeech](https://huggingface.co/datasets/NhutP/VietSpeech) | Hugging Face | Apache-2.0 | Khoảng 1.100 giờ dữ liệu ASR tiếng Việt từ mạng xã hội, đủ giọng Bắc, Trung, Nam. Cần đăng nhập Hugging Face để tải. |
| [Vietnam-Celeb](https://github.com/thanhpv2102/Vietnam-Celeb.Interspeech) | ![GitHub stars](https://badgen.net/github/stars/thanhpv2102/Vietnam-Celeb.Interspeech) | Not stated | Dữ liệu nhận dạng người nói: khoảng 87.000 câu nói tự nhiên, nhiều nhiễu, của 1.000 người, đủ ba vùng giọng chính (Interspeech 2023). |
| [VoxVietnam](https://huggingface.co/datasets/hustep-lab/VoxVietnam-Dataset) | Hugging Face | CC-BY-NC-4.0 | Dữ liệu nhận dạng người nói đa thể loại: khoảng 187.000 câu của 1.406 người. |
| [FLEURS](https://huggingface.co/datasets/google/fleurs) | Hugging Face | CC-BY-4.0 | Benchmark đa ngôn ngữ, có phần tiếng Việt (vi_vn). |
| [Vietnamese ASR leaderboard](https://huggingface.co/datasets/VietAudio-team/Vietnamese-asr-leaderboard) | Hugging Face | Apache-2.0 | Kết quả của các hệ thống ASR mở và thương mại trên các bộ test tiếng Việt. |
| [vi-asr-bench](https://github.com/nhathoang0110/vi-asr-bench) | ![GitHub stars](https://badgen.net/github/stars/nhathoang0110/vi-asr-bench) | Apache-2.0 | Bộ đánh giá ASR tiếng Việt tái lập được: 14 bộ test công khai, một bộ chuẩn hoá văn bản chung, và công bố transcript của mọi model mở và API được chấm (hiện 31 hệ thống). Có bước kiểm tra model streaming có thật sự streaming không, và đánh dấu tập test mà model đã train trên cùng nguồn. |

### Công cụ tiếng Việt

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [wyoming-vietnamese](https://github.com/luuquangvu/wyoming-vietnamese) | ![GitHub stars](https://badgen.net/github/stars/luuquangvu/wyoming-vietnamese) | MIT | STT và TTS tiếng Việt cho Home Assistant qua giao thức Wyoming. |
| [Bắp](https://github.com/vietanhdev/bap) | ![GitHub stars](https://badgen.net/github/stars/vietanhdev/bap) | MIT | Firmware trợ lý giọng nói tiếng Việt cho SenseCAP Watcher (ESP32-S3), nói chuyện thẳng với Gemini Live, có tool chạy trên thiết bị và cập nhật OTA. |

### Dịch vụ thương mại trong nước

| Tên | Sao | Giấy phép | Mô tả |
| :--- | :--- | :--- | :--- |
| [FPT.AI](https://fpt.ai/) | – | Commercial | STT và TTS hỗ trợ giọng vùng miền, kèm nền tảng voice bot. |
| [Viettel AI](https://viettelai.vn/) | – | Commercial | STT, TTS và voice bot cho tổng đài. |
| [VNPT SmartVoice](https://smartvoice.vnpt.vn/en) | – | Commercial | STT, TTS và sinh trắc học giọng nói qua API và SDK. |
| [Vbee](https://vbee.vn/en) | – | Commercial | TTS với nhiều giọng tiếng Việt, có API. |
| [Zalo AI](https://ai.zalo.solutions/) | – | Commercial | TTS và ASR tiếng Việt của VNG. |

<div align="right"><a href="#mục-lục">↑ Về mục lục</a></div>

## Đóng góp

Rất hoan nghênh góp ý. Đọc [CONTRIBUTING.md](CONTRIBUTING.md) rồi mở pull request hoặc issue (viết tiếng Việt cũng được). Khi thêm một dòng vào mục tiếng Việt của [README.md](README.md), hãy thêm dòng tương ứng vào đây với mô tả tiếng Việt; nếu không tiện viết tiếng Việt, cứ chép mô tả tiếng Anh, người duy trì sẽ dịch sau.

<div align="center">

---

**Nếu danh sách này giúp bạn tiết kiệm thời gian, một ⭐ sẽ giúp người khác tìm thấy nó.**

<sub>Do <a href="https://github.com/vectornguyen76">Vector Nguyen</a> và cộng đồng duy trì · <a href="#mục-lục">↑ Lên đầu trang</a></sub>

</div>
