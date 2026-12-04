---
title: "[事件] Storm-2372滥用微软365设备代码流Device Code Phishing定向接管政企账号"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/多国政企"
date: "2025-02"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Storm-2372滥用微软365设备代码流Device Code Phishing定向接管政企账号

## 1. 事件摘要与核心载体
微软 2025 年 2 月及 2026 年 4 月连续披露 Storm-2372 滥用 Microsoft Entra ID 设备代码授权流，伪装 WhatsApp、Signal 或 Teams 会议邀请诱导受害者在微软真实官方登录页输入 8 位设备代码，从而合法获取访问与刷新令牌绕过 MFA 接管账号。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者向 Entra ID 申请 15 分钟有效的合法设备登录代码 → 2. 经伪装即时通讯或会议邀请诱骗目标访问真实微软设备登录页输入该代码 → 3. 受害者在官方页面完成完整登录与 MFA 验证，攻击者后台自动轮询换取令牌 → 4. 接管云邮箱与 Teams 并向企业内部高权目标二次钓鱼。

## 3. 权威披露原话与诱骗信号
> Our ongoing investigation indicates that this campaign has been active since August 2024 with the actor creating lures that resemble messaging app experiences including WhatsApp, Signal, and Microsoft Teams.

## 4. 3B Agent 端侧防御与检测要点
企业在 Entra ID 条件访问策略中默认全局禁用非必要设备代码认证流（Device Code Flow），仅对受管无屏硬件设备按需放行。

## 5. 权威一手信源
- [Microsoft Security Blog: Storm-2372 Device Code Phishing](https://www.microsoft.com/en-us/security/blog/2025/02/13/storm-2372-conducts-device-code-phishing-campaign/)
- [Microsoft Security Blog: AI-Enabled Device Code Phishing (Apr 2026)](https://www.microsoft.com/en-us/security/blog/2026/04/06/ai-enabled-device-code-phishing-campaign-april-2026/)
