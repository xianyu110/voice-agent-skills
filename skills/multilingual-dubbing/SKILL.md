---
name: multilingual-dubbing
description: 多语言配音与口播本地化：语气一致、语速对齐、术语表与时长控制。
---

# multilingual-dubbing

> 多语言配音与口播本地化：语气一致、语速对齐、术语表与时长控制。

## 何时触发

用户要把课程/广告/短视频配音成多语种时使用。

## 模型路由

- 首选：[eleven_v4_turbo](https://xianyu110.github.io/tryallapi-hub/models/eleven_v4_turbo.html)、[speech-2.8-hd](https://xianyu110.github.io/tryallapi-hub/models/speech-2.8-hd.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 先做文本本地化与术语表，保留品牌名、数字与专有名词
2. 按目标时长估算字数与语速，控制每语种片段长度
3. 用 `eleven_v4_turbo` 生成主语种，`speech-2.8-hd` / `speech-2.8-turbo` 做批量备选
4. 抽样核对音色一致性、重音与静音段，再批量导出

## 验收清单

- [ ] 有术语表与长度估算
- [ ] 有音色一致性抽检
- [ ] 输出分片与对齐清单

## 边界与合规

- 跨语种音色克隆需取得声音权利人授权
- 广告/医疗/金融类口播需人工复核合规表述

## 示例指令

```text
把这条 45 秒中文产品口播转成英文、日文、西班牙文三版配音脚本，给出时长与术语表。
```
