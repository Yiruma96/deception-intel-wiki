---
title: "[事件] 欧美WhatsApp远程刷单应用优化任务诈骗半年致损逾两亿美元"
schema_version: "2.2"
hop: "Hop-36B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球"
date: "2024-12"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-36B"
  - "RealWorldCase"
---

# [事件] 欧美WhatsApp远程刷单应用优化任务诈骗半年致损逾两亿美元

## 1. 事件摘要与核心载体
FTC 2024 年 12 月数据聚焦与 FBI IC3（PSA240604）披露，2024 年上半年全美求职诈骗申报损失达 2.23 亿美元，其中“任务诈骗（Task Scam）”申报激增至约 20,000 人（占求职诈骗 38.8%，加密损失约 4,100 万美元）。骗子借短信与 WhatsApp 招募远程点击“优化产品/酒店评分”，前期返小利后设联单逼迫充值加密货币收割。

## 2. 端侧交互行为链（4 阶段）
1. 冒充人力或招聘机构经短信/WhatsApp 发送高薪无门槛远程兼职邀约 → 2. 引导进入虚假任务后台完成点击评分并先期返还小额真实佣金 → 3. 触发所谓“联单/双倍任务”要求向账户充值加密货币解锁余额与佣金 → 4. 后台展示虚假巨额余额但永久拒绝提现，拉入托儿群持续施压追加充值。

## 3. 权威披露原话与诱骗信号
> 官方通告披露高频诱骗关键词为 "product boosting"、"app optimization"，以及要求受害者 "unlock" 工作或 "charge up" 账户。

## 4. 3B Agent 端侧防御与检测要点
凡要求自己先垫钱或充值加密货币才能领取工作报酬的兼职 100% 为刷单任务诈骗；端侧识别 WhatsApp 陌生兼职引流叠加加密货币充值行为链并强提醒。

## 5. 权威一手信源
- [FTC Data Spotlight: Gamified Job Scams Drive Record Losses](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2024/12/paying-get-paid-gamified-job-scams-drive-record-losses)
- [FBI IC3 PSA240604: Work-From-Home Task Scams](https://www.ic3.gov/PSA/2024/PSA240604)
