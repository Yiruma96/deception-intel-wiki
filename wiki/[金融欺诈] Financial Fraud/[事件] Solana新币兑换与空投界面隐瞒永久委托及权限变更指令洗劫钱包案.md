---
title: "[事件] Solana新币兑换与空投界面隐瞒永久委托及权限变更指令洗劫钱包案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2024-09"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] Solana新币兑换与空投界面隐瞒永久委托及权限变更指令洗劫钱包案

## 0. §四.4 界面诱骗一句话自检

> 受害者在热门Meme币兑换前端及Solana端侧钱包交易确认弹窗界面，被高涨幅新币抢购与空投交互话术诱导，在未察觉Token-2022永久委托或账户权限移交风险的情况下点击确认导致代币被销毁或接管。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2024-09`
- **核心摘要**：攻击者滥用Solana永久委托扩展与账户权限变更机制，在Meme币兑换及假空投前端诱导用户在钱包弹窗确认交易，数秒内远程销毁新购代币或接管代币账户所有权。

## 2. 端侧用户诱导行为链（四步法）

1. 发行开启永久委托扩展陷阱代币或钓鱼页 → 2. 炒作盘面诱导用户在前端兑换或领空投 → 3. 用户在钱包确认弹窗忽略高危权限属性 → 4. 攻击者远程销毁代币或篡改账户Owner盗币

## 3. 一手通报与诱骗话术原话

> Scammers have reportedly stumbled across a new way to rug-pull Solana users' crypto — this time, by burning users' tokens within seconds of their purchase.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧交互与钱包检测引擎应在兑换及签名弹窗中显式识别并标红Token-2022永久委托扩展与SetAuthority账户所有权转移指令。

## 5. 一手核验信源

1. [Scammers have found a way to burn tokens from inside Solana wallets - Cointelegraph](https://cointelegraph.com/news/new-solana-scam-burn-tokens-from-inside-sol-wallets)
2. [SolPhishHunter: Towards Detecting and Understanding Phishing on Solana - arXiv](https://arxiv.org/html/2505.04094v1)
