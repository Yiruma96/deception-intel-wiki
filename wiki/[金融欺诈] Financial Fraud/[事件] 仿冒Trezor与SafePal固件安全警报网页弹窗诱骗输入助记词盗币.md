---
title: "[事件] 仿冒Trezor与SafePal固件安全警报网页弹窗诱骗输入助记词盗币"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 硬件钱包用户"
date: "2026-11"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Trezor与SafePal固件安全警报网页弹窗诱骗输入助记词盗币

## 0. §四.4 界面诱骗一句话自检

> 受害者在扫码或点击假冒官方紧急安全通知打开的高仿Trezor与SafePal网页界面中，被固件漏洞紧急修复或资产高危需立即创建安全库的话术诱导输入钱包助记词，导致冷钱包资产失窃。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 硬件钱包用户 ｜ **时间**：`2026-11`
- **核心摘要**：攻击者滥用Trezor官方工单系统发送真发件人邮件，或利用SafePal泄露订单信息邮寄带二维码信件，以固件安全漏洞紧急修复与资产保护为由，引导用户访问高仿网页弹窗输入助记词盗币。

## 2. 端侧用户诱导行为链（四步法）

1. 滥用官方客服工单或订单泄露数据发送紧急固件安全警报 → 2. 诱导受害者点击邮件链接或扫描纸质信件中的钓鱼二维码 → 3. 高仿Trezor或SafePal安全验证网页弹出助记词恢复输入框 → 4. 受害者按指引填入助记词后冷钱包资产被攻击者远程转空

## 3. 一手通报与诱骗话术原话

> [URGENT]: Create a Trezor Vault now in order to secure assets who may potentially be at risk.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

牢记正规硬件钱包厂商绝不会通过邮件、纸质信或网页弹窗索要助记词，任何固件升级均应手动打开本地官方软件独立核验。

## 5. 一手核验信源

1. [SafePal Official Blog: Unauthorized Access To A Subset Of Customer Order Information](https://www.safepal.com/en/blog/security-update)
2. [BleepingComputer: Trezor's support platform abused in crypto theft phishing attacks](https://www.bleepingcomputer.com/news/security/trezors-support-platform-abused-in-crypto-theft-phishing-attacks/)
