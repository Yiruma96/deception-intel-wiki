---
title: "[事件] Android默认拨号器USSD控制码免确认执行与浏览器、短信、二维码URI劫持攻击链分析"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2014-09"
hop: "Hop-130A"
ui_self_check: "当默认拨号器未对外部URI传入的USSD控制码做确认拦截时，恶意网页、短信链接或二维码即可借tel: URI诱发拨号器免弹窗直接执行USSD指令，造成SIM锁死、呼叫转移或数据抹除。"
---

# [事件] Android默认拨号器USSD控制码免确认执行与浏览器、短信、二维码URI劫持攻击链分析

## 0. §四.4 界面诱骗一句话自检
> 当默认拨号器未对外部URI传入的USSD控制码做确认拦截时，恶意网页、短信链接或二维码即可借tel: URI诱发拨号器免弹窗直接执行USSD指令，造成SIM锁死、呼叫转移或数据抹除。

## 1. 事件摘要与核心载体
Android取证与设备行为安全研究《Forensic Model to Classify Android Device Activities》系统拆解了Android默认拨号器（Default Dialer）处理非结构化补充业务数据（USSD）指令的经典零权限诱导链：浏览器、短信应用或二维码扫描器可通过标准URI将USSD控制码（如*#06#或运营商/厂商特权控制码）直接传递给默认拨号器，在存在缺陷的拨号器实现中系统不经用户二次确认即刻执行该USSD指令，使攻击者仅需诱导用户访问恶意HTML网页或扫描二维码即可远程触发锁死SIM卡、静默设置呼叫转移或抹除用户数据等高危后果。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者在钓鱼网页HTML、诱饵短信或线下二维码中嵌入包含特定USSD控制码的tel: URI → 2. 诱导Android受害者点击链接或扫码，由浏览器/扫码器自动拉起系统默认拨号器 → 3. 脆弱默认拨号器未对外部传入USSD指令执行用户显式确认拦截 → 4. 拨号器静默执行USSD控制码，触发呼叫转移劫持验证码语音、锁死SIM卡或敏感设备重置

## 3. 权威披露核心信号与界面诱骗机制
> 浏览器、短信与二维码扫描器可借URI向未加确认拦截的Android默认拨号器透传USSD控制码，诱发免弹窗执行呼叫转移或设备抹除。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR与系统拨号器应禁止任何外部URI自动提交执行含*或#的USSD/MMI控制码，强制要求用户手动核对并点击拨号键，同时严控第三方应用申请ROLE_DIALER默认拨号器角色。

## 5. 权威一手信源
- [Forensic Model to Classify Android Device Activities (Default Dialer USSD Analysis) - ResearchGate](https://www.researchgate.net/publication/265378629_Forensic_Model_to_Classify_Android_Device_Activities)
