---
title: "[事件] BadgerDAO前端遭注入弹出恶意授权盗走1.2亿美元"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-61B"
region: "全球"
date: "2021-12"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-61B"
  - "端侧界面诱骗"
---

# [事件] BadgerDAO前端遭注入弹出恶意授权盗走1.2亿美元

## 0. §四.4 界面诱骗一句话自检

> DeFi用户在被注入恶意脚本的BadgerDAO真实官网前端交互时，被频繁弹出的无限额ERC-20 Approve授权确认窗诱导签署，导致约500个钱包损失逾1.2亿美元。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61B` ｜ **活跃地区**：全球 ｜ **时间**：`2021-12`
- **核心摘要**：攻击者窃取BadgerDAO的Cloudflare API密钥，向真实官网前端注入恶意脚本。用户在正常交互时被频繁弹出无限额ERC-20授权弹窗，约500个钱包误签后被转走逾1.2亿美元资产。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者盗用Cloudflare API密钥篡改BadgerDAO官方前端脚本 → 2. 受害者访问真实官网执行日常DeFi交互 → 3. 钱包弹出伪装为常规操作的无限额ERC-20授权确认窗 → 4. 受害者签署后攻击者调用transferFrom盗走1.2亿美元

## 3. 一手通报与诱骗话术原话

> Hackers exploited a design issue in how crypto wallets ask their users to approve of certain transactions.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧检测应对非交互目标合约的无限额Approve授权弹窗触发高危阻断，并向用户高亮展示真实Spender地址。

## 5. 一手核验信源

1. [The BadgerDAO Hack: What really happened and why it matters - Zengo](https://zengo.com/the-badgerdao-hack-what-really-happened-and-why-it-matters/)
2. [Explained: The BadgerDAO Hack (December 2021) - Halborn](https://www.halborn.com/blog/post/explained-the-badgerdao-hack-december-2021)
