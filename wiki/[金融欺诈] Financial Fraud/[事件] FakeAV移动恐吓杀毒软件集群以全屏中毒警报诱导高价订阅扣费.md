---
title: "[事件] FakeAV移动恐吓杀毒软件集群以全屏中毒警报诱导高价订阅扣费"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球"
date: "2015-05"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] FakeAV移动恐吓杀毒软件集群以全屏中毒警报诱导高价订阅扣费

## 0. §四.4 界面诱骗一句话自检

> 受害者在Play商店伪装游戏攻略或杀毒应用的界面中点击按钮后，被全屏红字“设备已感染病毒”恐吓弹窗诱导跳转高仿杀软激活页，发送每周4.8欧元的高价扣费短信或购买虚假订阅。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球 ｜ **时间**：`2015-05`
- **核心摘要**：ESET与卡巴斯基长期披露FakeAV及假游戏恐吓软件集群上架Play商店，安装后点击任意按钮即弹出“设备已感染病毒”全屏恐吓警告，并跳转仿冒知名杀毒厂商页面，诱导用户手动发送高价付费短信或购买虚假杀毒订阅。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装热门游戏攻略或知名杀毒软件上架应用商店 → 2. 启动后弹出本地化全屏红字警报谎称设备感染高危病毒 → 3. 诱导点击立即清除并跳转高仿安全厂商激活页面 → 4. 诱骗用户发送每周4.8欧元激活短信或支付虚假订阅费

## 3. 一手通报与诱骗话术原话

> Any user interaction with the application will lead to an alert window popping up, saying that the device is infected with a virus and gives the victim the possibility to remove it.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧智能体应识别非系统安全组件发出的全屏“发现病毒”恐吓弹窗与预填扣费短信界面，阻断其向付费短号发送确认指令。

## 5. 一手核验信源

1. [Scareware: Fake Minecraft apps Scare Hundreds of Thousands on Google Play - ESET](https://www.eset.com/blog/en/scareware-fake-minecraft-apps-scare-hundreds-thousands-google-play/)
2. [Fake antivirus – attack of the clones - Securelist (Kaspersky)](https://securelist.com/fake-antivirus-attack-of-the-clones/63770/)
