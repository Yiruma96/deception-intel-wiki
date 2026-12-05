---
title: "[事件] SetApprovalForAll全量NFT授权弹窗诱签盗走123万Uniswap头寸"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/NFT与DeFi"
date: "2025-12"
ui_self_check: "受害者在假 NFT 铸造/空投页，被“免费 Mint/持仓验证”话术诱导签署 `setApprovalForAll` 全量 NFT 授权。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] SetApprovalForAll全量NFT授权弹窗诱签盗走123万Uniswap头寸

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 NFT 铸造/空投页，被“免费 Mint/持仓验证”话术诱导签署 `setApprovalForAll` 全量 NFT 授权。

## 1. 事件摘要与核心载体
Scam Sniffer 2025 年报披露 7 月单笔即因签署 `setApprovalForAll` 授权失窃价值 123 万美元的 Uniswap V3 LP NFT，攻击者利用假铸造与持仓验证页面弹出全量集合授权窗一次性转空高价 NFT。

## 2. 端侧交互行为链（4 阶段）
1. 进入假冒热门 NFT 铸造或空投网页 → 2. 点击 Claim 或持仓验证按钮 → 3. 钱包弹出 `setApprovalForAll` 全量授权窗 → 4. 确认后整套高价 NFT 与 LP 头寸被瞬间转走。

## 3. 权威披露原话与界面诱骗信号
> Signature Phishing: Attacks that trick victims into signing malicious transactions (approve, permit, setApprovalForAll, etc.) through phishing websites.

## 4. 3B Agent 端侧防御与检测要点
端侧钱包在弹出 `setApprovalForAll` 授权时用红色横幅明示“将交出该系列全部 NFT 转移权”。

## 5. 权威一手信源
- [Scam Sniffer 2025: SetApprovalForAll & Signature Phishing](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
