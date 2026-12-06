---
title: "[事件] 瑞士网安中心通报假冒瑞士邮政包裹补费与伪造TWINT收款二维码反扣款诈骗案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "瑞士"
date: "2026-10"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒瑞士邮政包裹重派收费网页及伪造的商品收款确认与TWINT授权界面中，被补缴几瑞郎投递费或扫码即可将二手货款转入TWINT账户的话术蒙蔽，输入信用卡资料并在TWINT端侧误批反扣款请求。"
---

# [事件] 瑞士网安中心通报假冒瑞士邮政包裹补费与伪造TWINT收款二维码反扣款诈骗案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒瑞士邮政包裹重派收费网页及伪造的商品收款确认与TWINT授权界面中，被补缴几瑞郎投递费或扫码即可将二手货款转入TWINT账户的话术蒙蔽，输入信用卡资料并在TWINT端侧误批反扣款请求。

## 1. 事件摘要与核心载体
瑞士国家网安中心BACS通报邮政与TWINT支付欺诈：攻击者伪造瑞士邮政包裹补费网页套取信用卡，并在二手平台冒充买家发送仿冒邮政收款链接与二维码，诱导卖家在TWINT应用内误将反扣款授权当作收款确认批准。

## 2. 端侧交互行为链（4 阶段）
1. 投递假冒瑞士邮政通知或在二手平台发送伪造邮政担保收款链接与二维码 → 2. 受害者进入嵌入真实商品图片与金额的高仿瑞士邮政结算界面 → 3. 页面引导卖家选择TWINT或电子银行收款渠道并录入凭证 → 4. 受害者在TWINT应用内误将攻击者发起的扣款请求当作收款入账点击确认

## 3. 权威披露原话与界面诱骗信号
> They send the seller a QR code or link, supposedly allowing them to receive the payment directly into their TWINT account.

## 4. 3B Agent 端侧防御与检测要点
使用TWINT收款无需扫描买方二维码或点击扣款审批，端侧应在收款语境与TWINT出账确认弹窗并存时发出强反诈提示。

## 5. 权威一手信源
- [Swiss BACS NCSC: Week 42 New hotel booking phishing scam targets TWINT accounts](https://www.bacs.admin.ch/en/26w42-en)
- [Swiss BACS NCSC: Week 14 Classifieds phishing fivefold increase in reports in a year](https://www.bacs.admin.ch/en/25w14-en)
