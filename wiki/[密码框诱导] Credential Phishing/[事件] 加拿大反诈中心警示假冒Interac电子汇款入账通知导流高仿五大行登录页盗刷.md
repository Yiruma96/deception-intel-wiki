---
title: "[事件] 加拿大反诈中心警示假冒Interac电子汇款入账通知导流高仿五大行登录页盗刷"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "加拿大"
date: "2026-01"
ui_self_check: "受害卖家在伪造Interac e-Transfer入账邮件跳转的金融机构选择器与高仿加拿大五大行网银登录界面，被“点击Deposit Funds登录开户行确认入账”话术诱导提交卡号、密码与MFA码。"
tags:
  - "Hop-55A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 加拿大反诈中心警示假冒Interac电子汇款入账通知导流高仿五大行登录页盗刷

## 0. §四.4 界面诱骗一句话自检
> 受害卖家在伪造Interac e-Transfer入账邮件跳转的金融机构选择器与高仿加拿大五大行网银登录界面，被“点击Deposit Funds登录开户行确认入账”话术诱导提交卡号、密码与MFA码。

## 1. 事件摘要与核心载体
加拿大反欺诈中心（CAFC）与联邦政府网络安全门户警示高频假冒 Interac e-Transfer 入账钓鱼攻击：骗子假扮异地二手买家或退税机构发送逼真入账通知，点击“Deposit Your Money”跳转罗列 RBC、TD、Scotiabank、BMO、CIBC 图标的高仿网关，实时中继窃取网银账密与 MFA 并发起不可逆汇款盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 社交集市假买家成交后发送像素级复刻的假 Interac e-Transfer 收款邮件或短信 → 2. 点击收款按钮进入仿冒金融机构九宫格选择网关动态加载对应银行登录框 → 3. 提示“未开自动入账须验证网上银行密码与安全问答方可收款” → 4. 实时中继窃取网银凭证与双因素验证码洗走账户资金。

## 3. 权威披露原话与界面诱骗信号
> Fraudsters will send a fake "etransfer" email or text message asking you to accept a transfer as payment... the fraudsters want to steal your banking credentials.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体核验 e-Transfer 收款网关与所选商业银行 TLS 域名真伪，对非银行主域渲染网银登录与安全问答表单直接触发高危阻断。

## 5. 权威一手信源
- [Canadian Anti-Fraud Centre: Fake e-Transfer Merchandise Phishing](https://antifraudcentre-centreantifraude.ca/scams-fraudes/merchandise-marchandises-eng.htm)
- [Government of Canada Get Cyber Safe: E-Transfer Fraud Protection](https://www.getcybersafe.gc.ca/en/blogs/e-transfer-fraud-protect-your-online-transactions)
