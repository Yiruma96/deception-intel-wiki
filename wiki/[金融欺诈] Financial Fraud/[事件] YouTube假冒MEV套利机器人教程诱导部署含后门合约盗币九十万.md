---
title: "[事件] YouTube假冒MEV套利机器人教程诱导部署含后门合约盗币九十万"
schema_version: "2.2"
hop: "Hop-35B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/以太坊"
date: "2025-08"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] YouTube假冒MEV套利机器人教程诱导部署含后门合约盗币九十万

## 1. 事件摘要与核心载体
SentinelOne 2025 年 8 月披露，黑产在 YouTube 利用 AI 主播视频与刷好评评论区大肆推广“零基础部署 MEV 套利机器人日赚被动收益”教程，单条播放量超 38.7 万次的头部骗局即关联盗币逾 90 万美元，核心手法是诱导受害者在 Remix IDE 部署含混淆后门的 Solidity 智能合约并转入本金。

## 2. 端侧交互行为链（4 阶段）
1. 发布高播放量 AI 合成套利机器人教程视频并控评营造稳赚假象 → 2. 诱导新手复制含混淆地址隐藏逻辑的 Solidity 合约代码至 Remix IDE → 3. 引导部署合约并向合约地址充值至少 0.5 ETH 作为所谓“套利本金” → 4. 点击启动函数即触发后门逻辑，合约内全部 ETH 瞬间转入攻击者地址。

## 3. 权威披露原话与诱骗信号
> Crypto scammers use fake YouTube bots, AI videos, and obfuscated smart contracts to steal $900K+, targeting unwary traders.

## 4. 3B Agent 端侧防御与检测要点
切勿在未完全审阅代码前部署任何网络教程提供的智能合约并转入资金；端侧浏览器安全插件对 Remix IDE 中包含混淆拼接硬编码外部地址的合约部署发出高危拦截。

## 5. 权威一手信源
- [SentinelOne Labs: Ethereum Drainers Pose as Trading Bots to Steal Crypto](https://www.sentinelone.com/labs/smart-contract-scams-ethereum-drainers-pose-as-trading-bots-to-steal-crypto/)
