---
name: audio-preprocessing
description: 音频预处理流水线：降噪、切分、响度归一与格式转换。
---

# audio-preprocessing

> 音频预处理流水线：降噪、切分、响度归一与格式转换。

## 何时触发

用户拿到杂乱录音、需要准备转写或 TTS 输入素材时使用。

## 模型路由

- 首选：[scribe_v3](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 用 ffprobe 检查采样率、声道、时长与编码，先备份原始文件
2. 按静音检测切分长音频，去除首尾静音，必要时做降噪与响度归一
3. 统一转成目标格式（如 16kHz 单声道 WAV / MP3），记录切分映射表
4. 把分片交给 `scribe_v3` 或 TTS 流水线，并保留时间码偏移

## 验收清单

- [ ] 原始文件未覆盖
- [ ] 有分片与时间码偏移表
- [ ] 格式与响度符合目标要求

## 边界与合规

- 不要用有损转码反复覆盖原文件
- 切分后需抽听边界，避免切断关键词

## 示例指令

```text
把一段 2 小时、带背景噪声的门店录音切分成 5 分钟片段并输出时间码映射表。
```
