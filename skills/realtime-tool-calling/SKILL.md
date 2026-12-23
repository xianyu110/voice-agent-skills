---
name: realtime-tool-calling
description: 实时语音中的工具调用与状态机：边说边查、异步工具与结果播报。
---

# realtime-tool-calling

> 实时语音中的工具调用与状态机：边说边查、异步工具与结果播报。

## 何时触发

用户要在语音对话中查订单、查库存、调日历或下单时使用。

## 模型路由

- 首选：[qwen3.8-omni-flash-realtime](https://xianyu110.github.io/tryallapi-hub/models/qwen3.8-omni-flash-realtime.html)、[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 列出工具白名单、参数 Schema 与幂等键，禁止模型自由拼接接口
2. 区分「立即播报」与「后台异步」工具，设计等待话术与进度提示
3. 用 `qwen3.8-omni-flash-realtime` 做实时对话编排，`gemini-helium` 做复杂工具规划
4. 每次工具调用记录入参与回执，便于失败重放

## 验收清单

- [ ] 工具 Schema 与白名单明确
- [ ] 等待/失败有话术
- [ ] 调用日志可重放

## 边界与合规

- 写操作必须二次确认并校验幂等键
- 工具超时不能静默重试造成重复下单

## 示例指令

```text
设计一个语音订餐助手的工具清单与「查库存→确认→下单」状态机。
```
