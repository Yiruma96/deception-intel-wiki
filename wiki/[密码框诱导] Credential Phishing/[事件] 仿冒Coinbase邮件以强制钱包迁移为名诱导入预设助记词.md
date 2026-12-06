---
title: "[事件] 仿冒Coinbase邮件以强制钱包迁移为名诱导入预设助记词"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61B"
region: "北美 / 全球"
date: "2025-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Coinbase邮件以强制钱包迁移为名诱导入预设助记词

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒Coinbase的“强制迁移至自托管钱包”邮件引导下，于正版钱包导入界面输入攻击者预先生成的所谓专属助记词并转入资产，随即遭洗劫一空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：北美 / 全球 ｜ **时间**：`2025-03`
- **核心摘要**：PoisonSeed团伙群发仿冒Coinbase官方邮件，谎称因法院裁决须强制迁移至自托管钱包，并附上攻击者预设的助记词，诱导用户在正版钱包导入该助记词并转入资产后迅速清扫。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者冒充Coinbase发送“强制迁移至自托管钱包”钓鱼邮件 → 2. 邮件附带合法官网下载链接与攻击者预先生成的所谓专属助记词 → 3. 受害者在钱包导入弹窗输入该预设助记词并转入全部资产 → 4. 攻击者使用已知助记词立即将新钱包资金洗劫一空

## 3. 一手通报与诱骗话术原话

> As of March 14th, Coinbase is transitioning to self-custodial wallets.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全助手应在检测到邮件或剪贴板中出现外部提供的助记词并准备导入钱包时，立即触发“预设助记词骗局”高危阻断。

## 5. 一手核验信源

1. [Mandatory Coinbase wallet migration? It's a phishing scam! - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/mandatory-coinbase-wallet-migration-its-a-phishing-scam)
2. [PoisonSeed Campaign Targets CRM and Bulk Email Providers - Silent Push](https://www.silentpush.com/blog/poisonseed/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] iOS_SeaFlower_CoinbaseWallet_ZeroWidth_StolenUnivEnterpriseCert_IPA_2334e9fc|iOS SeaFlower 藏海花木马化 Coinbase Wallet IPA（零宽空格 Wallet​ + 盗用印尼大学苹果企业签 9MJG6A8RD7 + lnfura 同形域实样）]]（`2334e9fc13b6`，`iOS`，永久落盘验证）
