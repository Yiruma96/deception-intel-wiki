---
title: "[事件] Telegram Mini-App与TON生态假点击赚币空投Drainer钓鱼潮"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-46B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Telegram生态"
date: "2025-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-46B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Telegram Mini-App与TON生态假点击赚币空投Drainer钓鱼潮

## 1. 事件摘要与核心载体
卡巴斯基 2025 年披露，黑产直接在 Telegram 内部批量构建高仿点击赚币（如 Hamster Kombat）与 TON 空投钓鱼 Mini-App（单类 TON 备注钓鱼即损达 2.2 万 TON），借内置网页原生体验降低戒心，诱导登录账号或连接 TON 钱包签署恶意转账与授权。

## 2. 端侧交互行为链（4 阶段）
1. 借热门点击赚币游戏或免费 NFT 空投在 Telegram 群组与机器人大肆引流 → 2. 用户直接在 Telegram 内打开高仿钓鱼 Mini-App，因无外部浏览器地址栏放松警惕 → 3. 诱导绑定 TON 钱包或输入 Telegram 验证码以“领取奖励” → 4. 劫持社交账号或借恶意签名/备注诱骗盗空钱包资产。

## 3. 权威披露原话与诱骗信号
> The bad actors create phishing Mini Apps directly inside Telegram.

## 4. 3B Agent 端侧防御与检测要点
Telegram 内置 Mini-App 同样可以是高仿钓鱼网页；切勿在未知空投小应用中连接存放主资产的 TON 钱包或输入 Telegram 登录验证码。

## 5. 权威一手信源
- [Kaspersky Blog: Telegram Mini-App Phishing](https://www.kaspersky.com/blog/telegram-mini-app-phishing/55041/)
- [Kaspersky: 900 Million Phishing Attempts Report](https://www.kaspersky.com/about/press-releases/kaspersky-reports-nearly-900-million-phishing-attempts-in-2024-as-cyber-threats-increase)
