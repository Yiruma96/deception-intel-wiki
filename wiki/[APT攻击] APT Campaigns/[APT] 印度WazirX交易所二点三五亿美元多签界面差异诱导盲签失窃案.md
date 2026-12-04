---
title: "[APT] 印度WazirX交易所二点三五亿美元多签界面差异诱导盲签失窃案"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-41A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "印度/WazirX"
date: "2024-07"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41A"
  - "APT"
---

# [APT] 印度WazirX交易所二点三五亿美元多签界面差异诱导盲签失窃案

## 1. 事件摘要与核心载体
2024 年 7 月 18 日印度最大加密交易所 WazirX 遭朝鲜 Lazarus 关联组织窃走约 2.35 亿美元资产（Elliptic 分析）。攻击者利用托管方 Liminal 前端界面展示数据与链上实际待签交易载荷之间的差异，诱导 3 名交易所签名人在硬件钱包上对恶意合约升级载荷完成盲签并夺取多签控制权。

## 2. 端侧交互行为链（4 阶段）
1. 在 Liminal 多签托管界面与实际待签链上载荷之间制造显示差异 → 2. WazirX 3 名签名人看到常规白名单转账界面后，误用 Ledger 硬件钱包完成盲签 → 3. 托管方补齐最后一签后，被替换载荷链上执行将多签控制权转交攻击者 → 4. 迅速转移 SHIB、ETH 等多币种资产兑换洗钱。

## 3. 权威披露原话与诱骗信号
> The cyber attack stemmed from a discrepancy between the data displayed on Liminal's interface and the transaction's actual contents.

## 4. 3B Agent 端侧防御与检测要点
机构多签调拨严禁依赖单一托管前端盲签，必须启用独立离线交易模拟与硬件设备原生明文解析校验合约调用目标及参数。

## 5. 权威一手信源
- [Elliptic: $235M Lost by WazirX in North Korea-Linked Breach](https://www.elliptic.co/insights/235-million-lost-by-wazirx-in-north-korea-linked-breach/)
- [WazirX: Preliminary Report on Multisig Wallet Cyber Attack](https://wazirx.com/blog/preliminary-report-cyber-attack-on-wazirx-multisig-wallet/)
