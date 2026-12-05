---
title: "[事件] Balancer官方前端遭DNS劫持在真实域名弹出恶意Approve窗口盗币案"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球Web3用户"
date: "2023-09"
ui_self_check: "受害者在遭DNS与路由劫持的真实`app.balancer.fi`网页前端及钱包签名确认弹窗中，因信任官方域名而在恶意前端弹出的合约交互提示下点击确认Approve授权，被Angel Drainer划走多链资产。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Balancer官方前端遭DNS劫持在真实域名弹出恶意Approve窗口盗币案

## 0. §四.4 界面诱骗一句话自检
> 受害者在遭DNS与路由劫持的真实`app.balancer.fi`网页前端及钱包签名确认弹窗中，因信任官方域名而在恶意前端弹出的合约交互提示下点击确认Approve授权，被Angel Drainer划走多链资产。

## 1. 事件摘要与核心载体
慢雾（SlowMist）等复盘去中心化交易协议 Balancer 官方前端劫持事件：攻击者劫持 `balancer.fi` 域名解析并配置新证书，在真实官方域名界面注入 Angel Drainer 脚本；用户连接钱包后脚本自动扫描多链持仓并弹出恶意代币授权与转账签名窗口，借官方域名背书累计盗走逾 35 万美元资产。

## 2. 端侧交互行为链（4 阶段）
1. 劫持 `balancer.fi` 域名 DNS 解析并签发新 TLS 证书将流量导入恶意前端 → 2. 用户访问日常熟悉的官方网址连接钱包，脚本静默扫描多链高净值余额 → 3. 页面弹出伪装协议交互请求诱导用户在钱包弹窗点击确认 Approve 授权 → 4. Angel Drainer 合约立即调用 `transferFrom` 抽干已授权代币并跨链洗钱。

## 3. 权威披露原话与界面诱骗信号
> Balancer issued an urgent warning asking users to stop accessing its official website, as its DNS had been hijacked, leading to its interface being compromised by malicious actors.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体对知名 DeFi 域名监测 TLS 签发机构突变与前端脚本哈希异动，并在钱包弹窗侧强拦截指向未知新部署 Drainer 合约的 Approve 授权。

## 5. 权威一手信源
- [SlowMist: Unveiling Angel Drainer & Balancer Frontend DNS Hijack](https://slowmist.medium.com/cracking-the-code-unveiling-the-deceptive-angel-drainer-phishing-gang-proactive-strategies-to-3ade2bbfd45c)
- [Decrypt: Balancer Frontend Hit By DNS Attack](https://decrypt.co/197953/balancer-frontend-hit-by-dns-attack-over-250k-stolen)
