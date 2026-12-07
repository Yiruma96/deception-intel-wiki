# [事件] Android官方RoleManager角色接管接口：ROLE_DIALER与ROLE_SMS高危默认角色系统审批边界

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：Android官方RoleManager API参考定义了系统默认角色（ROLE_DIALER默认拨号器、ROLE_SMS默认短信、ROLE_CALL_SCREENING来电筛选、ROLE_ASSISTANT默认助手）的排他性审批接口，直接对应在野木马以“骚扰拦截/防诈骗来电显示”话术诱导替换系统默认拨号器与短信应用的A7/A4高危劫持链。

## 1. 机制与诱骗面综述

依据Android Developers官方《RoleManager》API规范：Android将通话、短信、来电筛选与语音助手等核心系统能力收拢为排他性默认角色，第三方应用需通过`RoleManager.createRequestRoleIntent()`向用户申请接管`ROLE_DIALER`（默认电话应用）、`ROLE_SMS`（默认短信应用）、`ROLE_CALL_SCREENING`（来电筛选）或`ROLE_ASSISTANT`（默认数字助手）。一旦用户被诱导确认将恶意App设为默认拨号器或默认短信应用，系统即自动授予其通话记录、来去电拦截/改拨、完整短信收发与静默删除等一揽子最高危通信权限——在野FluBot、TeaBot与银行窃密木马高频伪装为“快递查询”“防骚扰来电识别”“免费网络电话”，用“设为默认电话/短信应用即可自动过滤诈骗电话与垃圾短信”的反向话术骗取`RoleManager`一键放行。

## 2. 端侧四阶段交互链

1. 恶意App伪装为“反诈来电卫士”或“快递语音通知助手”，首次启动即展示“开启防骚扰保护需激活智能识别引擎”引导卡片 → 2. 点击“立即开启”后，应用调用`RoleManager.createRequestRoleIntent(ROLE_DIALER)`或`ROLE_SMS`拉起系统默认应用切换对话框 → 3. 恶意应用配合顶部气泡或前期话术提示“在弹窗中选中本应用并点击设为默认即可拦截诈骗” → 4. 接管默认拨号/短信角色后，木马静默拦截银行风控回访电话、隐藏扣款与OTP短信通知，甚至将受害者拨打的官方客服热线暗中转接至诈骗团伙

## 3. 核心要点提炼

> `RoleManager`的`ROLE_DIALER`与`ROLE_SMS`审批是打包获取通信最高控制权的“超级开关”，任何非核心通讯工具以“快递/防骚扰/抽奖通知”为名索要默认拨号或短信角色均属高危A7诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应严密监控新装非系统/非知名通讯类App发起`ROLE_DIALER`与`ROLE_SMS`角色切换请求，在系统角色审批框弹出前叠加风险核验；page-tagger与3B Agent需精准识别“设为默认电话/短信以开启防骚扰、查快递”的社工话术并直接阻断诱导链。

## 5. 一手验证来源

- [RoleManager | API reference - Android Developers](https://developer.android.com/reference/android/app/role/RoleManager)
