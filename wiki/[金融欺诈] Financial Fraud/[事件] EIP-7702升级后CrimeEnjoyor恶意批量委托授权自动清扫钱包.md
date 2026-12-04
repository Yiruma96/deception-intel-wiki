---
title: "[事件] EIP-7702升级后CrimeEnjoyor恶意批量委托授权自动清扫钱包"
schema_version: "2.2"
hop: "Hop-35B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/以太坊生态"
date: "2025-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-35B"
  - "RealWorldCase"
---

# [事件] EIP-7702升级后CrimeEnjoyor恶意批量委托授权自动清扫钱包

## 1. 事件摘要与核心载体
2025 年 5 月以太坊 Pectra 升级引入 EIP-7702 后，Wintermute 与慢雾披露早期逾 97% 的委托指向名为 CrimeEnjoyor 的恶意清扫合约家族，Scam Sniffer 亦披露早期个案单笔损失近 15 万美元。攻击者诱骗用户签署不透明委托授权元组，将普通账户持久绑定至恶意合约以自动批量清扫资产。

## 2. 端侧交互行为链（4 阶段）
1. 部署 CrimeEnjoyor 等恶意委托清扫合约并搭建高仿空投/DApp 钓鱼站点 → 2. 诱导用户签署不透明的 EIP-7702 委托授权元组（含跨链重放风险） → 3. 将受害者 EOA 账户代码字段指向恶意合约获得持久批量执行权 → 4. 自动触发批量代币授权并瞬间清扫钱包内全部资产及后续转入资金。

## 3. 权威披露原话与诱骗信号
> The phishing attack exploited the mechanism within MetaMask's EIP-7702 Delegator to perform bulk token approval phishing operations on the victim's address, leading to token theft.

## 4. 3B Agent 端侧防御与检测要点
钱包端侧应对所有 EIP-7702 委托签名强制进行人类可读风险拆解与目标合约信誉校验，拦截指向未知或黑名单清扫合约的批量授权请求。

## 5. 权威一手信源
- [SlowMist: 2025 Blockchain Security and AML Annual Report (PDF)](https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(EN).pdf)
- [arXiv: EIP-7702 Phishing Attack Analysis](https://arxiv.org/html/2512.12174v1)
