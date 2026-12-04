---
title: "[事件] 全球Wallet Drainer（Inferno/Angel/Pink）恶意Permit签名盗币4.94亿美元案"
category: "密码框诱导"
hop: "Hop 30A"
active_period: "2024–2025"
region: "全球 EVM 链（以太坊为主，33.2 万受害地址）"
target_os: "被盗 X/Discord / Google Ads / 浏览器钱包与 WalletConnect"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 30A"
---

# [事件] 全球Wallet Drainer（Inferno/Angel/Pink）恶意Permit签名盗币4.94亿美元案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球 EVM 链（以太坊为主，33.2 万受害地址） ｜ **目标端侧**：被盗 X/Discord / Google Ads / 浏览器钱包与 WalletConnect ｜ **关联组织/家族**：Inferno / Angel / Pink Drainer（DaaS 分账模式）

## 一、事件核心摘要

Scam Sniffer《2024 Web3 钓鱼报告》披露，钱包抽干工具（Wallet Drainer）2024 年累计盗币 **$4.94 亿美元**（同比 +67%，波及 332,000 个地址，单笔最大失窃 $5,550 万），其中 `Permit` 离线签名占比高达 56.7%、`setOwner` 占 31.9%（2025 年在行业联防下同比骤降 83% 至 $8,400 万）。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 被盗官方 X/Discord 发假空投：劫持知名项目社媒账号或投放付费广告分发假代币空投/NFT 铸造链接。
- 2. 连接钱包自动盘点资产：受害者连接 MetaMask/WalletConnect 后，脚本瞬时扫描链上最高价值代币。
- 3. 诱导签署恶意离线授权：弹出高仿“领取空投”弹窗诱签 `Permit`（56.7%）/`setOwner`（31.9%）/`increaseAllowance`。
- 4. 链上自动抽干按 20/80 分账：合约瞬间转空资产，并按 DaaS 协议自动向开发者抽成 20%。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 2024 总损失 $4.94 亿（332,000 地址，单笔峰值 $5,550 万）；2025 降至 $8,400 万；Inferno 全年份额 40%–45%。

## 四、一手权威报告逐字原话

> The peak period occurred during July-September, with major losses of $55.5m and $32.5m in August and September respectively, accounting for 52% of the year's total large-scale losses

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger/3B Agent: 拦截非官方域名请求签署大额 `Permit`/`setOwner` 离线签名并展示资产将被全部转走的自然语言预警。

## 六、一手权威信源

- [Scam Sniffer 2024: Web3 Phishing Attacks - Wallet Drainers Drain $494 Million](https://drops.scamsniffer.io/scam-sniffer-2024-web3-phishing-attacks-wallet-drainers-drain-494-million/)
- [Inferno Drainer Scam Explained - Group-IB](https://www.group-ib.com/blog/inferno-drainer/)
