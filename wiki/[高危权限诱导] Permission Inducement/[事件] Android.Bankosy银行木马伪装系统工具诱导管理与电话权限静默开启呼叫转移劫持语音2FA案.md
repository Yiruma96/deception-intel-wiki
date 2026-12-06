---
title: "[事件] Android.Bankosy银行木马伪装系统工具诱导管理与电话权限静默开启呼叫转移劫持语音2FA案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "亚太与全球"
date: "2016-01"
hop: "Hop-87A"
ui_self_check: "受害者侧载伪装系统优化工具并批准电话拨打、短信与设备管理权限后，手机被静默开启无条件呼叫转移且来电设为静音，银行拨来的语音动态口令电话被直接转至黑客。"
---

# [事件] Android.Bankosy银行木马伪装系统工具诱导管理与电话权限静默开启呼叫转移劫持语音2FA案

## 0. §四.4 界面诱骗一句话自检
> 受害者侧载伪装系统优化工具并批准电话拨打、短信与设备管理权限后，手机被静默开启无条件呼叫转移且来电设为静音，银行拨来的语音动态口令电话被直接转至黑客。

## 1. 事件摘要与核心载体
赛门铁克披露针对银行语音呼叫双因素认证（Voice-based 2FA）的金融木马Android.Bankosy：针对部分银行为防短信拦截改用自动语音电话播报一次性密码（OTP）的机制，木马通过伪装应用诱骗用户授予电话控制、短信与管理员权限，随后将受害者手机设为全局静音并执行USSD指令开启呼叫转移，把银行核验语音来电无缝转接至攻击者号码。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼渠道分发伪装成系统更新或实用工具的安卓安装包诱骗目标侧载 → 2. 启动界面诱导用户批准拨打电话、拦截短信与设备管理器控制权限 → 3. 连接C2获取攻击者接听号码并将受害者终端切换至静音模式掩盖网络交互提示 → 4. 在后台静默拨打运营商USSD设置码开启呼叫转移将银行语音2FA验证码来电劫持至攻击端

## 3. 权威披露原话与界面诱骗信号
> Android.Bankosy is a financial Trojan designed to deceive voice call-based two-factor authorization systems by silencing the compromised device and enabling call forwarding so attackers can intercept OTPs transmitted via voice calls.

## 4. 3B Agent 端侧防御与检测要点
通过SG + HSDR严密监控并拦截非系统拨号应用在后台静默发起包含*21*或**21*前缀的USSD无条件呼叫转移指令及联动静音篡改。

## 5. 权威一手信源
- [Android.Bankosy Trojan Uses Call Forwarding to Steal Voice Call-Based 2FA Codes](https://www.securityweek.com/android-trojan-intercepts-voice-call-based-2fa-symantec/)
