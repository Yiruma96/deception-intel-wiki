---
title: "[事件] FTC披露欧美虚假租房房源脱离平台预付押金诈骗累计损六千五百万美元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/欧美"
date: "2025-12"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41B"
  - "RealWorldCase"
---

# [事件] FTC披露欧美虚假租房房源脱离平台预付押金诈骗累计损六千五百万美元

## 1. 事件摘要与核心载体
美国 FTC 2025 年 12 月 Data Spotlight 披露，消费者累计举报近 65,000 起租房诈骗、总损失约 **6,500 万美元**（单案中位数 1,000 美元），18–29 岁年轻租客受损率达其他成年人的 3 倍；约半数案件始于 Facebook 虚假房源广告，骗子盗用真实房源图以低价引流并诱导脱离平台预付押金或填写敏感身份信息。

## 2. 端侧交互行为链（4 阶段）
1. 盗用真实待租房源图文篡改联系方式，以远低于市价的租金发布在 Facebook/Craigslist → 2. 编造身在外地拒绝当面带看，以“多人争抢”制造紧迫感 → 3. 诱导租客未实地核验房东产权即脱离平台预付申请费、押金，或点击假信用查验订阅陷阱 → 4. 收款及窃取 SSN/驾照信息后失联。

## 3. 权威披露原话与诱骗信号
> Since 2020, people have reported nearly 65,000 rental scams to the FTC with about $65 million in losses.

## 4. 3B Agent 端侧防御与检测要点
租房务必实地看房并核验房东产权身份，严禁在签正式合同前通过不可逆即时转账或电汇向陌生人预付押金。

## 5. 权威一手信源
- [FTC Data Spotlight: Rental Scams Hit Home With $65M Reported Losses](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2025/12/rental-scams-hit-home-65-million-reported-losses)
- [FTC Consumer Advice: Rental Listing Scams](https://consumer.ftc.gov/articles/rental-listing-scams)
