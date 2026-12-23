---
name: meeting-transcription
description: 会议转写、说话人分离与纪要生成：逐字稿、决议、待办与证据定位。
---

# meeting-transcription

> 会议转写、说话人分离与纪要生成：逐字稿、决议、待办与证据定位。

## 何时触发

用户要转写会议/访谈/庭审录音并产出结构化纪要时使用。

## 模型路由

- 首选：[scribe_v3](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html)、[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 按模型支持时长切分音频，保留时间码与重叠语音标记
2. 用 `scribe_v3` 转写（长音频/低成本可用 `scribe_v2`），核对专有名词与数字
3. 用 `gemini-helium` 汇总决议、待办、负责人与截止时间，并回链时间码
4. 输出「逐字稿 + 一页纸纪要 + 待办表」三件套

## 验收清单

- [ ] 逐字稿带时间码
- [ ] 待办含负责人与截止时间
- [ ] 关键结论可回溯原文

## 边界与合规

- 涉及商业秘密或个人信息的录音需获得授权并脱敏存储
- 转写结果必须人工校对关键数字与人名后再对外发布

## 示例指令

```text
把这份 90 分钟会议录音整理成逐字稿、决议清单和带时间码的待办表。
```
