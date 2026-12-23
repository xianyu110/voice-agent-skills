---
name: voice-qa-evaluation
description: 语音 Agent 质检与评分：转写、意图正确性、工具调用与体验维度。
---

# voice-qa-evaluation

> 语音 Agent 质检与评分：转写、意图正确性、工具调用与体验维度。

## 何时触发

用户要对客服/语音机器人做抽样质检或上线前回归测试时使用。

## 模型路由

- 首选：[scribe_v3](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html)、[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 构建测试集：正常、口音、背景噪声、打断、超时、拒答等场景
2. 用 `scribe_v3` 统一转写，再按 rubric 逐项打分（意图、槽位、工具、语气、合规）
3. 用 `gemini-helium` 汇总失败案例与回归优先级，输出可复现的评测表
4. 每次改提示词后重跑同一测试集，对比通过率变化

## 验收清单

- [ ] 测试集覆盖 ≥6 类边界场景
- [ ] 评分有明确 rubric 与证据
- [ ] 输出失败样本与回归清单

## 边界与合规

- 公开榜单分数不等于业务通过率，必须以自有真实语料为准
- 人工复核高风险失败样本

## 示例指令

```text
为机票改签语音助手设计 30 条回归测试用例与打分表。
```
