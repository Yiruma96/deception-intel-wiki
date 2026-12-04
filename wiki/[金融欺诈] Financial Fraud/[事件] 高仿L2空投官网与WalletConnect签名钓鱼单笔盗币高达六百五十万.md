---
title: "[事件] 高仿L2空投官网与WalletConnect签名钓鱼单笔盗币高达六百五十万"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/EVM生态"
date: "2025-12"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41A"
  - "RealWorldCase"
---

# [事件] 高仿L2空投官网与WalletConnect签名钓鱼单笔盗币高达六百五十万

## 1. 事件摘要与核心载体
Scam Sniffer 2025 年报披露，仅通过高仿 L2/空投官网与 WalletConnect 诱导的签名钓鱼（Signature Phishing）全年即造成 8,385 万美元损失（波及 106,106 名受害者），2025 年 9 月单笔经 `Permit` 签名即失窃 650 万美元，且 Pectra 升级后叠加了新型 EIP-7702 恶意委托签名。

## 2. 端侧交互行为链（4 阶段）
1. 趁市场行情上涨期部署高仿热门 L2 或新协议空投领取钓鱼站 → 2. 以“校验空投资格”为名诱导通过 WalletConnect 或插件钱包连接 → 3. 利用免 Gas 的 `Permit` 链下签名、NFT 批量授权或 EIP-7702 委托麻痹受害者 → 4. 签名上链瞬间转空 ERC-20 代币与整套 NFT。

## 3. 权威披露原话与诱骗信号
> Signature Phishing: Attacks that trick victims into signing malicious transactions (approve, permit, setApprovalForAll, etc.) through phishing websites.

## 4. 3B Agent 端侧防御与检测要点
领取空投切勿在存放大额主资产的钱包操作，应使用独立隔离交互钱包并严格审阅 `Permit`/`setApprovalForAll` 授权对象合约地址。

## 5. 权威一手信源
- [Scam Sniffer 2025 Report: Signature Phishing & Permit Theft](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
