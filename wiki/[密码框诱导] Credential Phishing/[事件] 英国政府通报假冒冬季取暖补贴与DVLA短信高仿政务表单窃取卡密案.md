---
title: "[事件] 英国政府通报假冒冬季取暖补贴与DVLA短信高仿政务表单窃取卡密案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-68A"
region: "英国"
date: "2025-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-68A"
  - "端侧界面诱骗"
---

# [事件] 英国政府通报假冒冬季取暖补贴与DVLA短信高仿政务表单窃取卡密案

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒英国GOV.UK政务门户的补贴申领与车辆税补缴表单界面，被逾期未申请冬季取暖补贴将作废的话术诱导填写个人身份与银行卡密信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68A` ｜ **活跃地区**：英国 ｜ **时间**：`2025-10`
- **核心摘要**：英国政府与NCSC通报冬季取暖补贴及DVLA车税钓鱼短信激增153%，攻击者伪造申领期限将民众导流至高仿GOV.UK表单，诱导填写身份资料与银行卡密盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充英国DWP或DVLA发送冬季取暖补贴待申领或车税欠费短信 → 2. 利用逾期失效紧迫话术诱导点击短链进入高仿GOV.UK视觉风格网页 → 3. 在虚假政务核验表单诱导依次填写姓名、住址及银行卡号与有效期 → 4. 窃取完整支付要素后发起未经授权消费或后续精准电信诈骗

## 3. 一手通报与诱骗话术原话

> Winter Fuel Payments are made automatically, and the government will never ask for bank details by text.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧视觉与域名双重校验应对复刻GOV.UK黑冠横幅与字体样式却驻留于非.gov.uk域名的银行卡采集表单实施自动告警。

## 5. 一手核验信源

1. [Pensioners warned to stay alert as winter fuel payment scams surge by over 150% - GOV.UK](https://www.gov.uk/government/news/pensioners-warned-to-stay-alert-as-winter-fuel-payment-scams-surge-by-over-150)
2. [DVLA's top tips for avoiding scams - GOV.UK](https://www.gov.uk/government/news/dvlas-top-tips-for-avoiding-scams)
