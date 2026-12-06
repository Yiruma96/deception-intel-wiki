---
title: "[事件] Telegram假Fragment与仓鼠空投界面诱连TON钱包盗币"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "俄语区 / 全球"
date: "2024-10"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] Telegram假Fragment与仓鼠空投界面诱连TON钱包盗币

## 0. §四.4 界面诱骗一句话自检

> 受害者在Telegram高仿Fragment竞拍页及Hamster Kombat/Notcoin空投倒计时申领界面中，被领取奖励或支付提现手续费话术诱导连接TON钱包签署转账或提交Telegram登录凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：俄语区 / 全球 ｜ **时间**：`2024-10`
- **核心摘要**：诈骗分子在Telegram仿冒Fragment用户名拍卖页及Hamster Kombat、Notcoin空投申领界面，借倒计时与提现诱导玩家连接TON钱包或提交登录凭据，进而盗取账号与链上资产。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者群发假冒Fragment竞拍或Hamster Kombat/Notcoin空投倒计时链接 → 2. 受害者打开高仿申领或拍卖界面 → 3. 页面以领取奖励或支付提现手续费为由诱导连接TON钱包或登录Telegram → 4. 攻击者窃取账号控制权或诱导签署转账清扫TON资产

## 3. 一手通报与诱骗话术原话

> Ahead of Notcoin's upcoming listing, scam messages appeared featuring countdown timers, urging potential victims to participate in an airdrop.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应在即时通讯内嵌浏览器中核验小程序与外部链接域名，拦截任何索要Telegram验证码或空投前置手续费的界面。

## 5. 一手核验信源

1. [Kaspersky spam and phishing report for 2024 - Securelist](https://securelist.com/spam-and-phishing-report-2024/115536/)
2. [Kaspersky's 2022 spam and phishing report - Securelist](https://securelist.com/spam-phishing-scam-report-2022/108692/)
