---
title: "[事件] 假冒WhatsApp Web高仿扫码登录页诱骗手机扫码接管聊天账号"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 即时通讯用户"
date: "2026-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 假冒WhatsApp Web高仿扫码登录页诱骗手机扫码接管聊天账号

## 0. §四.4 界面诱骗一句话自检

> 受害者在浏览器打开的高仿WhatsApp Web子域名登录界面中，被关联设备登录网页版的话术诱导使用手机客户端扫描攻击者实时中继的二维码，无声将聊天账号绑定至攻击者会话。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 即时通讯用户 ｜ **时间**：`2026-04`
- **核心摘要**：2026年一季度Check Point披露仿冒WhatsApp Web的QRLJacking钓鱼活动，攻击者利用含品牌名的混淆子域名复刻网页端登录界面并实时中继有效二维码，诱骗受害者手机扫码直接接管私人聊天会话。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者搭建含whatsapp字样的仿冒子域名并1:1复刻网页登录界面 → 2. 后台实时抓取官方有效登录二维码并同步展示在钓鱼页上 → 3. 受害者在不知情下用手机WhatsApp扫描该二维码确认关联设备 → 4. 攻击者会话获得账号完全访问权限并窃听或冒充实施诈骗

## 3. 一手通报与诱骗话术原话

> To use WhatsApp on your computer, scan this QR code with your phone to link your device.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

使用网页版即时通讯工具前务必核对浏览器地址栏主域名为web.whatsapp.com，并定期在手机端已关联设备列表中清理未知会话。

## 5. 一手核验信源

1. [Check Point Research: 2026 Brand Phishing Report - WhatsApp QR Code Hijacking via Fake Web Login](https://blog.checkpoint.com/research/the-phishing-paradox-the-worlds-most-trusted-brands-are-cyber-criminals-entry-point-of-choice/)
2. [Kaspersky: Protecting WhatsApp and Telegram accounts from hacking and hijacking](https://www.kaspersky.com/blog/how-to-prevent-whatsapp-telegram-account-hijacking-and-quishing/53012/)
