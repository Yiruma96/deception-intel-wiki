---
title: "[事件] TON链零额转账备注与空投NFT污染钱包历史诱连钓鱼页清空资产案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2026-06"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] TON链零额转账备注与空投NFT污染钱包历史诱连钓鱼页清空资产案

## 0. §四.4 界面诱骗一句话自检

> 受害者在Tonkeeper等TON钱包交易历史记录及高仿空投申领弹窗界面，被零额转账附带的官方领奖备注或空投NFT链接诱导，点击连接钱包并确认签名导致TON与代币被清空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-06`
- **核心摘要**：诈骗者批量发送带领奖链接备注的交易与空投NFT污染Tonkeeper账单界面，诱骗用户打开高仿空投网页连接钱包并点击确认签名，瞬间清空账户内TON与代币。

## 2. 端侧用户诱导行为链（四步法）

1. 监听活跃地址发送带钓鱼链接的转账备注与NFT → 2. 污染Tonkeeper历史记录伪装官方空投通知 → 3. 用户点击链接调起TON Connect连接钱包 → 4. 诱导确认恶意打包转账签名清空资产

## 3. 一手通报与诱骗话术原话

> Scammers send phishing transactions with comments containing links to fake websites, often right after you deposit TON.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧钱包与检测智能体应默认折叠或屏蔽陌生小额入账备注中的外部URL与未知空投NFT，并对单次外发多笔Jetton的签名弹窗触发高危预警。

## 5. 一手核验信源

1. [Scams Targeting Crypto Holders - Ledger Support](https://support.ledger.com/article/scams-targeting-crypto-holders)
2. [Tonkeeper Airdrop Scam - Removal and recovery steps - PCrisk](https://www.pcrisk.com/removal-guides/35473-tonkeeper-airdrop-scam)
