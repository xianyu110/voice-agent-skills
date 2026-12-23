---
name: voice-cloning-consent
description: 音色设计与克隆的授权流程、声音授权书要点与合规检查。
---

# voice-cloning-consent

> 音色设计与克隆的授权流程、声音授权书要点与合规检查。

## 何时触发

用户要定制品牌音色、克隆真人声音或批量生成角色音色时使用。

## 模型路由

- 首选：[MiniMax-Voice-Design](https://xianyu110.github.io/tryallapi-hub/models/MiniMax-Voice-Design.html)、[speech-2.8-hd](https://xianyu110.github.io/tryallapi-hub/models/speech-2.8-hd.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 确认声音来源是否本人授权，记录授权范围、用途与有效期
2. 用 `MiniMax-Voice-Design` 设计原创品牌音色，避免直接模仿特定真人
3. 用 `speech-2.8-hd` 做小样本试听，记录音色 ID、参数与版本号
4. 产出授权留痕清单与下架/停用流程

## 验收清单

- [ ] 有授权范围与有效期记录
- [ ] 音色参数与版本号已归档
- [ ] 有停用与删除流程

## 边界与合规

- 禁止未经授权克隆他人声音用于营销、诈骗或误导性内容
- 生成内容需按平台要求标注 AI 合成

## 示例指令

```text
为播客设计 3 个原创品牌音色，并列出声音授权书必须包含的条款。
```
