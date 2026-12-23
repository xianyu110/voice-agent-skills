---
name: full-duplex-dialogue
description: 设计并评测全双工语音对话：区分用户附和与真实打断、并行处理音频与画面输入。
---

# full-duplex-dialogue

> 设计并评测全双工语音对话：区分用户附和与真实打断、并行处理音频与画面输入。

## 何时触发

用户要做实时语音助手、边看边说、打断检测或对话状态机设计时使用。

## 模型路由

- 首选：[qwen3.8-omni-flash-realtime](https://xianyu110.github.io/tryallapi-hub/models/qwen3.8-omni-flash-realtime.html)、[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 明确交互形态：轮流发言还是全双工；列出必须并行处理的输入流（语音/摄像头/屏幕）
2. 定义「附和 / 真实打断」判别信号与静默超时阈值，避免频繁误打断
3. 用 `qwen3.8-omni-flash-realtime` 做实时编排，文本侧用 `gemini-helium` 生成状态机与兜底话术
4. 设计语气、停顿、回退与断线重连策略，输出可测试的状态转换表

## 验收清单

- [ ] 有状态机图或状态转换表
- [ ] 定义了附和/打断判定规则
- [ ] 有静默、超时与断线兜底

## 边界与合规

- 全双工连接未断开时可能持续计费，长会话需设置最大时长与空闲断开
- 未上架的 Gemini Live Duplex 1 / Live 1 目前无法在 TryAllAPI 直接调用，仅可作为设计参考，不要写成已接入
- 涉及录音需事先取得对方同意

## 示例指令

```text
帮我设计一个能区分「嗯嗯」和「等一下，改时间」的语音客服状态机，并给出超时和断线兜底话术。
```
