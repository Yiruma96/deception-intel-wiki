---
title: "[事件] Discord与X社群假冒MetaMask Phantom Ledger官方客服私信窃取助记词"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球/加密社群"
date: "2025-06"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-41A"
  - "RealWorldCase"
---

# [事件] Discord与X社群假冒MetaMask Phantom Ledger官方客服私信窃取助记词

## 1. 事件摘要与核心载体
Phantom 与 Ledger 官方持续发布安全预警：诈骗者潜伏在 Discord、Telegram 与 X 加密社群盯紧发帖求助交易卡顿的散户，冒充官方技术支持主动私信，诱导访问高仿“钱包同步/验证”网页或下载假客户端输入 12/24 词助记词，瞬间异地恢复钱包盗空资产。

## 2. 端侧交互行为链（4 阶段）
1. 潜伏加密社群监控发帖询问转账卡顿或报错的散户用户 → 2. 冒充 MetaMask/Phantom/Ledger 官方客服主动私信并提供虚假工单号 → 3. 声称钱包需“同步验证”，引导进入高仿域名网页或下载假客户端输入 12/24 词助记词 → 4. 后台实时接收助记词，秒级异地导入转空全部加密资产。

## 3. 权威披露原话与诱骗信号
> Scammers create accounts impersonating Phantom Support staff. They send direct messages asking you to verify your wallet through a link. These links lead to phishing sites designed to steal your Secret Recovery Phrase.

## 4. 3B Agent 端侧防御与检测要点
任何正规钱包官方客服绝不会主动私信用户，也绝不会以“同步/验证”为由索要 12/24 词助记词；端侧识别非官方域名出现 12/24 词输入框立即红牌阻断。

## 5. 权威一手信源
- [Phantom Official Support: Phantom Will Never DM or Ask for Recovery Phrase](https://help.phantom.com/articles/phantom-will-never-dm-email-or-ask-you-to-send-funds-40411433367187)
- [Ledger Support: Scams Targeting Crypto Holders](https://support.ledger.com/article/scams-targeting-crypto-holders)
