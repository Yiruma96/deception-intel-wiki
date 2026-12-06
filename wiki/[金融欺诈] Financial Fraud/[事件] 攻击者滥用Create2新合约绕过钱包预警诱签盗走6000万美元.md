---
title: "[事件] 攻击者滥用Create2新合约绕过钱包预警诱签盗走6000万美元"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2023-11"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] 攻击者滥用Create2新合约绕过钱包预警诱签盗走6000万美元

## 0. §四.4 界面诱骗一句话自检

> 受害者在钓鱼前端触发的钱包签名弹窗中，因目标地址为Create2预计算的零历史新合约而未见红色告警，被诱导签署increaseAllowance授权导致资产被清扫。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-11`
- **核心摘要**：攻击者借Create2指令预生成无恶意记录的新合约地址，配合授权请求在钓鱼弹窗绕过钱包黑名单预警，半年内致近10万名用户损失6000万美元。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者使用以太坊Create2为每笔钓鱼会话预计算全新未部署的合约地址 → 2. 钓鱼前端向受害者弹出increaseAllowance或恶意授权签名窗 → 3. 因目标地址无历史黑名单记录钱包未触发红色告警 → 4. 受害者签署后攻击者动态部署合约执行资产划转

## 3. 一手通报与诱骗话术原话

> Wallet Drainers Starts Using Create2 Bypass Wallet Security Alert.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧钱包风控应从静态地址黑名单升级为基于预执行模拟与零历史合约风险评分的动态拦截机制。

## 5. 一手核验信源

1. [駭侵者濫用以太坊功能，竊得6000 萬美元加密資金 - TWCERT/CC](https://www.twcert.org.tw/tw/cp-104-7543-ff1bf-1.html)
2. [WalletProbe: A Testing Framework for Browser-based Cryptocurrency Wallet Extensions - ResearchGate](https://www.researchgate.net/publication/390846047_WalletProbe_A_Testing_Framework_for_Browser-based_Cryptocurrency_Wallet_Extensions)
