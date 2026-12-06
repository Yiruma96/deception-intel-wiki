---
title: "[事件] MazarBot借彩信包裹短信链接诱导安装并索取设备管理员权限案"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58B"
region: "丹麦、意大利及欧洲多国"
date: "2016-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] MazarBot借彩信包裹短信链接诱导安装并索取设备管理员权限案

## 0. §四.4 界面诱骗一句话自检

> 受害者在彩信或包裹派送短信链接诱导下关闭未知来源限制安装伪装MMS Messaging应用，并在首次启动弹窗中被诱导激活设备管理员权限，导致整机与短信验证码被接管。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：丹麦、意大利及欧洲多国 ｜ **时间**：`2016-02`
- **核心摘要**：Heimdal披露MazarBot通过仿冒彩信通知或邮政包裹短信发送恶意链接，诱导用户关闭安全限制并安装伪装为MMS Messaging的应用，随即弹出授权框骗取设备管理员权限，进而劫持短信验证码、注入浏览器并可远程擦除手机。

## 2. 端侧用户诱导行为链（四步法）

1. 群发仿冒彩信查看或包裹派送的诱饵短信链接 → 2. 诱导用户点击下载恶意安装包并允许未知来源安装 → 3. 伪装系统消息应用弹出界面骗取设备管理员权限 → 4. 窃取网银双因素短信验证码、注入浏览器并控制整机

## 3. 一手通报与诱骗话术原话

> You have received a multimedia message from +[country code] [sender number] Follow the link to view the message.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拦截短信链接触发的未知来源APK侧载，并对刚安装即请求激活“设备管理员”权限的应用实施强警告与阻断。

## 5. 一手核验信源

1. [Mazar BOT - the Android Malware That Can Erase Your Phone - Heimdal Security](https://heimdalsecurity.com/blog/security-alert-mazar-bot-active-attacks-android-malware/)
2. [MazarBOT Android Malware Distributed via SMS Spoofing Campaign - Tripwire](https://www.tripwire.com/state-of-security/mazarbot-android-malware-distributed-via-sms-spoofing-campaign)
