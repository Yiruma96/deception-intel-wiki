---
title: "[事件] eth_sign原始盲签弹窗利用无可读明细特性窃取任意交易授权"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Web3"
date: "2025-06"
ui_self_check: "受害者在钓鱼 DApp 或被篡改签名端，被“常规验证/交易确认”话术诱导签署原生 `eth_sign` 盲签恶意交易。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] eth_sign原始盲签弹窗利用无可读明细特性窃取任意交易授权

## 0. §四.4 界面诱骗一句话自检
> 受害者在钓鱼 DApp 或被篡改签名端，被“常规验证/交易确认”话术诱导签署原生 `eth_sign` 盲签恶意交易。

## 1. 事件摘要与核心载体
Blockaid 安全分析指出私钥失窃与盲签居 2025–2026 DeFi 损失首位：钓鱼 DApp 利用钱包原生 `eth_sign` 对任意 32 字节哈希签名的特性弹出盲签窗，因无人类可读明细极易骗取高权操作授权。

## 2. 端侧交互行为链（4 阶段）
1. 访问钓鱼 DApp 网页连接钱包 → 2. 点击“登录验证/身份校验”按钮 → 3. 钱包弹出仅显示十六进制哈希的盲签窗 → 4. 点击确认签署，实际授权转移资金或合约控制权。

## 3. 权威披露原话与界面诱骗信号
> A legitimate signer can be manipulated into approving a malicious transaction, known as blind signing, and the outcome is identical: unauthorized access to privileged operations.

## 4. 3B Agent 端侧防御与检测要点
钱包端侧默认彻底禁用高危原始 `eth_sign` 接口，强制所有交互使用结构化可读 EIP-712 签名。

## 5. 权威一手信源
- [Blockaid: Blind Signing & Compromised Keys in DeFi](https://blockaid.io/blog/compromised-private-keys-remain-the-biggest-source-of-defi-losses)
