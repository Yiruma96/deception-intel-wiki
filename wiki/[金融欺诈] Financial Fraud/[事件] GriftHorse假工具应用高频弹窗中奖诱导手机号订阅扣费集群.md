---
title: "[事件] GriftHorse假工具应用高频弹窗中奖诱导手机号订阅扣费集群"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球（70余国）"
date: "2021-09"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] GriftHorse假工具应用高频弹窗中奖诱导手机号订阅扣费集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成翻译与录音工具的安卓应用内被高频虚假中奖弹窗逼迫点击，并在跳转的地理定制网页中被领奖话术诱导输入手机号，完成高额月度运营商增值订阅扣费。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球（70余国） ｜ **时间**：`2021-09`
- **核心摘要**：Zimperium披露200余款上架Google Play的工具类应用潜伏GriftHorse木马，波及全球超1000万用户。应用反复弹出虚假中奖提示框，诱导受害者在地理定制网页输入手机号，静默订阅高额月度增值服务。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装翻译与录音等常用工具上架商店 → 2. 安装后高频弹出虚假中奖提示框逼迫点击 → 3. 跳转地理定制网页诱导输入手机号领奖 → 4. 后台完成运营商增值服务月度持续扣费

## 3. 一手通报与诱骗话术原话

> These pop-ups appear and re-appear with alarming frequency, until the user finally relents.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧检测应对非金融类工具应用触发的高频中奖弹窗及外跳手机号验证页进行强阻断，并提醒用户核查运营商代计费账单。

## 5. 一手核验信源

1. [GriftHorse Android Trojan Steals Millions from Over 10 Million Victims Globally - Zimperium](https://zimperium.com/blog/grifthorse-android-trojan-steals-millions-from-over-10-million-victims-globally)
