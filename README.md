<div align="center">

# 🎙️ Voice Agent Skills

**12 个实时语音 / 电话 Agent Skills · 全双工对话 · IVR 客服 · 配音 · 转写 · 质检**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-12-8b5cf6)](#-skills--技能列表)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-d97757)](#-安装)
[![Codex](https://img.shields.io/badge/Codex-ready-111111)](#-安装)
[![Cursor](https://img.shields.io/badge/Cursor-ready-2563eb)](#-安装)
[![TryAllAPI 实测](https://img.shields.io/badge/TryAllAPI-10%20语音模型-059669)](#-实测入口--tryallapi)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[中文](#-中文) · [English](#-english) · [Skills 列表](#-skills--技能列表) · [模型路由](#-模型路由)

</div>

---

## 🇨🇳 中文

> ### 🚀 在哪里用（已实测可用）
>
> - **TryAllAPI 统一入口**：<https://tryallapi.com/> （OpenAI 兼容，`https://tryallapi.com/v1`；国内节点 `https://api.tryallapi.com/v1`）
> - **278 模型实测汇总**：<https://xianyu110.github.io/tryallapi-hub/> ｜ [全部语音/音视频模型索引](https://xianyu110.github.io/tryallapi-hub/#全模型索引)
> - **语音模型速查表**：[references/models.md](references/models.md)

2026 年 12 月是实时语音模型集中爆发的一个月：全双工「边听边看边说」、多语言任务型电话助手、长音频转写同时刷新榜单。本仓库把「做一个能上线的语音 Agent」拆成 **12 个可单独安装的 Agent Skill**，每个 skill 明确触发条件、模型路由、工作流、验收清单与合规边界。

### ⚡ 一行安装

```bash
npx skills add xianyu110/voice-agent-skills
```

或手动安装：

```bash
git clone https://github.com/xianyu110/voice-agent-skills.git
mkdir -p ~/.claude/skills && cp -r voice-agent-skills/skills/* ~/.claude/skills/
# Codex: ~/.codex/skills/   Cursor: .cursor/skills/
```

### Skills 列表

| # | Skill | 解决什么问题 |
|---|---|---|
| 1 | [`full-duplex-dialogue`](skills/full-duplex-dialogue/SKILL.md) | 全双工对话、区分附和与打断、状态机 |
| 2 | [`ivr-customer-service`](skills/ivr-customer-service/SKILL.md) | 电话 IVR、退款/改签闭环、转人工 |
| 3 | [`appointment-booking`](skills/appointment-booking/SKILL.md) | 语音预约、时间歧义、冲突检测 |
| 4 | [`multilingual-dubbing`](skills/multilingual-dubbing/SKILL.md) | 多语言配音、术语表、时长对齐 |
| 5 | [`meeting-transcription`](skills/meeting-transcription/SKILL.md) | 会议转写、说话人分离、带时间码纪要 |
| 6 | [`voice-cloning-consent`](skills/voice-cloning-consent/SKILL.md) | 音色设计、声音授权与留痕 |
| 7 | [`tts-batch-production`](skills/tts-batch-production/SKILL.md) | 批量 TTS、断点续跑、预算上限与字幕 |
| 8 | [`voice-qa-evaluation`](skills/voice-qa-evaluation/SKILL.md) | 语音 Agent 质检、rubric 与回归测试 |
| 9 | [`realtime-tool-calling`](skills/realtime-tool-calling/SKILL.md) | 实时语音工具调用、幂等与状态机 |
| 10 | [`audio-preprocessing`](skills/audio-preprocessing/SKILL.md) | 降噪、切分、响度归一、时间码映射 |
| 11 | [`voice-avatar-lipsync`](skills/voice-avatar-lipsync/SKILL.md) | 数字人口播、分镜表与音画同步 |
| 12 | [`voice-error-recovery`](skills/voice-error-recovery/SKILL.md) | 断网/超时/熔断与成本控制 |

### 模型路由

- 实时对话编排：[`qwen3.8-omni-flash-realtime`](https://xianyu110.github.io/tryallapi-hub/models/qwen3.8-omni-flash-realtime.html)（端点 `realtime`）
- TTS：[`eleven_v4_turbo`](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html) · [`eleven_flash_v2_5`](https://xianyu110.github.io/tryallapi-hub/models/eleven_flash_v2_5.html) · [`gemini-3.8-flash-tts`](https://xianyu110.github.io/tryallapi-hub/models/gemini-3.8-flash-tts.html) · [`speech-2.8-hd`](https://xianyu110.github.io/tryallapi-hub/models/speech-2.8-hd.html)
- STT：[`scribe_v3`](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html) · [`scribe_v2`](https://xianyu110.github.io/tryallapi-hub/models/scribe_v2.html)
- 音色设计：[`MiniMax-Voice-Design`](https://xianyu110.github.io/tryallapi-hub/models/MiniMax-Voice-Design.html)
- 任务编排与质检：[`gemini-helium`](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)

### 快速检查可用端点

```bash
export TRYALLAPI_KEY="你的密钥"
python scripts/voice_client.py --list-models
```

> 音频/实时模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），请以各模型实测专页列出的支持端点为准，不要默认套用 chat completions。

### 实测入口 / TryAllAPI

- 📊 [278 模型实测汇总站（含价格、分组倍率、支持端点）](https://xianyu110.github.io/tryallapi-hub/)
- 🔎 [qwen3.8-omni-flash-realtime 实测专页](https://xianyu110.github.io/tryallapi-hub/models/qwen3.8-omni-flash-realtime.html)
- 🔎 [scribe_v3 实测专页](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html)
- 🔎 [eleven_v4_turbo 实测专页](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html)
- 🌐 [TryAllAPI 模型广场](https://tryallapi.com/pricing)

<!-- RELATED:START -->
## 🔭 同类仓库（每日自动更新）

> 由 GitHub Actions 每天检索 GitHub 同类公开仓库（命中关键词：voice, speech, tts, asr, transcri, realtime），按星标排序自动更新；最近更新：**2026-12-28**。完整 30 个仓库数据见 [`related.json`](related.json)。

| 仓库 | 星标 | 语言 | 简介 |
| --- | ---: | --- | --- |
| [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) | 136,730 | Python | VoiceStudio is the open-source, fully-local ElevenLabs alternative — voice cloning, voice desig… |
| [jamiepine/voicebox](https://github.com/jamiepine/voicebox) | 63,919 | Python | The open-source AI voice studio. Clone, dictate, create. |
| [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) | 57,956 | Python | Open-Source Frontier Voice AI |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 45,680 | Python | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for mac… |
| [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) | 35,233 | C++ | XiaoZhi AI · Real-time voice & multimodal AI interaction system for smart hardware — open-sourc… |
| [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | 18,237 | Python | Open Source framework for voice agents, multimodal apps, and realtime AI. Maintained by Daily a… |
| [livekit/agents](https://github.com/livekit/agents) | 16,084 | Python | A framework for building realtime voice AI agents 🤖🎙️📹 |
| [cactus-compute/cactus](https://github.com/cactus-compute/cactus) | 15,685 | Python | Sub-50mb agentic, voice and vision intelligence for consumer devices. |
| [huggingface/speech-to-speech](https://github.com/huggingface/speech-to-speech) | 14,021 | Python | Build voice agents with open-source models |
| [altic-dev/FluidVoice](https://github.com/altic-dev/FluidVoice) | 13,856 | Swift | Fastest and only macOS Dictation app with most accurate on-device STT and custom trained AI cle… |
| [moonshine-ai/moonshine](https://github.com/moonshine-ai/moonshine) | 11,787 | C++ | Very low latency speech to text, intent recognition, and text to speech, for building voice age… |
| [TEN-framework/ten-framework](https://github.com/TEN-framework/ten-framework) | 11,291 | Python | Open-source framework for conversational voice AI agents |
| [KoljaB/RealtimeSTT](https://github.com/KoljaB/RealtimeSTT) | 10,297 | Python | A robust, efficient, low-latency speech-to-text library with advanced voice activity detection,… |
| [GetStream/Agents](https://github.com/GetStream/Agents) | 8,269 | Go | Quickly build text, voice and video agents. Fast, Go based Agent backend with SDKs for every la… |
| [dograh-hq/dograh](https://github.com/dograh-hq/dograh) | 6,478 | Python | Open source voice AI platform. Self-hosted alternative to Vapi and Retell. On Prem, BYOK across… |
| [buxuku/SmartSub](https://github.com/buxuku/SmartSub) | 6,445 | TypeScript | 视频转字幕、字幕翻译、AI 配音与声音克隆、字幕烧录——免费开源的一站式桌面工具。基于 Whisper / FunASR 等本地模型离线语音转文字，批量处理 + 全平台 GPU 加速，跨 W… |
| [usemoss/moss](https://github.com/usemoss/moss) | 6,395 | Python | Low-latency LLM inference with built-in retrieval for voice, web, and long-running agents. Pyth… |
| [liuzhao1225/YouDub-Desktop](https://github.com/liuzhao1225/YouDub-Desktop) | 6,054 | TypeScript | Open-source AI video localization and dubbing for YouTube/Bilibili: speech recognition, subtitl… |
| [ysharma3501/LuxTTS](https://github.com/ysharma3501/LuxTTS) | 5,913 | Python | A high-quality rapid TTS voice cloning model that reaches speeds of 150x realtime. |
| [Anil-matcha/open-skydive](https://github.com/Anil-matcha/open-skydive) | 4,984 | Python | Open-source voice-and-screen agent. Say it, your Mac does it. |

_表格仅展示前 20 个，其余见 [`related.json`](related.json)。_

> 收录规则：非 fork、未归档、未命中排除词；想新增或剔除仓库，欢迎通过 [Issue 表单](https://github.com/xianyu110/voice-agent-skills/issues/new?template=contact.yml) 反馈。
<!-- RELATED:END -->

### 联系与免责

非官方社区整理，与 Google / OpenAI / ElevenLabs / MiniMax / 阿里等模型厂商无关。请勿上传未授权录音或提交真实 API Key；反馈请用 [GitHub Issue 联系表单](https://github.com/xianyu110/voice-agent-skills/issues/new?template=contact.yml)。

---

## 🇬🇧 English

12 installable Agent Skills for building production voice agents: full-duplex dialogue, task-oriented IVR, booking, dubbing, transcription, voice cloning consent, batch TTS, QA evaluation, realtime tool calling, audio preprocessing, avatar lipsync, and error recovery.

- **Install**: `npx skills add xianyu110/voice-agent-skills`
- **Verified model hub**: [278-model hub](https://xianyu110.github.io/tryallapi-hub/) · [voice model routing](references/models.md) · `https://tryallapi.com/v1`
- **Contact**: [GitHub Issue form](https://github.com/xianyu110/voice-agent-skills/issues/new?template=contact.yml) (no email, no API keys).
