---
title: "[事件] 滥用Google日历自动入程与Teams外部聊天冒充IT凭证钓鱼"
schema_version: "2.2"
hop: "Hop-36A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "欧美/全球企业"
date: "2026-06"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-36A"
  - "RealWorldCase"
---

# [事件] 滥用Google日历自动入程与Teams外部聊天冒充IT凭证钓鱼

## 1. 事件摘要与核心载体
Check Point 观测到 4 周内超 4,000 封滥用 Google Calendar 自动入程通知的钓鱼邀请波及约 300 个品牌；Unit 42 亦披露 UNC6692 等团伙于 2025 年底通过 Microsoft Teams 外部聊天直接冒充公司 IT 服务台联系员工，绕过邮件网关诱骗点击钓鱼链接或批准 MFA 推送。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者以“IT 支持”或熟人名义发起 Teams 外部聊天请求或发送日历自动入程邀请 → 2. 借协作与日程通知通道绕过传统邮件网关直接触达员工桌面 → 3. 在聊天中谎称账号异常催促批准 MFA 推送，或在日程附带高仿登录跳转链接 → 4. 窃取企业账号凭证与会话完成身份接管。

## 3. 权威披露原话与诱骗信号
> In December 2025, a threat group tracked by Mandiant as UNC6692 used MS Teams to impersonate IT helpdesk staff. The threat actors convinced targeted employees to accept a Microsoft Teams chat invitation from an account outside their organization.

## 4. 3B Agent 端侧防御与检测要点
企业在 Teams 中严格管控外部租户直连策略并高亮标注“外部人员”横幅；关闭日历对陌生发件人的自动入程展示，杜绝未经核实的外部 IT 支持请求。

## 5. 权威一手信源
- [Unit 42: Microsoft Teams IT Impersonation Phishing (UNC6692)](https://unit42.paloaltonetworks.com/microsoft-teams-phishing/)
- [Check Point Blog: Google Calendar Notifications Bypassing Email Security](https://blog.checkpoint.com/securing-user-and-access/google-calendar-notifications-bypassing-email-security-policies/)
