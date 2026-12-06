---
title: "[事件] Ledger连接组件遭劫持在知名DApp前端弹出伪造钱包签名框盗币案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-68B"
region: "全球"
date: "2023-12"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-68B"
  - "端侧界面诱骗"
---

# [事件] Ledger连接组件遭劫持在知名DApp前端弹出伪造钱包签名框盗币案

## 0. §四.4 界面诱骗一句话自检

> 受害者在SushiSwap与Revoke.cash等真实DApp网页突然弹出的伪造WalletConnect连接框及端侧钱包确认弹窗界面，被常规连接钱包交互假象麻痹，诱导点击确认签署资产清扫交易。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-68B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-12`
- **核心摘要**：攻击者篡改Ledger前端连接组件包，使SushiSwap与Revoke等真实DApp网页弹出恶意连接模态框，诱导访客在端侧钱包点击确认签名并盗走逾60万美元资产。

## 2. 端侧用户诱导行为链（四步法）

1. 钓鱼窃取凭证篡改Ledger前端NPM组件 → 2. 多家知名真实DApp页面自动加载恶意脚本 → 3. 网页弹出伪造连接框发起清扫签名请求 → 4. 用户信任正规站点在钱包弹窗点确认被盗

## 3. 一手通报与诱骗话术原话

> Once the users click through this modal, the malware begins draining funds from the connected wallets.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全智能体需独立校验硬件与软件钱包屏幕上的实际交易接收地址与授权内容，防止正规DApp前端第三方脚本被供应链投毒后实施盲签诱导。

## 5. 一手核验信源

1. [Decrypting the Ledger connect-kit Compromise: A Deep Dive Into the Crypto Drainer Attack - Sonatype](https://www.sonatype.com/blog/decrypting-the-ledger-connect-kit-compromise-a-deep-dive-into-the-crypto-drainer-attack)
2. [Security Incident Report - Ledger](https://www.ledger.com/blog/security-incident-report)
