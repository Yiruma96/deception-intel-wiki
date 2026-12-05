---
title: "[事件] Celer cBridge跨链桥遭BGP路由劫持替换前端配置诱导签署恶意合约盗币案"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球多链DeFi跨链用户"
date: "2022-08"
ui_self_check: "受害者在正常访问官方`cbridge.celer.network`跨链桥界面发起跨链转账时，因后台子域遭BGP路由劫持下发了恶意合约地址，在钱包签名弹窗未察觉目标合约被替换而点击批准致资产被盗。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Celer cBridge跨链桥遭BGP路由劫持替换前端配置诱导签署恶意合约盗币案

## 0. §四.4 界面诱骗一句话自检
> 受害者在正常访问官方`cbridge.celer.network`跨链桥界面发起跨链转账时，因后台子域遭BGP路由劫持下发了恶意合约地址，在钱包签名弹窗未察觉目标合约被替换而点击批准致资产被盗。

## 1. 事件摘要与核心载体
Coinbase 安全团队详细复盘 Celer Network（cBridge）BGP 路由劫持前端欺骗案：攻击者通过宣告更具体的 `/24` BGP 路由前缀并利用自动化验证签发有效 GoGetSSL 证书，劫持为跨链桥 UI 提供合约配置的 `cbridge-prod2.celer.network` 子域，将用户在官方界面点击跨链时弹出的交互合约静默替换为钓鱼合约，3 小时内盗走逾 24 万美元（单户最高损 15.6 万美元）。

## 2. 端侧交互行为链（4 阶段）
1. 攻击者宣告恶意 BGP 子前缀路由并签发新 TLS 证书劫持跨链桥前端配置接口 → 2. 用户正常打开官方跨链桥 UI 选择代币与跨链金额点击提交 → 3. 被劫持接口向前端返回预设钓鱼智能合约地址并拉起钱包无限额授权/调用弹窗 → 4. 用户因身处真实官网而盲目点击钱包确认，授权资产被即时划入 Tornado Cash。

## 3. 权威披露原话与界面诱骗信号
> by taking over a subdomain responsible for serving dapp users with the latest bridge contract addresses... Ethereum users suffered the largest monetary losses with a single victim losing $156K USD.

## 4. 3B Agent 端侧防御与检测要点
端侧智能体在用户于知名跨链桥/DEX 前端发起钱包签名时，本地校验目标路由合约地址是否属于链上历史已验证官方合约库，拦截突发切换的新部署未验证合约。

## 5. 权威一手信源
- [Coinbase Security Blog: Celer Bridge BGP Hijacking UI Incident Analysis](https://medium.com/the-coinbase-blog/celer-bridge-incident-analysis-895a9fc77e57)
