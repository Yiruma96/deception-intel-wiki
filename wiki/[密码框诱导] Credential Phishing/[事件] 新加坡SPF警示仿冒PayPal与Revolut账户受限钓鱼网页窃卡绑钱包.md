---
title: "[事件] 新加坡SPF警示仿冒PayPal与Revolut账户受限钓鱼网页窃卡绑钱包"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "新加坡"
date: "2026-02"
ui_self_check: "受害者在仿冒支付或结算网页，被“账户受限/交易核验”话术诱导提交卡号与 OTP/数字令牌。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 新加坡SPF警示仿冒PayPal与Revolut账户受限钓鱼网页窃卡绑钱包

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒支付或结算网页，被“账户受限/交易核验”话术诱导提交卡号与 OTP/数字令牌。

## 1. 事件摘要与核心载体
新加坡警察部队 2025 年报录得 6,264 起钓鱼案，高频手法为冒充支付/结算平台发送账户受限链接，在仿冒网页套取持卡人卡号与 OTP/数字令牌后直接绑定至攻击者 Revolut 等移动钱包盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 收到“账户受限/异常交易核验”通知 → 2. 点击进入高仿支付平台验证网页 → 3. 提交银行卡号、有效期与 OTP/数字令牌 → 4. 卡片被恶意绑定至第三方移动钱包盗刷。

## 3. 权威披露原话与界面诱骗信号
> the victims unknowingly submitted their card details and authentication codes (via OTP/digital token) to the scammers

## 4. 3B Agent 端侧防御与检测要点
银行发送的绑卡 OTP 短信务必核对用途是否为本人操作，端侧拦截高仿支付受限页采集 OTP。

## 5. 权威一手信源
- [Singapore Police Force: Annual Scam and Cybercrime Brief 2025 (PDF)](https://www.police.gov.sg/docs/spf/SPF/Advisories/Scams/Annual-Scam-and-Cybercrime-Brief-2025.pdf)
