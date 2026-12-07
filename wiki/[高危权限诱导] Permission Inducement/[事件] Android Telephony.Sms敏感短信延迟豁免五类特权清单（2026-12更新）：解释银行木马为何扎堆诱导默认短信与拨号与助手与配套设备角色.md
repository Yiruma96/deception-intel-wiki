---
title: "[事件] Android Telephony.Sms敏感短信延迟豁免五类特权清单（2026-12更新）：解释银行木马为何扎堆诱导默认短信与拨号与助手与配套设备角色"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-149A"
ui_self_check: "2026年12月4日更新的Android Telephony.Sms API规范明确仅有五类应用在持READ_SMS时豁免OTP短信读取延迟（默认短信、默认语音助手、默认拨号器、运营商App与配套设备伴侣App），精准揭示银行木马多路径绕过OTP延迟防护的底层角色诱骗地图。"
---

# [事件] Android Telephony.Sms敏感短信延迟豁免五类特权清单（2026-12更新）：解释银行木马为何扎堆诱导默认短信与拨号与助手与配套设备角色

## 0. §四.4 界面诱骗一句话自检
> 2026年12月4日更新的Android Telephony.Sms API规范明确仅有五类应用在持READ_SMS时豁免OTP短信读取延迟（默认短信、默认语音助手、默认拨号器、运营商App与配套设备伴侣App），精准揭示银行木马多路径绕过OTP延迟防护的底层角色诱骗地图。

## 1. 事件摘要与核心载体
综合Android Developers于2026年12月4日更新的《Telephony.Sms API Reference》与《SmsManager API Reference》：现代Android针对含动态验证码（OTP）的敏感短信引入了延迟投递防护，阻断普通窃密软件瞬时截获短信；但官方文档明确列出了五类豁免该延迟、可在收信瞬间立即读取短信的特权应用——默认短信应用（ROLE_SMS）、默认语音助手（ROLE_ASSISTANT）、默认拨号器（ROLE_DIALER）、运营商应用以及已配对的配套设备伴侣应用（Connected device companion apps）。这一官方豁免清单直接解释了为何新一代Android银行木马在默认短信权限受阻后，迅速转向诱导受害者将其设为默认拨号器、默认数字助手或蓝牙配套伴侣App。

## 2. 端侧交互行为链（4 阶段）
1. 银行木马仅申请常规READ_SMS在高版本Android上遭遇敏感OTP短信延迟投递与Play商店强审核 → 2. 攻击者对照Telephony.Sms官方五类豁免边界，改以“防骚扰拨号/智能语音助手/蓝牙手环伴侣”等低防备话术诱导受害者在系统角色弹窗中授予ROLE_DIALER、ROLE_ASSISTANT或CompanionDevice关联 → 3. 获得豁免角色后，恶意应用即可在银行短信OTP抵达瞬间零延迟读取，并配合SmsManager静默群发短信扩散或转发C2 → 4. 端侧SG与HSDR需将这五类角色权限统一纳入“SMS OTP零延迟豁免高危面”实施协同监控

## 3. 权威披露核心信号与界面诱骗机制
> Android 2026年12月Telephony.Sms规范明确仅默认短信、默认助手、默认拨号器、运营商及配套伴侣五类应用豁免OTP短信延迟，勾勒出银行木马角色诱骗全景图。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应将侧载应用请求ROLE_SMS、ROLE_DIALER、ROLE_ASSISTANT或CompanionDevice叠加READ_SMS统一标记为高危OTP瞬时窃取组合并实施强拦截。

## 5. 权威一手信源
- [Telephony.Sms | API reference - Android Developers](https://developer.android.com/reference/android/provider/Telephony.Sms)
- [SmsManager | API reference - Android Developers](https://developer.android.com/reference/android/telephony/SmsManager)
