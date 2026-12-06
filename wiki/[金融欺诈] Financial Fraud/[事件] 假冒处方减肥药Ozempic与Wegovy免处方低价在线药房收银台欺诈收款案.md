---
title: "[事件] 假冒处方减肥药Ozempic与Wegovy免处方低价在线药房收银台欺诈收款案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "全球"
date: "2024-06"
hop: "Hop-75A"
ui_self_check: "购药者在社交媒体广告跳转的伪造在线药房商品详情与收银台界面中，被无需医生处方限时五折直邮热门减肥针剂的话术诱导，完成信用卡或即时转账付款却收不到合规药品。"
---

# [事件] 假冒处方减肥药Ozempic与Wegovy免处方低价在线药房收银台欺诈收款案

## 0. §四.4 界面诱骗一句话自检
> 购药者在社交媒体广告跳转的伪造在线药房商品详情与收银台界面中，被无需医生处方限时五折直邮热门减肥针剂的话术诱导，完成信用卡或即时转账付款却收不到合规药品。

## 1. 事件摘要与核心载体
安全机构与美国国家药房委员会披露围绕司美格鲁肽减肥针剂的虚假在线药房激增，欺诈团伙批量搭建免处方折扣购药前端诱导消费者在线结账，骗取货款后失联或连环索要虚假海关冷链押金。

## 2. 端侧交互行为链（4 阶段）
1. 投放免处方低价现货供应热门减肥注射液的社交与搜索广告 → 2. 引导进入配备虚假药房认证徽章与库存倒计时的电商网页 → 3. 诱导填写收货身份信息并在伪造收银台输入银行卡或转账付款 → 4. 收款后不发货或发送虚假冷链保险通知二次索财

## 3. 权威披露原话与界面诱骗信号
> In the first four months of 2024, malicious phishing attempts centered around Ozempic, Wegovy, and Semaglutide increased 183% compared to October through December 2023.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在检测到免处方售卖严管处方针剂且仅支持非常规收款或陌生收银台的网页时，应提示虚假药房欺诈风险。

## 5. 权威一手信源
- [How Ozempic Scams Put People's Finances and Health at Risk - McAfee Blog](https://www.mcafee.com/blogs/internet-security/how-ozempic-scams-put-peoples-finances-and-health-at-risk/)
- [Injectable Weight Loss Drugs Illegally Sold Online Pose Danger to Patients - NABP](https://nabp.pharmacy/news/blog/injectable-weight-loss-drugs-illegally-sold-online-pose-danger-to-patients/)
