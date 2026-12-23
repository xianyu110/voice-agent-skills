---
name: voice-avatar-lipsync
description: 数字人口播与口型同步：先出语音再驱动视频，保留字幕与分镜。
---

# voice-avatar-lipsync

> 数字人口播与口型同步：先出语音再驱动视频，保留字幕与分镜。

## 何时触发

用户要做数字人讲解、带货口播或课程视频时使用。

## 模型路由

- 首选：[eleven_v4_turbo](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html)、[happywan](https://xianyu110.github.io/tryallapi-hub/models/happywan.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 先定稿文案并生成配音（TTS 或真人录音），锁定最终时长
2. 按语句把音频与镜头/字幕对齐，输出分镜表（时间码 | 画面 | 口播 | 字幕）
3. 视频侧可用 `happywan` 或 `doubao-seedance-2-6-261215` 生成素材，再与口播合成
4. 抽检口型、字幕与音画同步，导出平台规格

## 验收清单

- [ ] 音频先于视频定稿
- [ ] 分镜表含时间码
- [ ] 音画同步抽检通过

## 边界与合规

- 视频模型为异步任务，需先提交再轮询状态
- 数字人形象与声音需有肖像权/声音权授权

## 示例指令

```text
为 60 秒新品讲解生成配音、分镜表与口型同步导出清单。
```
