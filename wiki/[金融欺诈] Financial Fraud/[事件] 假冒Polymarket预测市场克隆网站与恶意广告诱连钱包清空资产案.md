---
title: "[事件] 假冒Polymarket预测市场克隆网站与恶意广告诱连钱包清空资产案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2026-11"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] 假冒Polymarket预测市场克隆网站与恶意广告诱连钱包清空资产案

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索引擎恶意广告跳转的高仿Polymarket预测市场下注网页及钱包签名弹窗界面，被热门事件高赔率押注与充值奖励话术诱导，连接端侧钱包签署恶意许可或存款后无法提现。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-11`
- **核心摘要**：网络犯罪团伙借热点事件批量搭建高仿Polymarket预测市场克隆前端并通过恶意广告引流，伪造实时盘口诱导用户在网页连接端侧钱包签署Permit授权或存入加密资产，实施资金洗劫。

## 2. 端侧用户诱导行为链（四步法）

1. 投放搜索与社交广告推广高仿预测市场站 → 2. 克隆Polymarket盘口界面制造高赔率诱饵 → 3. 诱导访客点击连接钱包充值或领取彩金 → 4. 弹窗骗取离线Permit授权或锁死充值资产

## 3. 一手通报与诱骗话术原话

> Fraudsters are exploiting the increased public interest in prediction markets such as PolyMarket and Kalshi, according to researchers at Recorded Future.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器与安全智能体应比对预测市场与发射台官方域名指纹，对通过赞助广告跳转且请求离线Permit代币授权的仿冒前端立即弹出欺诈拦截页。

## 5. 一手核验信源

1. [Warning: Phishing Operations Are Impersonating Prediction Markets - KnowBe4 Blog](https://blog.knowbe4.com/warning-phishing-operations-are-impersonating-prediction-markets)
2. [Cryptocurrency wallet drainers stole $494 million in 2024 - BleepingComputer](https://www.bleepingcomputer.com/news/security/cryptocurrency-wallet-drainers-stole-494-million-in-2024/)
