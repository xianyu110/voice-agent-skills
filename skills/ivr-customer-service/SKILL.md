---
name: ivr-customer-service
description: 搭建任务型电话客服 IVR：意图识别、退款/改签闭环、人工转接与多语言承接。
---

# ivr-customer-service

> 搭建任务型电话客服 IVR：意图识别、退款/改签闭环、人工转接与多语言承接。

## 何时触发

用户要做电话助手、智能客服、呼叫中心改造时使用。

## 模型路由

- 首选：[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)、[eleven_v4_turbo](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 列出高频意图与可自动闭环的任务清单（查询、退款、改签、信息核对）
2. 为每个任务定义必填槽位、校验规则与不可自动执行的高风险动作
3. 文本与工具编排用 `gemini-helium`，语音输出按语言选 `eleven_v4_turbo` / `speech-2.8-hd`
4. 设计转人工触发条件与对话摘要传递格式

## 验收清单

- [ ] 意图与槽位表完整
- [ ] 高风险动作有二次确认
- [ ] 转人工时附带结构化摘要

## 边界与合规

- 退款、改签、身份核验等动作必须接入真实业务系统校验，禁止仅凭语音口头承诺
- 单任务通过率需在真实语料上抽样评估，不直接套用公开 benchmark 数字

## 示例指令

```text
为机票改签电话助手设计意图表、槽位校验和转人工条件，输出中文与英文两套话术。
```
