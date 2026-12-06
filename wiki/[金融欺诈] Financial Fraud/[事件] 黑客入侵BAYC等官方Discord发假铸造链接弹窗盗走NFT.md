---
title: "[事件] 黑客入侵BAYC等官方Discord发假铸造链接弹窗盗走NFT"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2022-06"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] 黑客入侵BAYC等官方Discord发假铸造链接弹窗盗走NFT

## 0. §四.4 界面诱骗一句话自检

> 社区成员点击被劫持官方Discord公告中的限时铸造链接进入高仿Mint前端，被稀缺抢购话术诱导连接钱包并签署NFT转移授权弹窗，导致蓝筹NFT瞬间被盗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-06`
- **核心摘要**：黑客入侵BAYC等约30个NFT项目官方Discord发布虚假铸造链接，将成员导流至高仿前端并诱导签署恶意授权弹窗，仅BAYC一案即盗走约31.9万美元NFT。

## 2. 端侧用户诱导行为链（四步法）

1. 黑客入侵BAYC等项目官方Discord管理员账号并在公告频道发布限时铸造钓鱼链接 → 2. 社区成员轻信官方背书点击进入高仿Mint前端 → 3. 假铸造页诱导连接钱包并触发NFT转移授权弹窗 → 4. 受害者仓促签名后蓝筹NFT瞬间被转入黑客钱包

## 3. 一手通报与诱骗话术原话

> In total, ~179.9 ETH (equating to ~$319k) was stolen in the attack.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧检测应对社媒突发的“限时铸造”外链强制核验新注册域名年龄与合约历史，并在交易模拟发现NFT转出时硬阻断。

## 5. 一手核验信源

1. [Bored Ape Yacht Club Discord Hit With Phishing Attack - CertiK](https://www.certik.com/blog/bored-ape-yacht-club-discord-hit-with-phishing-attack)
2. [BAYC Discord Hack Connections - CertiK](https://www.certik.com/blog/bayc-discord-hack-connections)
