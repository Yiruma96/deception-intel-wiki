---
title: "[事件] Permit2离线签名Drainer弹窗占2025大额Web3钓鱼损失38%"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/EVM"
date: "2025-12"
ui_self_check: "受害者在高仿 DEX/空投页，被“领奖/兑换授权”话术诱导签署 Permit2 离线无限授权签名。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Permit2离线签名Drainer弹窗占2025大额Web3钓鱼损失38%

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿 DEX/空投页，被“领奖/兑换授权”话术诱导签署 Permit2 离线无限授权签名。

## 1. 事件摘要与核心载体
Scam Sniffer 2025 年报披露 Permit 与 Permit2 离线签名占全年大额钓鱼损失的 38%（仅 3 起大案即损 872 万美元，含 1 月 RLB 被盗 100 万美元），因零 Gas 消耗极易令用户在钱包弹窗误签无限额度。

## 2. 端侧交互行为链（4 阶段）
1. 访问高仿 DEX 或空投领取网页 → 2. 连接钱包触发交互 → 3. 钱包弹出可读性差的 Permit2 离线签名窗 → 4. 签字后攻击者立即上链转空代币。

## 3. 权威披露原话与界面诱骗信号
> Permit/Permit2 signatures accounted for 38% of large-case losses.

## 4. 3B Agent 端侧防御与检测要点
钱包端侧对 Permit2 离线签名弹窗必须高亮拆解被授权 Spender 地址信誉与无限额度风险。

## 5. 权威一手信源
- [Scam Sniffer 2025: Permit2 & Crypto Phishing Losses](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
