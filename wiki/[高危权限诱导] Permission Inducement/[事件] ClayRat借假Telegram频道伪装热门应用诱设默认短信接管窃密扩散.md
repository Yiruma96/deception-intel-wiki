---
title: "[事件] ClayRat借假Telegram频道伪装热门应用诱设默认短信接管窃密扩散"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "俄罗斯"
date: "2025-10"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] ClayRat借假Telegram频道伪装热门应用诱设默认短信接管窃密扩散

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒WhatsApp、TikTok、YouTube等热门应用的钓鱼网站与Telegram更新频道，被官方更新话术诱导侧载APK并同意将其设为系统默认短信应用，导致短信、通话记录与前置拍照被窃且木马自动向全部联系人发送钓鱼短信。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：俄罗斯 ｜ **时间**：`2025-10`
- **核心摘要**：2025年10月Zimperium披露针对俄罗斯的安卓间谍木马ClayRat，通过钓鱼站与假Telegram频道伪装热门应用诱装，诱导接管默认短信角色以窃取短信、通话与通知，并向通讯录群发链接裂变扩散。

## 2. 端侧用户诱导行为链（四步法）

1. 仿冒热门服务钓鱼页引流至假Telegram频道下载APK → 2. 伪装WhatsApp/TikTok/YouTube等诱骗安装 → 3. 诱导设为系统默认短信应用以绕过常规运行时权限提示 → 4. 窃取短信通话并向全部联系人自动群发钓鱼链接

## 3. 一手通报与诱骗话术原话

> Distributed through Telegram channels and phishing sites, ClayRat masquerades as popular apps such as WhatsApp, Google Photos, TikTok, and YouTube to lure victims into installation.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应在非系统短信应用请求接管默认SMS角色时触发高危阻断提示，并核验安装包签名与宣称的热门应用是否一致。

## 5. 一手核验信源

1. [Zimperium: ClayRat: A New Android Spyware Targeting Russia](https://zimperium.com/blog/clayrat-a-new-android-spyware-targeting-russia)
