---
name: appointment-booking
description: 语音预约、改期与日程确认：时间解析、冲突检测、确认回执与提醒。
---

# appointment-booking

> 语音预约、改期与日程确认：时间解析、冲突检测、确认回执与提醒。

## 何时触发

用户要做诊所/门店/政务/上门服务的电话预约时使用。

## 模型路由

- 首选：[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)、[gemini-3.8-flash-tts](https://xianyu110.github.io/tryallapi-hub/models/gemini-3.8-flash-tts.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 定义可预约时段、资源容量与节假日规则
2. 解析相对时间（「下周三下午」）并输出标准化 ISO 时间，歧义时主动复述确认
3. 调用排班系统做冲突检测，再生成语音确认与短信/日历回执
4. 用 `gemini-helium` 做工具调用编排，`gemini-3.8-flash-tts` 播报确认

## 验收清单

- [ ] 相对时间解析有歧义处理
- [ ] 资源冲突 Detection 有回退方案
- [ ] 确认回执含时间/地点/取消方式

## 边界与合规

- 任何预约落库前必须二次确认，避免误听造成实际占用
- 时区与营业时间需显式传入，不靠模型猜测

## 示例指令

```text
把「下周三下午两点，两人，做。」补全成标准预约单，指出歧义并给出确认话术。
```
