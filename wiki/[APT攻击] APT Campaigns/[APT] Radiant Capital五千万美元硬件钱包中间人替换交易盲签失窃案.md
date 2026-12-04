---
title: "[APT] Radiant Capital五千万美元硬件钱包中间人替换交易盲签失窃案"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-41A"
category: "[APT攻击] APT Campaigns"
is_apt: true
region: "全球/DeFi协议"
date: "2024-10"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41A"
  - "APT"
---

# [APT] Radiant Capital五千万美元硬件钱包中间人替换交易盲签失窃案

## 1. 事件摘要与核心载体
2024 年 10 月跨链借贷协议 Radiant Capital 遭朝鲜 APT 盗走约 5,000 万美元：攻击者入侵 3 名资深核心开发者终端，在 Safe 多签软件向硬件钱包发送待签数据的瞬间于本机静默替换为恶意 `transferOwnership()` 载荷，同时伪造常规交易报错反复诱导重签，凑齐多签阈值夺取借贷池控制权。

## 2. 端侧交互行为链（4 阶段）
1. 入侵 3 名长期受信任的核心开发者主力终端植入高级木马 → 2. 在常规多签运维时，于前端软件到硬件钱包通信层静默替换待签交易数据，而屏幕仍显示合法交易 → 3. 伪造常规交易失败报错反复要求重签，凑齐恶意 `transferOwnership()` 多签阈值 → 4. 接管核心借贷合约抽干约 5,000 万美元存款。

## 3. 权威披露原话与诱骗信号
> Basically, they intercepted the request from the software to the hardware wallet and swapped out the data that was to be signed

## 4. 3B Agent 端侧防御与检测要点
核心协议多签治理须采用专用隔离离线签名机与支持完整明文解析（Clear Signing）的硬件钱包，并配置链上时间锁（Timelock）留出异常拦截窗口。

## 5. 权威一手信源
- [Radiant Capital DAO: Community Remediation Plan](https://medium.com/@RadiantCapital/radiant-capital-dao-community-remediation-plan-196c8366b4da)
- [OAPEN: Decentralised Digital Security (citing Radiant Post-Mortem)](https://library.oapen.org/bitstream/handle/20.500.12657/115210/9781526187109.pdf?sequence=1&isAllowed=y)
