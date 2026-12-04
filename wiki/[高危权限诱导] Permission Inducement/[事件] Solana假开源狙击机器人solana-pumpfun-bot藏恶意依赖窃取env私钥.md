---
title: "[事件] Solana假开源狙击机器人solana-pumpfun-bot藏恶意依赖窃取env私钥"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球/Solana生态"
date: "2025-07"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-41A"
  - "RealWorldCase"
---

# [事件] Solana假开源狙击机器人solana-pumpfun-bot藏恶意依赖窃取env私钥

## 1. 事件摘要与核心载体
SlowMist 2025 年报披露，针对 Solana/Meme 币交易者的 GitHub 伪造开源项目（如 `solana-pumpfun-bot`）通过刷高 Star 数吸引下载，在 `package.json` 隐藏指向外部恶意仓库的依赖包（如 `crypto-layout-utils`），启动瞬间读取本地 `.env` 文件中的 Phantom/Solana 私钥加密外传清零资产。

## 2. 端侧交互行为链（4 阶段）
1. 在 GitHub 发布伪装高星 Solana/Pump.fun 自动抢币狙击机器人仓库 → 2. 在依赖配置中隐藏绕过官方审查的恶意第三方 GitHub 依赖包 → 3. 交易者将钱包私钥写入本地 `.env` 配置文件并启动运行脚本 → 4. 初始化代码静默读取 `.env` 私钥外传攻击者服务器并转空 SOL 与代币。

## 3. 权威披露原话与诱骗信号
> After running an open-source project called solana-pumpfun-bot, the victim's wallet private keys were stolen, resulting in asset loss.

## 4. 3B Agent 端侧防御与检测要点
绝不在未经逐行审计（含全部第三方依赖）的开源交易机器人 `.env` 中填入存放大额资产的主钱包私钥；端侧监控 Node/Python 进程读取 `.env` 并外连陌生域名的行为。

## 5. 权威一手信源
- [SlowMist: 2025 Blockchain Security and AML Annual Report (PDF)](https://www.slowmist.com/report/2025-Blockchain-Security-and-AML-Annual-Report(EN).pdf)
