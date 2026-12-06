---
title: "[事件] UltimaSMS假键盘修图应用启动付费墙诱导高额短信订阅集群"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球（中东及欧美等80余国）"
date: "2021-10"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] UltimaSMS假键盘修图应用启动付费墙诱导高额短信订阅集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成键盘与修图滤镜的安卓应用启动即弹出的本地化付费墙界面中，被“解锁全部功能”话术诱导输入手机号与邮箱，强行开通高额增值短信订阅。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球（中东及欧美等80余国） ｜ **时间**：`2021-10`
- **核心摘要**：Avast披露151款伪装键盘、修图与扫码器的Play商店应用同属UltimaSMS诈骗集群，下载超1050万次。应用启动即展示本地化付费墙界面，诱导用户输入手机号与邮箱以解锁功能，实则开通高额短信订阅且无实际功能。

## 2. 端侧用户诱导行为链（四步法）

1. 批量换皮伪装键盘与相机滤镜上架Play商店 → 2. 启动后依据设备语言立即弹出虚假付费解锁界面 → 3. 诱导用户输入手机号与邮箱确认开通 → 4. 强制绑定高额增值短信订阅却不提供宣称功能

## 3. 一手通报与诱骗话术原话

> The apps that I discovered are part of the UltimaSMS campaign, consisting of 151 apps that at one point or another had been available for download on the Google Play Store.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧智能体应识别应用启动即强制索取手机号的换皮付费墙模板，并在用户提交运营商短信扣费确认前拦截阻断。

## 5. 一手核验信源

1. [UltimaSMS: A widespread premium SMS scam on the Google Play Store - Avast Blog](https://blog.avast.com/premium-sms-scam-apps-on-play-store-avast)
