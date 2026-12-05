---
title: "[事件] Telegram小应用TON交易伪造+5000 USDT备注弹窗误导转账钓鱼"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Telegram TON"
date: "2024-08"
ui_self_check: "受害者在 Telegram 内 TON 钱包/小应用弹窗，被“低价领+5,000 USDT”伪造备注话术诱导误签或付出高额 Gas。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Telegram小应用TON交易伪造+5000 USDT备注弹窗误导转账钓鱼

## 0. §四.4 界面诱骗一句话自检
> 受害者在 Telegram 内 TON 钱包/小应用弹窗，被“低价领+5,000 USDT”伪造备注话术诱导误签或付出高额 Gas。

## 1. 事件摘要与核心载体
慢雾（SlowMist）2024 年剖析 TON 生态新型界面欺骗：攻击者在 Telegram 内置 Mini-App 唤起 Tonkeeper 交易确认窗时，在交易 Comment/Memo 字段填入“Receive +5,000 USDT”等欺诈性文本掩盖实际转出行为。

## 2. 端侧交互行为链（4 阶段）
1. 在 Telegram 社群打开假空投 Mini-App → 2. 网页唤起 Tonkeeper 钱包确认弹窗 → 3. 交易备注栏赫然显示伪造的“+5,000 USDT”收款提示 → 4. 受害者误信到账确认支付高额费用或转出 TON。

## 3. 权威披露原话与界面诱骗信号
> They write fraudulent information in the comments to deceive users and steal their assets

## 4. 3B Agent 端侧防御与检测要点
钱包 UI 应将交易备注（Comment）与实际余额变动模拟（Balance Change）严格视觉隔离，防制备注文本冒充入账通知。

## 5. 权威一手信源
- [SlowMist: Introduction to TON Security & Comment Phishing](https://slowmist.medium.com/introduction-to-ton-accounts-tokens-transactions-and-asset-security-899a58619fb2)
