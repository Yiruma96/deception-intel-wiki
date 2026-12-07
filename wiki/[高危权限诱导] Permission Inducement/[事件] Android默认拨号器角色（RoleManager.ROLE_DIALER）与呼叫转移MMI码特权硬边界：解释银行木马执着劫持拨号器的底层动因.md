---
title: "[事件] Android默认拨号器角色（RoleManager.ROLE_DIALER）与呼叫转移MMI码特权硬边界：解释银行木马执着劫持拨号器的底层动因"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-143A"
ui_self_check: "Android官方默认手机应用与Intent规范明确仅担任RoleManager.ROLE_DIALER（或系统拨号器）的应用才能通过ACTION_CALL直接拨打呼叫转移MMI码，其余应用一律降级为ACTION_DIAL，直接揭示银行木马强诱默认拨号器权限以拦截银行人工核验电话的底层根因。"
---

# [事件] Android默认拨号器角色（RoleManager.ROLE_DIALER）与呼叫转移MMI码特权硬边界：解释银行木马执着劫持拨号器的底层动因

## 0. §四.4 界面诱骗一句话自检
> Android官方默认手机应用与Intent规范明确仅担任RoleManager.ROLE_DIALER（或系统拨号器）的应用才能通过ACTION_CALL直接拨打呼叫转移MMI码，其余应用一律降级为ACTION_DIAL，直接揭示银行木马强诱默认拨号器权限以拦截银行人工核验电话的底层根因。

## 1. 事件摘要与核心载体
综合Android Developers官方《构建默认手机应用（RoleManager.ROLE_DIALER）》与《Intent API Reference（ACTION_CALL）》规范：应用须处理ACTION_DIAL并完整实现InCallService接管来电与通话中界面方可申请成为默认拨号器；更关键的是，Intent规范明确规定ACTION_CALL仅允许默认拨号器或系统拨号器直接拨打呼叫转移MMI控制码（如无条件转移代码），任何非默认应用尝试通过ACTION_CALL发起呼叫转移MMI码时都会被系统强降级为仅打开拨号盘的ACTION_DIAL。正因如此，现代Android银行木马与冒充公检法欺诈软件高度执着于诱导受害者在系统角色弹窗中将其设为“默认电话应用”，从而无感下发呼叫转移并隐藏真实银行风控回拨来电界面。

## 2. 端侧交互行为链（4 阶段）
1. 银行木马或冒充客服/反诈App以“开启高清防骚扰来电识别/拦截诈骗电话”为由，调用RoleManager拉起系统“设为默认电话应用”弹窗 → 2. 受害者勾选确认后，恶意应用获得RoleManager.ROLE_DIALER角色与InCallService全通话接管权 → 3. 恶意应用随即突破非默认应用限制，静默通过ACTION_CALL/TelecomManager.placeCall拨打呼叫转移MMI码，将银行人工风控回拨与语音验证码转接至攻击者号码，或在来电界面直接静音挂断反诈中心劝阻电话 → 4. 端侧防线应对非主流侧载应用申请ROLE_DIALER角色与随后发起MMI/USSD呼叫转移序列实施强联动阻断

## 3. 权威披露核心信号与界面诱骗机制
> Android明确限定仅默认或系统拨号器（ROLE_DIALER）可经ACTION_CALL直接拨打呼叫转移MMI码，成为银行木马强诱默认电话角色的核心动因。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应将侧载或低信誉应用声明InCallService及请求ROLE_DIALER列为高危金融欺诈特征；page-tagger与3B Agent需重点识别“来电防骚扰/反诈保护”等伪装话术配合系统默认拨号器弹窗的诱导场景。

## 5. 权威一手信源
- [构建默认手机应用 | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app?hl=zh-cn)
- [Intent | API reference - Android Developers](https://developer.android.com/reference/android/content/Intent)
