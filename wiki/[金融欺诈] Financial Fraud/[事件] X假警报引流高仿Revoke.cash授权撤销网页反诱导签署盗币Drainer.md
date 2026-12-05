---
title: "[事件] X假警报引流高仿Revoke.cash授权撤销网页反诱导签署盗币Drainer"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "全球/Web3"
date: "2026-04"
ui_self_check: "受害者在假撤销授权页，被“紧急撤销高危授权”话术诱导连接钱包点击 Revoke 反签下盗币交易。"
tags:
  - "Hop-50B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] X假警报引流高仿Revoke.cash授权撤销网页反诱导签署盗币Drainer

## 0. §四.4 界面诱骗一句话自检
> 受害者在假撤销授权页，被“紧急撤销高危授权”话术诱导连接钱包点击 Revoke 反签下盗币交易。

## 1. 事件摘要与核心载体
Blockaid 2026 年 4 月追踪 5 起伴随安全危机（如 Drift 被盗后）爆发的假 Revoke 活动：骗子在 X 发布假紧急安全警报导流至像素级高仿 `Revoke.cash` 网页，用户本想撤销授权却签下 Drainer 清空钱包。

## 2. 端侧交互行为链（4 阶段）
1. 在 X 看到伴随安全事件的假“紧急撤销授权”警报 → 2. 点击进入高仿 `Revoke.cash` 钓鱼网站 → 3. 连接钱包点击列表中的“Revoke”按钮 → 4. 实际弹出恶意转移签名窗盗空资产。

## 3. 权威披露原话与界面诱骗信号
> The trap is simple: the user arrives at a site that looks exactly right, connects their wallet expecting to revoke permissions, and instead signs a transaction that hands the drainer everything.

## 4. 3B Agent 端侧防御与检测要点
撤销链上授权务必使用已收藏的官方 Revoke.cash 书签，切勿点击安全事件评论区里的任何撤销链接。

## 5. 权威一手信源
- [Blockaid: Fake Revoke Sites & Twitter Phishing Exploits](https://blockaid.io/blog/how-wallet-drainers-use-fake-revoke-sites-and-twitter-phishing-to-exploit-victims)
