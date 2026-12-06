---
title: "[事件] 假冒加拿大ArriveCAN入境海关申报虚假收费网页与应用骗取信用卡费案"
schema_version: "2.3"
entry_type: "事件"
category: "[金融欺诈] Financial Fraud"
region: "加拿大"
date: "2026-03"
hop: "Hop-73A"
ui_self_check: "受害者在假冒加拿大边境服务局的ArriveCAN高仿网页或山寨应用界面中，被入境前必须付费完成电子海关与健康申报的虚假提示误导，主动录入护照号与信用卡密完成扣款。"
---

# [事件] 假冒加拿大ArriveCAN入境海关申报虚假收费网页与应用骗取信用卡费案

## 0. §四.4 界面诱骗一句话自检
> 受害者在假冒加拿大边境服务局的ArriveCAN高仿网页或山寨应用界面中，被入境前必须付费完成电子海关与健康申报的虚假提示误导，主动录入护照号与信用卡密完成扣款。

## 1. 事件摘要与核心载体
黑灰产仿冒加拿大边境服务局（CBSA）免费的ArriveCAN入境海关申报工具，通过搜索广告投放高仿申报网页与山寨应用，谎称入境前必须付费完成电子登记，诱导旅客在伪造界面填写护照隐私并在结账框输入信用卡密。

## 2. 端侧交互行为链（4 阶段）
1. 购买搜索引擎前排广告位推广伪装加拿大入境海关申报入口的钓鱼页 → 2. 盗用加拿大边境服务局官方标志构建逼真的航班与海关申报向导 → 3. 诱导旅客录入姓名、出生日期、护照号码及行程详情 → 4. 在最后一步弹出虚假收费收银台诱骗输入信用卡信息窃取资金与资料

## 3. 权威披露原话与界面诱骗信号
> Ignore fraudulent webpages and apps posing as ArriveCAN, Electronic Travel Authorization (eTA) and asking for money.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在检测到界面包含免费政务入境申报工具标识却挂载信用卡收银台的网页或应用时，应立即判定为收费欺诈并阻断卡号输入。

## 5. 权威一手信源
- [Protect yourself against fraud - Canada Border Services Agency](https://www.cbsa-asfc.gc.ca/security-securite/pyaf-pvcf-eng.html)
- [The ArriveCan app is free – beware of fraudulent third party websites - CAFC](https://antifraudcentre-centreantifraude.ca/features-vedette/2021/11/arrivecan-eng.htm)
