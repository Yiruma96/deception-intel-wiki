---
title: "[事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "亚太/全球"
date: "2016-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装Chrome图标的应用引导界面中被诱导进入系统设置授予使用情况访问权限，随后在目标网银前台被钓鱼覆盖层诱导输入账密并遭呼叫转移劫持语音2FA。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：亚太/全球 ｜ **时间**：`2016-06`
- **核心摘要**：Bankosy银行木马伪装成Chrome等系统图标诱导用户进入设置授予使用情况访问等权限，以此识别前台金融应用并注入钓鱼覆盖层，同时静音锁屏并启用呼叫转移拦截银行语音二次验证码。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装成常见浏览器或系统工具图标诱骗安装并跳转系统设置页 → 2. 借社工界面诱授使用情况访问与通话权限以探测前台应用 → 3. 在目标银行应用前台注入伪造登录覆盖层窃取账户凭据 → 4. 锁屏静音并启用无条件呼叫转移，劫持银行语音二次验证码

## 3. 一手通报与诱骗话术原话

> As we have discussed in our previous blogs, the ability to determine what app is currently running in the foreground is central for mobile banking malware to create overlay "injections" to phish the current running application.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应严格审计应用引导跳转至使用情况访问设置页的欺骗行为，并对后台静默发起呼叫转移及异常静音锁屏操作进行阻断告警。

## 5. 一手核验信源

1. [Android malware finds new ways to derive current running tasks - Broadcom (Symantec)](https://community.broadcom.com/viewdocument/android-malware-finds-new-ways-to-d?CommunityKey=1ecf5f55-9545-44d6-b0f4-4e4a7f5f5e68&tab=librarydocuments)
2. [Android Trojan Intercepts Voice Call-Based 2FA: Symantec - SecurityWeek](https://www.securityweek.com/android-trojan-intercepts-voice-call-based-2fa-symantec/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202501_BankBot_Sberbank_RussianBank_DeviceAdmin_WebView_9d767c41|Android 2025-01 BankBot 仿俄罗斯联邦储蓄银行 Сбербанк（24 权限设备管理员 + WebView 凭据注入实样）]]（`9d767c415993` · `Android` · 本地实样已落盘）
