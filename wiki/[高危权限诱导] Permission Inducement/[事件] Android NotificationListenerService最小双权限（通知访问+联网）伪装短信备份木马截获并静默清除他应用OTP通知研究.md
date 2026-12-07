---
title: "[事件] Android NotificationListenerService最小双权限（通知访问+联网）伪装短信备份木马截获并静默清除他应用OTP通知研究"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2016-05"
hop: "Hop-129A"
ui_self_check: "伪装“短信备份”的恶意应用仅需“通知访问权（Notification Access）”与“网络权限（INTERNET）”两项低戒心权限，即可跨应用实时窃取全部通知内容并在展示前静默篡改或删除OTP验证码通知。"
---

# [事件] Android NotificationListenerService最小双权限（通知访问+联网）伪装短信备份木马截获并静默清除他应用OTP通知研究

## 0. §四.4 界面诱骗一句话自检
> 伪装“短信备份”的恶意应用仅需“通知访问权（Notification Access）”与“网络权限（INTERNET）”两项低戒心权限，即可跨应用实时窃取全部通知内容并在展示前静默篡改或删除OTP验证码通知。

## 1. 事件摘要与核心载体
专项安全研究《An Android-based Trojan Spyware to Study the NotificationListener Service Vulnerability》实证了Android通知监听服务（NotificationListenerService）作为“极简权限窃密通道”的高危诱骗价值：伪装为常规“SMS Backup（短信备份）”的木马完全无需申请高敏的READ_SMS或READ_CONTACTS权限，只需诱导用户开启“通知访问权限（Notification Access）”并配合基础INTERNET权限，即可监听系统内所有其他第三方应用（含银行、即时通讯与身份验证器）发出的通知，不仅能实时外传敏感消息与验证码，还能在通知呈现给受害者之前主动篡改或静默清除（cancelNotification），彻底抹除异常交易提醒痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用伪装“短信备份/消息管理”工具上架或分发，刻意避免申请READ_SMS等高敏权限以降低用户与商店审查警惕 → 2. 弹窗引导用户前往系统设置打开“通知使用权（Notification Access）”开关 → 3. 后台实时监听银行、支付与通讯软件推送的全部通知报文并经INTERNET静默回传攻击者 → 4. 在受害者察觉前调用通知清除接口删除盗刷验证码或风险预警通知

## 3. 权威披露核心信号与界面诱骗机制
> 仅凭通知访问与基础联网双权限，伪装短信备份木马即可绕开READ_SMS审查窃取全机他应用通知并在展示前静默删除交易提醒。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需对持NotificationListenerService且高频读取并立即取消银行/支付/短信类通知的应用触发高危告警，page-tagger应在“通知使用权”设置页前置提示截码风险。

## 5. 权威一手信源
- [An Android-based Trojan Spyware to Study the NotificationListener Service Vulnerability - ResearchGate](https://www.researchgate.net/publication/303028540_An_Android-based_Trojan_Spyware_to_Study_the_NotificationListener_Service_Vulnerability)
