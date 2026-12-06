---
title: "[事件] Solana假空投钓鱼前端伪造模拟预览诱导钱包弹窗确认签名盗币案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2024-01"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] Solana假空投钓鱼前端伪造模拟预览诱导钱包弹窗确认签名盗币案

## 0. §四.4 界面诱骗一句话自检

> 受害者在假冒Phantom与BONK空投网页及Phantom钱包交易预览弹窗界面，被免费申领代币话术与伪造的正常入账模拟结果欺骗，诱导点击确认签署恶意资产转移交易。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2024-01`
- **核心摘要**：攻击者散布假冒Phantom与BONK空投网页加载CLINKSINK脚本，结合条件状态欺骗交易模拟预览界面，诱导Solana用户在钱包弹窗点击确认盗走逾90万美元。

## 2. 端侧用户诱导行为链（四步法）

1. 劫持社媒散布假空投页面 → 2. 前端加载窃密器构造恶意交易 → 3. 欺骗Phantom弹窗模拟预览结果 → 4. 诱导用户点击确认转空SOL与代币

## 3. 一手通报与诱骗话术原话

> Numerous actors have conducted campaigns since December 2023 that leverage the CLINKSINK drainer to steal funds and tokens from Solana (SOL) cryptocurrency users.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全智能体应交叉核验交易包含的外部程序调用与真实链上状态变更，对陌生空投域名触发的钱包批量转账签名弹窗实施强阻断告警。

## 5. 一手核验信源

1. [Hundreds of Thousands of Dollars Worth of Solana Cryptocurrency Assets Stolen in Recent CLINKSINK Drainer Campaigns - Google Cloud](https://cloud.google.com/blog/topics/threat-intelligence/solana-cryptocurrency-stolen-clinksink-drainer-campaigns)
2. [Blockchain Transaction Simulation Phishing - arXiv](https://arxiv.org/html/2607.28747v1)
