---
title: "[事件] Tycoon 2FA高仿Microsoft 365登录页结合CAPTCHA过滤实时窃取Cookie"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-48B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/近10万机构"
date: "2026-03"
ui_self_check: "受害者在仿 Azure AD 登录页，被 CAPTCHA 验证诱导输入账密及 MFA，遭实时反代截获会话 Cookie。"
tags:
  - "Hop-48B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Tycoon 2FA高仿Microsoft 365登录页结合CAPTCHA过滤实时窃取Cookie

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿 Azure AD 登录页，被 CAPTCHA 验证诱导输入账密及 MFA，遭实时反代截获会话 Cookie。

## 1. 事件摘要与核心载体
Proofpoint 与微软披露最活跃 AiTM 套件 Tycoon 2FA（2026 年 2 月单月拦截超 300 万封、波及近 10 万机构，3 月遭查封 330 域名），先用 CAPTCHA 过滤爬虫再呈现像素级高仿 M365 登录框窃取令牌。

## 2. 端侧交互行为链（4 阶段）
1. 点击邮件链接或 QR 码 → 2. 经高仿 CAPTCHA 过滤安全分析 → 3. 进入反向代理高仿 M365 登录框输入账密与 MFA → 4. 实时截获活跃会话 Cookie 接管邮箱。

## 3. 权威披露原话与界面诱骗信号
> Tycoon 2FA is one of the most popular phishing-as-a-service (PhaaS) platforms currently used by threat actors

## 4. 3B Agent 端侧防御与检测要点
全面部署绑定域名的 FIDO2/Passkeys 抗钓鱼认证，使反向代理无法中继有效登录会话。

## 5. 权威一手信源
- [Proofpoint: Disruption Targets Tycoon 2FA AiTM PhaaS](https://www.proofpoint.com/us/blog/threat-insight/disruption-targets-tycoon-2fa-popular-aitm-phaas)
