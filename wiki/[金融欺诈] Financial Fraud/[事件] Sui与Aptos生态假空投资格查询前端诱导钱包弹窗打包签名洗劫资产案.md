---
title: "[事件] Sui与Aptos生态假空投资格查询前端诱导钱包弹窗打包签名洗劫资产案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2025-06"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] Sui与Aptos生态假空投资格查询前端诱导钱包弹窗打包签名洗劫资产案

## 0. §四.4 界面诱骗一句话自检

> 受害者在假冒Sui与Aptos生态项目的空投份额查询网页及端侧钱包签名确认弹窗界面，被免费核验空投领取资格话术欺骗，诱导点击批准单笔打包多资产转移的可编程交易块导致钱包被掏空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-06`
- **核心摘要**：攻击者克隆Sui与Aptos热门项目网站散播假空投申领链接，利用Move生态可编程交易块在单次请求中组合多笔转账指令，诱导用户在钱包确认弹窗点击批准一次性转空多种代币对象。

## 2. 端侧用户诱导行为链（四步法）

1. 仿冒Sui与Aptos项目搭建空投查询前端 → 2. 话术诱导访客连接端侧Move生态钱包 → 3. 构造批量可编程交易块打包全量资产转移 → 4. 用户误以为资格核验在弹窗点击批准被盗

## 3. 一手通报与诱骗话术原话

> When users checked airdrop eligibility on the fraudulent webpage posted by the scammers, they were prompted to link their digital wallets.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全智能体需深度解析Move可编程交易块中的对象所有权变更列表，当所谓空投领取操作导致多项本地资产净流出时立即阻断确认操作。

## 5. 一手核验信源

1. [10 signs an airdrop is a scam — and how to stay safe - Cointelegraph / TradingView](https://tw.tradingview.com/news/cointelegraph:72e6cd79e094b:0-10-signs-an-airdrop-is-a-scam-and-how-to-stay-safe/)
