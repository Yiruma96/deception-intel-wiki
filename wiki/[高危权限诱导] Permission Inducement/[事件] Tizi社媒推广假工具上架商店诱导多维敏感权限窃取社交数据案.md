---
title: "[事件] Tizi社媒推广假工具上架商店诱导多维敏感权限窃取社交数据案"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球"
date: "2017-11"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] Tizi社媒推广假工具上架商店诱导多维敏感权限窃取社交数据案

## 0. §四.4 界面诱骗一句话自检

> 受害者在社媒与官网引流安装的伪装轻量工具应用界面中，被正常功能初始化流程诱导授予麦克风、相机与短信等越权敏感权限，导致社交数据与环境录音被窃取。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球 ｜ **时间**：`2017-11`
- **核心摘要**：Google安全团队披露Tizi间谍软件借自建网站与社交媒体推广，伪装正常应用上架Google Play及第三方渠道。应用利用社工界面诱导用户授予超出功能所需的敏感权限，并结合旧漏洞提权窃取社交应用数据、环境录音与暗拍照片。

## 2. 端侧用户诱导行为链（四步法）

1. 搭建官网并通过社交媒体推广上架Play商店的伪装应用 → 2. 启动后通过正常工具界面诱导授予麦克风、相机与短信等权限 → 3. 在未打补丁设备上静默提权并隐蔽录音与无预览拍照 → 4. 持续窃取设备通讯录与多款主流社交应用敏感数据

## 3. 一手通报与诱骗话术原话

> Be cautious with apps that request unreasonable permissions. For example, a flashlight app shouldn't need access to send SMS messages.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧权限检测应对比应用宣称类别与申请权限的合理性，及时拦截手电筒等轻量工具索要麦克风、相机及短信权限，并开启系统级安全防护。

## 5. 一手核验信源

1. [Tizi: Detecting and blocking socially engineered spyware on Android - Google Online Security Blog](https://security.googleblog.com/2017/11/tizi-detecting-and-blocking-socially.html)
