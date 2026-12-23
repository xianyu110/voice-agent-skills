---
name: tts-batch-production
description: 批量 TTS 生产：分片、并发、断点续跑、费用上限与字幕对齐。
---

# tts-batch-production

> 批量 TTS 生产：分片、并发、断点续跑、费用上限与字幕对齐。

## 何时触发

用户要把大量文本（课程、有声书、短视频口播）批量转成语音时使用。

## 模型路由

- 首选：[eleven_flash_v2_5](https://xianyu110.github.io/tryallapi-hub/models/eleven_flash_v2_5.html)、[gemini-3.8-flash-tts](https://xianyu110.github.io/tryallapi-hub/models/gemini-3.8-flash-tts.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 按标点与最大片段长度切分文本，生成带序号的任务清单
2. 根据成本/延迟在 `eleven_flash_v2_5`、`eleven_v4_turbo`、`gemini-3.8-flash-tts` 间路由
3. 并发提交并写断点文件（已完成片段 ID），设置调用次数与预算上限
4. 拼接音频并输出 SRT/VTT 字幕与时长校验报告

## 验收清单

- [ ] 有任务清单与断点续跑
- [ ] 有预算上限与失败重试
- [ ] 字幕与音频时长一致

## 边界与合规

- 批量任务先跑 3 条样本试听再放量
- 注意音频类模型专用端点与异步任务轮询，参见各模型实测专页

## 示例指令

```text
把 120 段课程文案批量生成配音，单段不超过 60 秒，最多 130 次调用，失败自动续跑。
```
