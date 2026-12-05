---
title: "[事件] 新加坡SPF 2026半年报假冒政府与Singpass登录页激增123%"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "新加坡"
date: "2026-08"
ui_self_check: "受害者在仿冒政府/Singpass 登录页，被“账户异常核验”话术诱导提交 Singpass 凭证与数字令牌 OTP。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 新加坡SPF 2026半年报假冒政府与Singpass登录页激增123%

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒政府/Singpass 登录页，被“账户异常核验”话术诱导提交 Singpass 凭证与数字令牌 OTP。

## 1. 事件摘要与核心载体
新加坡警察部队（SPF）2026 年中报告披露假冒政府案件激增 123.6% 至 3,363 起，SATIS 月均关停超 2 万个恶意网站，其中高仿 `.gov.sg` 与 Singpass 门户诱骗提交数字令牌与凭证，促使 GovTech 推广通行密钥防钓鱼。

## 2. 端侧交互行为链（4 阶段）
1. 接收冒充政府部门的异常通知链接 → 2. 进入高仿 `.gov.sg` / Singpass 门户 → 3. 输入个人身份凭证与数字令牌 OTP → 4. 攻击者接管数字身份并盗转银行资金。

## 3. 权威披露原话与界面诱骗信号
> GovTech Singapore has introduced passkeys to combat phishing scams.

## 4. 3B Agent 端侧防御与检测要点
政府数字身份认证全面迁移至域名绑定的 Passkeys 通行密钥，端侧拦截非 `.gov.sg` 域名的 Singpass 登录表单。

## 5. 权威一手信源
- [Singapore Police Force: Mid-Year Scam & Cybercrime Brief 2026 (PDF)](https://www.police.gov.sg/docs/spf/SPF/Media-Room/Statistics/Mid-Year-Scam-and-Cybercrime-Brief-2026/Mid-Year-Scam-and-Cybercrime-Brief-2026.pdf)
