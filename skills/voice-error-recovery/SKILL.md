---
name: voice-error-recovery
description: 语音链路容错：网络抖动、转写失败、超时与成本控制。
---

# voice-error-recovery

> 语音链路容错：网络抖动、转写失败、超时与成本控制。

## 何时触发

用户要把语音 Agent 上线到生产环境、需要兜底策略时使用。

## 模型路由

- 首选：[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)、[scribe_v3](https://xianyu110.github.io/tryallapi-hub/models/scribe_v3.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 枚举故障点：麦克风权限、断网、转写超时、TTS 失败、工具异常
2. 为每类故障定义用户可感知话术、重试次数与指数退避策略
3. 设置单会话最大时长、最大调用次数与费用熔断阈值
4. 记录结构化日志（会话 ID / 模型 / 延迟 / 费用 / 失败码），便于回放

## 验收清单

- [ ] 故障清单覆盖 ≥5 类
- [ ] 重试与熔断参数明确
- [ ] 日志可回放

## 边界与合规

- 全双工连接空闲也可能计费，务必配空闲断开
- 熔断后应转人工或文本通道，不要无限重试

## 示例指令

```text
给语音客服设计断网 3 秒、转写超时、TTS 失败三类故障的兜底话术与重试策略。
```
