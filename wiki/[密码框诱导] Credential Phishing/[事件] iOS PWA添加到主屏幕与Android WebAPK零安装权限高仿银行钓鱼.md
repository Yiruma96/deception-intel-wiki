---
title: "[事件] iOS PWA添加到主屏幕与Android WebAPK零安装权限高仿银行钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-42A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "捷克/匈牙利/格鲁吉亚"
date: "2024-11"
tactics: ["Initial Access", "Defense Evasion"]
tags:
  - "Hop-42A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] iOS PWA添加到主屏幕与Android WebAPK零安装权限高仿银行钓鱼

## 1. 事件摘要与核心载体
ESET 2024 下半年威胁报告披露，针对捷克、匈牙利（OTP Bank）与格鲁吉亚银行客户的新型跨端钓鱼滥用 iOS PWA（添加到主屏幕）与 Android WebAPK，无需开启“允许未知来源安装”即可在桌面生成与正版无异的独立银行图标，诱导输入网银凭证回传。

## 2. 端侧交互行为链（4 阶段）
1. 经短信或语音社工向受害者发送高仿银行升级钓鱼链接 → 2. 在 iOS 端引导点击“添加到主屏幕”生成 PWA，在 Android 端静默安装 WebAPK → 3. 用户点击桌面高仿独立银行图标打开全屏无地址栏钓鱼界面 → 4. 输入网银账密与验证码实时回传盗刷。

## 3. 权威披露原话与诱骗信号
> Since neither PWAs nor WebAPKs require users to grant explicit permissions to install apps from unknown sources, mobile users may end up unwittingly installing malicious apps that steal banking credentials.

## 4. 3B Agent 端侧防御与检测要点
手机银行应用务必仅从官方应用商店安装，绝不通过浏览器“添加到主屏幕”安装银行快捷图标；端侧监控无地址栏全屏 PWA 仿冒主流银行登录页。

## 5. 权威一手信源
- [ESET Research: Threat Report H2 2024 (PWA/WebAPK)](https://www.welivesecurity.com/en/eset-research/eset-threat-report-h2-2024/)
- [ESET: PWA Phishing on Android and iOS](https://www.welivesecurity.com/en/videos/pwa-phishing-on-android-and-ios-week-in-security-with-tony-anscombe/)
