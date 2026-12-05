---
title: "[事件] Solana TOCTOU检查时与签名后状态篡改绕过Phantom交易模拟"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Solana"
date: "2024-09"
ui_self_check: "受害者在假 Solana 空投页，被“领币”话术诱导签署可被后台修改链上状态的交易，绕过钱包良性模拟。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Solana TOCTOU检查时与签名后状态篡改绕过Phantom交易模拟

## 0. §四.4 界面诱骗一句话自检
> 受害者在假 Solana 空投页，被“领币”话术诱导签署可被后台修改链上状态的交易，绕过钱包良性模拟。

## 1. 事件摘要与核心载体
Blockaid 2024 年 9 月首次拆解 Solana 交易时间差绕过（TOCTOU）：假空投页诱导签名时钱包模拟显示纯入账无害结果，但受害者确认后交易落地前攻击者立即更新链上账户状态，7 个区块内清扫资产（2025 年 1 月 EVM 同类手法单案损 143.45 ETH）。

## 2. 端侧交互行为链（4 阶段）
1. 打开假 Solana 空投网页连接 Phantom 钱包 → 2. 钱包模拟预览显示“将收到空投代币”无害结果 → 3. 用户点击确认签名上链 → 4. 攻击者趁时间差篡改链上状态，落地瞬间清扫钱包资产。

## 3. 权威披露原话与界面诱骗信号
> During these attacks, the wallet simulation reveals a completely benign outcome. However, once the user signs the transaction, the outcome completely changes.

## 4. 3B Agent 端侧防御与检测要点
钱包端侧对授权修改账户 Owner/Authority 的交易及未锁定前置状态的合约交互实施额外安全校验。

## 5. 权威一手信源
- [Blockaid: Dissecting TOCTOU Attacks on Solana Simulation](https://blockaid.io/blog/dissecting-toctou-attacks-how-wallet-drainers-exploit-solanas-transaction-timing)
