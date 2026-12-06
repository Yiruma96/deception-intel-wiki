---
title: "[事件] 假冒Ledger Live上架应用商店弹窗诱骗输入24词助记词盗币"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 硬件钱包用户"
date: "2023-11"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 假冒Ledger Live上架应用商店弹窗诱骗输入24词助记词盗币

## 0. §四.4 界面诱骗一句话自检

> 受害者在微软官方应用商店下载的假冒Ledger Live桌面客户端界面中，被同步故障或钱包恢复引导话术诱导主动输入24词助记词，造成逾76.8万美元加密资产被瞬间清空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 硬件钱包用户 ｜ **时间**：`2023-11`
- **核心摘要**：攻击者篡改开源代码伪造Ledger Live桌面应用上架微软商店与Mac应用商店，借官方商店背书降低警惕，启动后以初始化或同步异常界面诱导用户输入24词助记词，单案窃币超数十至数百万美元。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者将高仿Ledger Live桌面应用提交上架官方应用商店 → 2. 受害者基于对官方商店的信任搜索并下载安装克隆客户端 → 3. 假应用弹出钱包恢复或异常修复界面要求输入24词助记词 → 4. 助记词回传攻击者服务器并迅速跨链转移钱包内全部资产

## 3. 一手通报与诱骗话术原话

> Enter your 24-word recovery phrase to restore and synchronize your Ledger wallet.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿在任何电脑端或网页客户端界面输入硬件钱包24词助记词，且仅从硬件钱包厂商官网核验哈希值后下载桌面伴侣软件。

## 5. 一手核验信源

1. [Bitdefender: Rogue Developer Steals $768,000 in Crypto with Fake Ledger Live App](https://www.bitdefender.com/en-au/blog/hotforsecurity/rogue-developer-steals-768-000-in-crypto-with-fake-ledger-live-app)
2. [SC Media: Fake Ledger app on Mac app store scams users out of $9.5 million](https://www.scworld.com/brief/fake-ledger-app-on-mac-app-store-scams-users-out-of-9-5-million)
