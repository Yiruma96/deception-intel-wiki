---
title: "[事件] Pink与Inferno及Angel Drainer抽成即服务生态年盗近五亿美元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/EVM多链"
date: "2025-01"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41A"
  - "RealWorldCase"
---

# [事件] Pink与Inferno及Angel Drainer抽成即服务生态年盗近五亿美元

## 1. 事件摘要与核心载体
Scam Sniffer 统计显示，2024 年 Web3 钱包 Drainer 累计盗走约 4.94 亿美元（33.2 万受害地址，单笔最高 5,548 万美元），2025 年降至 8,385 万美元。Pink Drainer（退出前占 28%）、Inferno Drainer（长期占 40%–45%）与 Angel Drainer 采用 10%–30% 抽成 DaaS 模式，自动化扫描余额并按价值最优顺序诱导高危签名。

## 2. 端侧交互行为链（4 阶段）
1. 下线代理租用 Drainer 套件并借付费搜索广告、社媒或过期 Discord 链接引流 → 2. 受害者连接钱包后自动扫描链上资产并按最高价值生成盗币载荷 → 3. 弹窗诱导签署 `Permit`、`approve`、`setApprovalForAll` 或 `setOwner` → 4. 智能合约自动抽干资产并按比例实时向 DaaS 运营方与代理分账。

## 3. 权威披露原话与诱骗信号
> In 2024, the Web3 ecosystem suffered numerous phishing attacks, resulting in approximately $494 million in losses.

## 4. 3B Agent 端侧防御与检测要点
端侧钱包必须默认启用交易前链上模拟（Transaction Simulation）与 Drainer 域名/恶意合约黑名单实时拦截，对零 Gas 链下 `Permit` 授权弹出红色风险警示。

## 5. 权威一手信源
- [Scam Sniffer 2024: Wallet Drainers Drain $494 Million](https://drops.scamsniffer.io/scam-sniffer-2024-web3-phishing-attacks-wallet-drainers-drain-494-million/)
- [Scam Sniffer 2025: Crypto Phishing Losses Fall 83% to $84 Million](https://drops.scamsniffer.io/scam-sniffer-2025-crypto-phishing-losses-fall-83-to-84-million/)
