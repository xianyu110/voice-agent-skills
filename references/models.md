# 语音模型路由速查（TryAllAPI 实测快照 2026-12-23）

> 实际扣费 = `unit_price` × 令牌分组倍率；音频/实时类模型多为专用端点，调用前请看对应实测专页。

| 模型 ID | 厂商 | 支持端点 | unit_price | 用途 | 实测专页 |
|---|---|---|---:|---|---|
| `qwen3.8-omni-flash-realtime` | Qwen | realtime | $0.23 | 音频,文本 | [查看](https://xianyu110.github.io/tryallapi-hub/models/qwen3.8-omni-flash-realtime.html) |
| `gemini-3.8-flash-tts` | Google | gemini, openai, geminitts | $0.5 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-3.8-flash-tts.html) |
| `eleven_v4_turbo` | ElevenLabs | Text to speech | $0.4 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html) |
| `eleven_flash_v2_5` | ElevenLabs | Text to speech | $0.4 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/eleven_flash_v2_5.html) |
| `scribe_v3` | ElevenLabs | Speech to text | $5.55556e-05 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html) |
| `scribe_v2` | ElevenLabs | Speech to text | $5.55556e-05 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/scribe_v2.html) |
| `speech-2.8-hd` | Minimax | Async speech, Sync speech | $0.51471 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/speech-2.8-hd.html) |
| `speech-2.8-turbo` | Minimax | Async speech, Sync speech | $0.29412 | 音频 | [查看](https://xianyu110.github.io/tryallapi-hub/models/speech-2.8-turbo.html) |
| `MiniMax-Voice-Design` | Minimax | Voice design | $0.29412 | 音色 | [查看](https://xianyu110.github.io/tryallapi-hub/models/MiniMax-Voice-Design.html) |
| `gemini-helium` | Google | gemini, openai | $1.5 | 对话,识图,工具,1M | [查看](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html) |

## 注意

- `qwen3.8-omni-flash-realtime` 的端点是 `realtime`，不是普通 chat completions。
- `scribe_v3` / `scribe_v2` 为 `Speech to text`；`eleven_v4_turbo` / `eleven_flash_v2_5` / `gemini-3.8-flash-tts` 为 TTS 类；`speech-2.8-hd` / `speech-2.8-turbo` 支持异步/同步语音；`MiniMax-Voice-Design` 为音色设计。
- 12 月热度很高的 Gemini Live Duplex 1 / Live 1 / Gemini Transcribe 1 **尚未在本站 278 模型快照中上架**，本仓库仅把它们作为行业趋势参考，不写成可直接调用的模型。
