---
title: "[事件] Seaport与Blur零元NFT挂单签名弹窗高仿市场界面窃取高价藏品"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/NFT市场"
date: "2025-01"
ui_self_check: "受害者在高仿 NFT 市场页，被“低价挂单/成交确认”话术诱导签署 0 元私人挂单签名窃取高价 NFT。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Seaport与Blur零元NFT挂单签名弹窗高仿市场界面窃取高价藏品

## 0. §四.4 界面诱骗一句话自检
> 受害者在高仿 NFT 市场页，被“低价挂单/成交确认”话术诱导签署 0 元私人挂单签名窃取高价 NFT。

## 1. 事件摘要与核心载体
Scam Sniffer 浏览器防护引擎专门针对 Seaport、Blur、LooksRare 与 Blend 市场签名拦截：攻击者在高仿市场界面弹出看似正常的挂单签名窗，实则将对价设为 0 或极低额，签字即被秒拍零元购。

## 2. 端侧交互行为链（4 阶段）
1. 进入高仿知名 NFT 交易市场网页 → 2. 点击“确认出价/挂单成交”按钮 → 3. 钱包弹出看似常规的 Seaport/Blur 订单签名窗 → 4. 确认后高价 NFT 被以 0 元对价瞬间划走。

## 3. 权威披露原话与界面诱骗信号
> Checks NFT listing and offer signatures on Seaport, Blur, LooksRare, and Blend before you sign.

## 4. 3B Agent 端侧防御与检测要点
端侧在签署任何链下订单签名前自动比对实际接收代币对价是否远低于地板价（如 0 元挂单）并硬拦截。

## 5. 权威一手信源
- [Scam Sniffer Extension: Seaport/Blur Signature Warnings](https://www.scamsniffer.io/extension/)
