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

### 联系与免责

非官方社区整理，与 Google / OpenAI / ElevenLabs / MiniMax / 阿里等模型厂商无关。请勿上传未授权录音或提交真实 API Key；反馈请用 [GitHub Issue 联系表单](https://github.com/xianyu110/voice-agent-skills/issues/new?template=contact.yml)。

---

## 🇬🇧 English

12 installable Agent Skills for building production voice agents: full-duplex dialogue, task-oriented IVR, booking, dubbing, transcription, voice cloning consent, batch TTS, QA evaluation, realtime tool calling, audio preprocessing, avatar lipsync, and error recovery.

- **Install**: `npx skills add xianyu110/voice-agent-skills`
- **Verified model hub**: [278-model hub](https://xianyu110.github.io/tryallapi-hub/) · [voice model routing](references/models.md) · `https://tryallapi.com/v1`
- **Contact**: [GitHub Issue form](https://github.com/xianyu110/voice-agent-skills/issues/new?template=contact.yml) (no email, no API keys).
