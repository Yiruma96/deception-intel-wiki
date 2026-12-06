---
title: "[事件] Vinted假买家发送高仿收款验证页诱导卖家填卡并在手机银行确认扣款案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "欧洲"
date: "2026-08"
hop: "Hop-70B"
ui_self_check: "受害者在高仿Vinted收款确认网页与手机银行弹窗界面上，被买家已完成付款需验证收款银行卡方可入账的话术误导，主动输入银行卡信息并点击网银推送授权确认，导致账户资金被实时划扣。"
---

# [事件] Vinted假买家发送高仿收款验证页诱导卖家填卡并在手机银行确认扣款案

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿Vinted收款确认网页与手机银行弹窗界面上，被买家已完成付款需验证收款银行卡方可入账的话术误导，主动输入银行卡信息并点击网银推送授权确认，导致账户资金被实时划扣。

## 1. 事件摘要与核心载体
诈骗分子在欧洲二手闲置平台Vinted针对新手卖家发起咨询并引流至场外通讯工具，发送伪造已付款截图与高仿Vinted收款验证链接，诱骗卖家填入银行卡号与CVV并在手机银行应用内点击批准实为扣款的推送授权。

## 2. 端侧交互行为链（4 阶段）
1. 假买家在Vinted聊天框搭讪并引导新手卖家转入场外聊天工具 → 2. 发送伪造已付款截图与高仿Vinted担保收款验证链接 → 3. 卖家在克隆收款表单填写银行卡号、有效期与安全码 → 4. 卖家误将盗刷扣款请求当作收款核验并在手机银行弹窗点击批准

## 3. 权威披露原话与界面诱骗信号
> Für den Erhalt von Zahlungen sind keine Freigaben in Ihrer Banking-App notwendig.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体应识别二手卖方收款场景下索要卡安全码（CVV）与触发网银出账授权的语义悖论，阻断克隆担保收款页关联的支付审批。

## 5. 权威一手信源
- [Diese Vinted-Masche zielt auf Verkäufer:innen ab - Watchlist Internet](https://www.watchlist-internet.at/news/vinted-masche-zielt-auf-verkaeuferinnen-ab/)
- [Neue Betrugsmasche auf Vinted - Konsumentenfragen Österreich](https://www.konsumentenfragen.at/konsumentenfragen/Aktuelles/Konsumentenfragen/Neue-Betrugsmasche-auf-Vinted.html)
