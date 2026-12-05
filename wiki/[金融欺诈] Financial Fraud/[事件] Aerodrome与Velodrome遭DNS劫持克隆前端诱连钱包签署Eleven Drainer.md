---
title: "[事件] Aerodrome与Velodrome遭DNS劫持克隆前端诱连钱包签署Eleven Drainer"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Base与Optimism"
date: "2025-11"
ui_self_check: "受害者在克隆 DEX 前端，被“正常兑换”假象诱导连接钱包并签署 Eleven Drainer 恶意载荷致损约 70 万美元。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Aerodrome与Velodrome遭DNS劫持克隆前端诱连钱包签署Eleven Drainer

## 0. §四.4 界面诱骗一句话自检
> 受害者在克隆 DEX 前端，被“正常兑换”假象诱导连接钱包并签署 Eleven Drainer 恶意载荷致损约 70 万美元。

## 1. 事件摘要与核心载体
Blockaid 2025 年 11 月披露两大龙头 DEX（Aerodrome 与 Velodrome）官网 DNS 记录遭篡改，用户访问真实官网域名却被导向外观完全一致的克隆前端，正常兑换时弹出 Eleven Drainer 签名窗窃走约 70 万美元（Blockaid 拦截 350 万美元）。

## 2. 端侧交互行为链（4 阶段）
1. 用户在浏览器访问正常的 DEX 官网域名 → 2. 遭篡改的 DNS 将流量导向一比一克隆前端 → 3. 连接钱包正常操作兑换流程 → 4. 后台注入的 Eleven Drainer 弹出恶意授权窗盗币。

## 3. 权威披露原话与界面诱骗信号
> An attacker modified the SOA, NS, and A records for aerodrome.finance and velodrome.finance, redirecting both domains to a cloned frontend serving Eleven Drainer code.

## 4. 3B Agent 端侧防御与检测要点
即使访问日常收藏的 DEX 官网域名，端侧仍需依赖实时交易模拟与恶意合约地址拦截作为最后防线。

## 5. 权威一手信源
- [Blockaid: Containing the Aerodrome & Velodrome DNS Frontend Attack](https://blockaid.io/blog/how-blockaids-customer-data-network-contained-the-aerodrome-dns-attack)
