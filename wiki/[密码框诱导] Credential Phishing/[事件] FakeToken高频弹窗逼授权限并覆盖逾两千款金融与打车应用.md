---
title: "[事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-58A"
region: "全球（俄/乌/德/泰等27国）"
date: "2016-12"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] FakeToken高频弹窗逼授权限并覆盖逾两千款金融与打车应用

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装Flash播放器或导航工具的循环刷新权限弹窗中被逼迫授予设备管理与悬浮窗权限，并在打开金融与打车应用时被高仿绑卡覆盖层诱导提交银行卡信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：全球（俄/乌/德/泰等27国） ｜ **时间**：`2016-12`
- **核心摘要**：FakeToken木马常伪装成Flash播放器或导航工具，通过持续刷新权限弹窗逼迫用户授予设备管理与悬浮窗权限，针对逾两千款金融、打车及缴费应用弹出伪造界面窃卡并加密勒索。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装成Adobe Flash或导航工具诱导下载安装 → 2. 循环刷新设备管理与默认短信及悬浮窗请求弹窗逼迫用户授权 → 3. 对逾两千款金融及打车应用弹出高仿绑卡覆盖层窃取卡片信息 → 4. 拦截验证短信并在部分变种中加密本地文件勒索

## 3. 一手通报与诱骗话术原话

> If the user denies the request, Faketoken repeatedly refreshes the window asking for these rights, which leaves the victim with little choice.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧系统需识别并熔断恶意应用的循环弹窗逼权行为，同时在银行与出行支付界面启用防覆盖保护机制。

## 5. 一手核验信源

1. [The banker that encrypted files - Kaspersky Securelist](https://securelist.com/the-banker-that-encrypted-files/76913/)
2. [Booking a Taxi for Faketoken - Kaspersky Securelist](https://securelist.com/booking-a-taxi-for-faketoken/81457/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_BankBot_JewelsStar_GoogleToSPlagiarism_FakeUpdateBar_6e2efaf4|[sample] Android_BankBot_JewelsStar_GoogleToSPlagiarism_FakeUpdateBar_6e2efaf4（BankBot假宝石手游Jewels Star Classic：仅10权限+1分钟延迟OK单按钮弹窗+整段抄袭Google服务条款作无障碍描述+假更新进度条遮罩）]]（`sha256:6e2efaf4f189` · 本地实样已落盘）
