---
title: "[事件] 假冒Stripe与PayPal商户账户受限通知诱导企业主在全站克隆后台交出凭据与结算卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2022-06"
hop: "Hop-72A"
ui_self_check: "在线商户企业主在完整复刻动态背景的克隆Stripe或PayPal商户管理后台界面中，被账户资料失效暂停放款需立即完成合规KYC验证的话术诱导，输入登录密码、两步验证码及结算银行卡信息。"
---

# [事件] 假冒Stripe与PayPal商户账户受限通知诱导企业主在全站克隆后台交出凭据与结算卡案

## 0. §四.4 界面诱骗一句话自检
> 在线商户企业主在完整复刻动态背景的克隆Stripe或PayPal商户管理后台界面中，被账户资料失效暂停放款需立即完成合规KYC验证的话术诱导，输入登录密码、两步验证码及结算银行卡信息。

## 1. 事件摘要与核心载体
Abnormal与BleepingComputer披露针对Stripe和PayPal商户的高仿钓鱼行动，攻击者发送账户受限暂停结算通知，利用中间人代理框架实时复刻商户后台动态登录与合规核验表单，骗取密码、2FA验证码与银行信息以劫持商户结算款。

## 2. 端侧交互行为链（4 阶段）
1. 投递伪称商户资料过期导致待结算资金冻结的紧急合规核验邮件或短信 → 2. 诱导企业主点击核查按钮进入复刻动态背景的中间人代理商户门户 → 3. 分步骗取输入商户后台登录密码、两步验证码与绑定银行卡详情 → 4. 后台劫持商户会话篡改结算收款银行账户划走营业资金

## 3. 权威披露原话与界面诱骗信号
> the threat actor leveraged a man-in-the-middle framework—capable of displaying live content and bypassing multifactor authentication—to recreate Stripe's website to steal login credentials.

## 4. 3B Agent 端侧防御与检测要点
商户收款后台应启用通行密钥登录并对结算银行账户变更强制执行T+N冷却期与带外二次人工复核。

## 5. 权威一手信源
- [Stripe Website Impersonated in Credential Phishing Attack - Abnormal AI](https://abnormal.ai/blog/stripe-website-impersonated-credential-phishing-attack)
- [Beware: PayPal phishing texts state your account is limited - BleepingComputer](https://www.bleepingcomputer.com/news/security/beware-paypal-phishing-texts-state-your-account-is-limited/)
