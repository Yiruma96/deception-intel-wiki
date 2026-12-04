---
title: "[事件] Tycoon 2FA与EvilProxy反向代理AiTM钓鱼套件规模化绕过传统MFA"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-40B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球企业"
date: "2026-03"
tactics: ["Credential Access", "Defense Evasion"]
tags:
  - "Hop-40B"
  - "RealWorldCase"
---

# [事件] Tycoon 2FA与EvilProxy反向代理AiTM钓鱼套件规模化绕过传统MFA

## 1. 事件摘要与核心载体
微软与 Okta 2025–2026 年披露，AiTM 反向代理钓鱼即服务（PhaaS）已成为企业云账号接管主力：Tycoon 2FA 一度占微软拦截钓鱼的 62%（单月超 3,000 万封、波及约 9.6 万受害者，2026 年 3 月遭全球执法联合摧毁），EvilProxy 亦持续仿冒企业应用实时截获会话 Cookie 绕过短信/推送 MFA。

## 2. 端侧交互行为链（4 阶段）
1. 投递冒充电子签或差旅审批的钓鱼邮件，经环境校验后跳转至带目标企业 Logo 的反代登录页 → 2. 反向代理实时透传用户输入的账密与一次性 MFA 验证码至真实云厂商 → 3. 同步截获云端签发的有效会话 Cookie/Token → 4. 异地重放 Cookie 绕过 MFA 直接接管邮箱实施 BEC 欺诈。

## 3. 权威披露原话与诱骗信号
> EvilProxy (O-TA-041) is a PhaaS toolkit that uses a reverse-proxy/adversary-in-the-middle (AitM) architecture to intercept victims' logins and session cookies in real time, allowing attackers to bypass multi-factor authentication (MFA) and hijack accounts.

## 4. 3B Agent 端侧防御与检测要点
彻底淘汰短信/普通推送 MFA，全面部署绑定域名的抗钓鱼认证（FIDO2 / Passkeys）与会话令牌绑定（Token Protection），令反向代理无法中继有效凭证。

## 5. 权威一手信源
- [Microsoft Security Blog: Inside Tycoon2FA AiTM Phishing Kit](https://www.microsoft.com/en-us/security/blog/2026/03/04/inside-tycoon2fa-how-a-leading-aitm-phishing-kit-operated-at-scale/)
- [Okta Threat Intelligence: EvilProxy Phishing Campaign](https://www.okta.com/blog/threat-intelligence/evil-proxy-phishing-campaign/)
