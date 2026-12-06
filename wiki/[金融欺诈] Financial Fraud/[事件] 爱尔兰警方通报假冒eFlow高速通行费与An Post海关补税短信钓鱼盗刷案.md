---
title: "[事件] 爱尔兰警方通报假冒eFlow高速通行费与An Post海关补税短信钓鱼盗刷案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "爱尔兰"
date: "2026-06"
hop: "Hop-71A"
ui_self_check: "受害者在仿冒eFlow高速缴费门户与An Post邮政清关网页及后续跳转的克隆网银登录界面中，被逾期未缴通行费将吊销车辆登记或境外包裹需补缴小额海关费的紧急话术欺骗，输入车牌号、银行卡卡密及网银凭证而遭盗刷。"
---

# [事件] 爱尔兰警方通报假冒eFlow高速通行费与An Post海关补税短信钓鱼盗刷案

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒eFlow高速缴费门户与An Post邮政清关网页及后续跳转的克隆网银登录界面中，被逾期未缴通行费将吊销车辆登记或境外包裹需补缴小额海关费的紧急话术欺骗，输入车牌号、银行卡卡密及网银凭证而遭盗刷。

## 1. 事件摘要与核心载体
爱尔兰警方与反诈机构通报高发短信钓鱼案：攻击者冒充高速通行费平台eFlow及爱尔兰邮政An Post，谎称欠缴通行费面临吊销登记或包裹需补海关费，诱导受害者在高仿缴费页与克隆网银页输入卡密盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者通过本地号段群发冒充eFlow通行费违章或An Post包裹清关待缴费短信 → 2. 受害者点击短链进入带车牌或运单查询框的高仿官方收费界面 → 3. 页面以几欧元小额补费为掩护套取银行卡号与安全码并跳转克隆银行页 → 4. 截取网银凭证与动态验证码实施即时盗刷及假客服二次诈骗

## 3. 权威披露原话与界面诱骗信号
> Our records show an unpaid M50 toll on your vehicle. Settle today to avoid a late payment penalty and suspension of your vehicle registration

## 4. 3B Agent 端侧防御与检测要点
eFlow与爱尔兰邮政从不通过短信短链收取欠费或清关费，端侧智能体应拦截带车牌补费恐吓话术与克隆网银连环采集表单。

## 5. 权威一手信源
- [Irish Examiner: Gardaí urge public to be vigilant over latest eFlow scam texts](https://www.irishexaminer.com/news/arid-41674754.html)
- [The Journal: Experts warn of surge in scams as new EU charges on parcels kick in](https://www.thejournal.ie/scam-warnings-new-customs-charges-7084664-Jun2026/)
- [ScamWatch Ireland: eFlow Scam Text Fake Unpaid M50 Toll Demands](https://safeandsecure.ie/scamwatch/scam/eflow-toll-text-scam)
