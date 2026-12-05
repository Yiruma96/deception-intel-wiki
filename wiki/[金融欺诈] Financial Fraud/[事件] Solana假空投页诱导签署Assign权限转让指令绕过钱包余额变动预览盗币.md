---
title: "[事件] Solana假空投页诱导签署Assign权限转让指令绕过钱包余额变动预览盗币"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-55B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球Solana生态用户"
date: "2024-05"
ui_self_check: "受害者在仿冒Solana空投申领网页与钱包交易确认弹窗界面，看到交易模拟预览显示“余额无减少”而误判安全点击确认，实则签署了将账户底层Owner控制权移交黑客的Assign指令。"
tags:
  - "Hop-55B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Solana假空投页诱导签署Assign权限转让指令绕过钱包余额变动预览盗币

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒Solana空投申领网页与钱包交易确认弹窗界面，看到交易模拟预览显示“余额无减少”而误判安全点击确认，实则签署了将账户底层Owner控制权移交黑客的Assign指令。

## 1. 事件摘要与核心载体
慢雾（SlowMist）披露针对 Solana 钱包模拟预览盲区的权限转让钓鱼攻击：假空投页面构造包含 `Assign` 或 `SetAuthority` 指令的交易，由于签名瞬间不发生代币转出，传统钱包弹窗的资产增减模拟呈中性无扣款红字，受害者点击确认后账户最高 Owner 权限被静默替换为黑客程序，名下资产彻底锁死被盗。

## 2. 端侧交互行为链（4 阶段）
1. 搭建高仿 Solana 生态热门项目空投申领前端诱导用户连接 Phantom 等钱包 → 2. 前端下发仅篡改账户底层 Owner 归属而不即时扣币的 `Assign` 权限变更指令 → 3. 钱包确认弹窗模拟预览未显示代币余额减少，误导用户放松警惕点击批准 → 4. 攻击者接管账户核心控制权转空资产，原主可见余额却无法发起任何操作。

## 3. 权威披露原话与界面诱骗信号
> this incident was not a traditional case of “approval theft”; instead, the attacker replaced the core Owner permission. As a result, the victim was unable to transfer funds.

## 4. 3B Agent 端侧防御与检测要点
端侧交易安全模型必须超越单纯“余额增减预览”，将 Solana `Assign` 与 `SetAuthority` 账户控制权移交指令直接映射为最高等级红屏阻断告警。

## 5. 权威一手信源
- [SlowMist: Beware of Solana Phishing Attacks Altering Wallet Owner Permissions](https://slowmist.medium.com/beware-of-solana-phishing-attacks-wallet-owner-permissions-may-be-altered-708bbb30518e)
