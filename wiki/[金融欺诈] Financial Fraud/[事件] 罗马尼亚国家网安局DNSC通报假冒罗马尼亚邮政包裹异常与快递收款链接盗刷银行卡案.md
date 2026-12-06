---
title: "[事件] 罗马尼亚国家网安局DNSC通报假冒罗马尼亚邮政包裹异常与快递收款链接盗刷银行卡案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "罗马尼亚"
date: "2026-08"
hop: "Hop-71A"
ui_self_check: "受害者在高度仿冒罗马尼亚邮政与本地快递公司的包裹信息补录及在线收付款表单界面中，被包裹地址有误即将退回需支付小额重派费或输入卡号收取货款的话术欺骗，填写完整银行卡号、安全码与动态口令。"
---

# [事件] 罗马尼亚国家网安局DNSC通报假冒罗马尼亚邮政包裹异常与快递收款链接盗刷银行卡案

## 0. §四.4 界面诱骗一句话自检
> 受害者在高度仿冒罗马尼亚邮政与本地快递公司的包裹信息补录及在线收付款表单界面中，被包裹地址有误即将退回需支付小额重派费或输入卡号收取货款的话术欺骗，填写完整银行卡号、安全码与动态口令。

## 1. 事件摘要与核心载体
罗马尼亚国家网络安全局DNSC通报邮政与快递钓鱼活动：攻击者冒充罗马尼亚邮政群发包裹滞留补缴3.57列伊重派费短信及二手快递假收款链接，诱导受害者在克隆物流结账页填写银行卡密与3DS口令盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 群发冒充罗马尼亚邮政包裹投递失败短链或在二手聊天发送假快递收款链接 → 2. 跳转复刻官方品牌配色与排版的高仿物流跟踪与结算网页 → 3. 要求更新收件地址并填写银行卡号、有效期与CVV安全码完成缴费 → 4. 截取卡密与3DS验证口令发起高频无卡消费掏空账户余额

## 3. 权威披露原话与界面诱骗信号
> Coletul tău nu a putut fi livrat. Plătește taxa de 3,57 lei pentru reprogramare

## 4. 3B Agent 端侧防御与检测要点
罗马尼亚邮政与快递企业绝不通过短信短链索要银行卡CVV或密码，端侧浏览器应拦截仿冒物流域名的卡片采集框。

## 5. 权威一手信源
- [DNSC: Alerta tentativa de frauda prin linkuri false de livrare si curierat](https://www.dnsc.ro/citeste/alerta-tentativa-de-frauda-olx)
- [Digi24: Atenție la SMS-uri ce par a fi de la Poşta Română campanie de phishing](https://www.digi24.ro/stiri/sci-tech/lumea-digitala/atentie-la-sms-uri-ce-par-a-fi-de-la-posta-romana-o-campanie-de-phishing-foloseste-identitatea-companiei-pentru-a-insela-utilizatorii-2889629)
