---
title: "[事件] 滥用 SharePoint 共享文件预览页叠加人机验证与高仿网盘登录框窃密"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-62B"
region: "UK / AU / Global"
date: "2025-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 滥用 SharePoint 共享文件预览页叠加人机验证与高仿网盘登录框窃密

## 0. §四.4 界面诱骗一句话自检

> 企业员工打开真实SharePoint共享页并点击超大文档预览图标后，经假CAPTCHA门控进入托管于workers.dev的高仿OneDrive/M365登录框，被诱导输入企业邮箱密码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：UK / AU / Global ｜ **时间**：`2025-10`
- **核心摘要**：攻击者利用被控企业账号发出真实 SharePoint 文件共享通知，引导员工打开内嵌超大文档预览图标的页面；点击后经假 Cloudflare CAPTCHA 或 Ctrl+Click 门控跳转至托管于 workers.dev 的高仿 OneDrive/M365 登录框窃取企业凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 接收真实 SharePoint 外部共享通知并打开文档页 → 2. 点击页面内嵌的超大文档预览图标或下载按钮 → 3. 经假人机验证过滤后跳转高仿 OneDrive/M365 登录页 → 4. 员工输入企业邮箱密码导致账号被接管

## 3. 一手通报与诱骗话术原话

> This link in turn opens a standard phishing site that mimics the OneDrive login page, which readily steals credentials.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对从云文档预览页跳转至 workers.dev 等第三方托管域名的登录框弹出跨站钓鱼阻断，并限制外部未知租户的共享通知。

## 5. 一手核验信源

1. [SharePoint CAPTCHA Phishing Campaign: Advanced Credential Theft Tactics Exposed - Mimecast](https://www.mimecast.com/resources/threat-intelligence/sharepoint-captcha-phishing-campaign/)
2. [Phishing through SharePoint - Kaspersky](https://www.kaspersky.com/blog/sharepoint-notification-scam/47593/)
