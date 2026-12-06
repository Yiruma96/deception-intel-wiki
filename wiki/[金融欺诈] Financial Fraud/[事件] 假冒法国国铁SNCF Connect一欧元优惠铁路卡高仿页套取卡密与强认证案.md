---
title: "[事件] 假冒法国国铁SNCF Connect一欧元优惠铁路卡高仿页套取卡密与强认证案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "法国 / 欧洲"
date: "2025-06"
hop: "Hop-73A"
ui_self_check: "受害旅客在高仿法国国铁SNCF Connect的优惠年卡促销网页上，被一欧元限时申领特惠出行卡的话术诱导输入完整银行卡信息，随后在假反诈电话引导下于手机银行界面点击确认了强安全认证。"
---

# [事件] 假冒法国国铁SNCF Connect一欧元优惠铁路卡高仿页套取卡密与强认证案

## 0. §四.4 界面诱骗一句话自检
> 受害旅客在高仿法国国铁SNCF Connect的优惠年卡促销网页上，被一欧元限时申领特惠出行卡的话术诱导输入完整银行卡信息，随后在假反诈电话引导下于手机银行界面点击确认了强安全认证。

## 1. 事件摘要与核心载体
法国国铁SNCF Connect与司法判例披露高发出行卡骗局：诈骗分子群发一欧元申领优惠铁路年卡邮件引流至克隆购票门户套取银行卡密，随后伪造银行防欺诈中心来电，诱导受害者在手机银行强身份认证弹窗中批准近九千欧元扣款。

## 2. 端侧交互行为链（4 阶段）
1. 群发仿冒法国国铁视觉配色的优惠铁路年卡一欧元限时申领促销邮件 → 2. 诱导旅客在完美复刻SNCF Connect的克隆收银台输入完整银行卡密 → 3. 后台发起多笔大额盗刷并利用改号软件冒充银行防欺诈专员致电受害者 → 4. 谎称正在撤销盗刷诱导受害者在手机银行强认证弹窗点击确认放行资金

## 3. 权威披露原话与界面诱骗信号
> The victim lands on a site that perfectly imitates SNCF Connect. To complete a transaction, they are asked to make a symbolic payment of one euro by entering their full banking details

## 4. 3B Agent 端侧防御与检测要点
端侧智能体需识别知名交通门户的一欧元超低价钓鱼收银台，并在陌生来电期间对手机银行强认证界面的大额交易确认叠加金额核对遮罩。

## 5. 权威一手信源
- [Fraudulent email and SMS alert - SNCF Connect Official](https://www.sncf-connect.com/en-en/help/e-mail-and-sms-fraud)
- [SNCF Connect Scam and Phone Spoofing Court Ruling Analysis - LE BOT Avocat](https://lebot-avocat.com/en/sncf-connect-scam-spoofing-ca-riom-banque-populaire-security-credentials-2025/)
