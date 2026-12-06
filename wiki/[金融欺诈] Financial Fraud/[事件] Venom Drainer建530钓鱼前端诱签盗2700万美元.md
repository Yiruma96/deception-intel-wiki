---
title: "[事件] Venom Drainer建530钓鱼前端诱签盗2700万美元"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2023-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] Venom Drainer建530钓鱼前端诱签盗2700万美元

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒170余个Web3品牌的假空投与活动申领前端界面中，被领奖提示诱导连接钱包并按高价值资产顺序签署清扫授权弹窗，累计损失2700万美元。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2023-04`
- **核心摘要**：Venom Drainer以诈骗即服务模式运营约530个仿冒170余个Web3品牌的钓鱼前端，借假空投与活动申领弹窗诱导用户授权签名，累计从约1.5万名受害者钱包中清扫2700万美元资产。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者租用Venom Drainer套件批量部署530余个仿冒品牌钓鱼站 → 2. 通过被盗社媒或假空投公告导流受害者 → 3. 假前端扫描余额并按高价值资产顺序触发授权签名弹窗 → 4. 受害者签名后资产被自动清扫并按比例分成

## 3. 一手通报与诱骗话术原话

> Drained $27M from ~15k victims, with the top 5 victims losing $14M.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应结合实时钓鱼域名库与前端行为特征，在用户点击连接钱包前直接阻断高仿品牌Drainer站点。

## 5. 一手核验信源

1. [Crypto Security Report: April 2023 - MetaMask](https://metamask.com/news/metamask-security-monthly-april-2023)
2. [Inferno Drainer Is The Alias Of A Popular Phishing Scam - Phishing Tackle](https://phishingtackle.com/blog/inferno-drainer-is-the-alias-of-a-popular-phishing-scam-that-targets-cryptocurrencies-and-nfts)
