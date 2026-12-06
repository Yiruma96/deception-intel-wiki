---
title: "[事件] 假冒Zillow房东盗用房源图文诱导填写租客背调表单骗取申请费与押金案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "美国"
date: "2025-10"
hop: "Hop-77A"
ui_self_check: "求租者在伪造的第三方租客背景调查表单与定金收银台界面中，被未看房需先核验资信并支付可退留房押金的话术诱导，提交社安号及驾照隐私并转账资金。"
---

# [事件] 假冒Zillow房东盗用房源图文诱导填写租客背调表单骗取申请费与押金案

## 0. §四.4 界面诱骗一句话自检
> 求租者在伪造的第三方租客背景调查表单与定金收银台界面中，被未看房需先核验资信并支付可退留房押金的话术诱导，提交社安号及驾照隐私并转账资金。

## 1. 事件摘要与核心载体
攻击者盗用房产平台待售房源图文发布超低价急租贴，以房东在外地需先核验资信才能看房为饵发送伪造背景调查表单链接，诱导租客录入社安号并支付申请费与留房押金。

## 2. 端侧交互行为链（4 阶段）
1. 盗用真实待售房源图文发布超低价急租广告 → 2. 以看房前必做资信审查为由发送外部背调链接 → 3. 诱导在伪造表单填写社安号及驾照收入证明 → 4. 在收银台骗取申请费与留房押金后失联

## 3. 权威披露原话与界面诱骗信号
> The scammer might try to pocket your money for the supposed application fee, deposit, first month's rent, or vacation rental charge.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体核验房源挂牌状态与外部表单域名信誉，拦截未看房即索取社安号与预付押金的收银台交互。

## 5. 权威一手信源
- [Rental Listing Scams - FTC Consumer Advice](https://consumer.ftc.gov/articles/rental-listing-scams)
- [Rental Scams: How to Recognize and Avoid Rental Fraud - Zillow](https://www.zillow.com/learn/how-to-spot-rental-scams/)
