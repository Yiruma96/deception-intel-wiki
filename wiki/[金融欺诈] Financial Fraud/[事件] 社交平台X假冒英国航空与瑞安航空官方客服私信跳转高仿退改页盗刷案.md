---
title: "[事件] 社交平台X假冒英国航空与瑞安航空官方客服私信跳转高仿退改页盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "英国 / 欧洲"
date: "2024-06"
hop: "Hop-73A"
ui_self_check: "受害者在社交平台X的私信及跳转的高仿航司理赔改签网页上，被假客服抢答承诺的工单升级与延误退款话术欺骗，输入了个人身份资料与银行卡密导致资金被盗刷。"
---

# [事件] 社交平台X假冒英国航空与瑞安航空官方客服私信跳转高仿退改页盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在社交平台X的私信及跳转的高仿航司理赔改签网页上，被假客服抢答承诺的工单升级与延误退款话术欺骗，输入了个人身份资料与银行卡密导致资金被盗刷。

## 1. 事件摘要与核心载体
英国消协Which?与ITV披露：诈骗机器人实时监控X平台上旅客发给英国航空、瑞安航空等航司的航班延误求助帖，操控高仿客服账号秒回并私信发送虚假理赔改签链接，诱导焦虑旅客在克隆网页输入预订号与信用卡密盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 部署爬虫盯梢旅客在社交平台发给主流航司的航班延误与退改签求助帖 → 2. 操纵高仿航司客服账号抢在真客服前秒回并引导转入私信沟通 → 3. 发送伪装航班延误补偿或改签差价补缴入口的高仿航司钓鱼链接 → 4. 诱导急于改签的旅客在伪造表单填写护照身份与信用卡详情完成盗刷

## 3. 权威披露原话与界面诱骗信号
> Scammers will often ask customers to send them sensitive personal data, or direct them to phishing websites where their credit card details can be harvested.

## 4. 3B Agent 端侧防御与检测要点
移动端安全智能体需识别社交应用评论区与私信外跳至非航司官方域名的理赔退改表单，结合假客服账号特征对银行卡输入框执行高危预警。

## 5. 权威一手信源
- [Travel scams: airline customers targeted by fake accounts on X - Which?](https://www.which.co.uk/news/article/travel-scams-airline-customers-targeted-by-fake-accounts-on-x-aZ06a7s683Xj)
- [Warning as social media scammers impersonate major UK airlines | ITV News](https://www.itv.com/news/2024-06-10/warning-as-social-media-scammers-impersonate-major-uk-airlines)
