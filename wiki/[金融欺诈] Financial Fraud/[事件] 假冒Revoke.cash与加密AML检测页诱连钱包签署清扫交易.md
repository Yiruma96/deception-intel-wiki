---
title: "[事件] 假冒Revoke.cash与加密AML检测页诱连钱包签署清扫交易"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2026-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] 假冒Revoke.cash与加密AML检测页诱连钱包签署清扫交易

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿Revoke.cash授权撤销站或AMLBot风控检测页中，被逼真扫描进度条与“撤销高危授权/验证费”弹窗诱导连接钱包并签署清扫交易。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2026-04`
- **核心摘要**：攻击者趁安全事件恐慌高仿Revoke.cash授权撤销站及AMLBot风控检测页，在逼真扫描进度条与低风险提示后要求用户连接钱包并签署所谓撤销或验证交易，实则直接清扫钱包代币。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者在安全事件回复区或搜索结果推广假冒Revoke.cash与AML检测站点 → 2. 受害者为排查风险访问假工具页并点击连接钱包 → 3. 页面播放伪造检测动画后弹出所谓“撤销授权”或“验证费”签名窗 → 4. 受害者误签实质为资产授权或转账的交易导致钱包被清空

## 3. 一手通报与诱骗话术原话

> The user arrives at a site that looks exactly right, connects their wallet expecting to revoke permissions, and instead signs a transaction that hands the drainer everything.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧检测应对仅需公开地址即可查询的风控/浏览类站点发起钱包连接或非零额度授权请求时立即触发异常拦截。

## 5. 一手核验信源

1. [How Wallet Drainers Use Fake Revoke Sites and Twitter Phishing to Exploit Victims - Blockaid](https://blockaid.io/blog/how-wallet-drainers-use-fake-revoke-sites-and-twitter-phishing-to-exploit-victims)
2. [Scammers are using fake crypto AML checkers to drain your wallet - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/08/scammers-are-using-fake-crypto-aml-checkers-to-drain-your-wallet)
