---
title: "[事件] WalletConnect跨界面持续弹窗与假验证页诱导盲签窃资"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2023-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] WalletConnect跨界面持续弹窗与假验证页诱导盲签窃资

## 0. §四.4 界面诱骗一句话自检

> 受害者在切离恶意DApp后仍遭遇WalletConnect持久会话跨界面高频轰炸的eth_sign签名弹窗，在日常钱包操作中被突发干扰诱导误点确认，导致资产被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-04`
- **核心摘要**：慢雾披露多款移动钱包集成WalletConnect时未限制弹窗作用域，恶意DApp可在用户切出浏览器后持续跨界面推送eth_sign盲签弹窗诱导误点，另有钓鱼页伪造连接弹窗直接套取助记词。

## 2. 端侧用户诱导行为链（四步法）

1. 受害者在恶意DApp或假WalletConnect页面扫码建立持久连接 → 2. 即使用户切离DApp页面，攻击者仍通过未断开的wss会话高频推送eth_sign弹窗 → 3. 受害者在日常钱包操作中被突发签名窗干扰误点确认 → 4. 攻击者利用已签名的恶意消息盗取资产或窃取助记词

## 3. 一手通报与诱骗话术原话

> If users decline an unsafe eth_sign request, the phishing site generates more malicious eth_sign signature pop-ups continuously.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧钱包应将WalletConnect签名弹窗严格限定在当前活跃DApp上下文中，并对高频重复签名请求自动断开会话。

## 5. 一手核验信源

1. [SlowMist: Beware of WalletConnect Phishing Risks in Web3 Wallets - SlowMist](https://slowmist.medium.com/slowmist-beware-of-walletconnect-phishing-risks-in-web3-wallets-229445fb79f1)
2. [Payzero Scams and The Evolution of Asset Theft in Web3 - Trend Micro](https://www.trendmicro.com/en/research/23/a/payzero-scams-and-the-evolution-of-asset-theft-in-web3.html)
