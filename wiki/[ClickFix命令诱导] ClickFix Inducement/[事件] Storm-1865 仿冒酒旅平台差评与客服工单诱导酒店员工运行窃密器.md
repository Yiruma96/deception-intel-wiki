---
title: "[事件] Storm-1865 仿冒酒旅平台差评与客服工单诱导酒店员工运行窃密器"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "北美/欧洲/亚太"
date: "2025-03"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] Storm-1865 仿冒酒旅平台差评与客服工单诱导酒店员工运行窃密器

## 0. §四.4 界面诱骗一句话自检

> 酒店前台与客服员工在仿冒酒旅平台差评投诉页弹出的假人机验证界面中，被ClickFix快捷键指引诱导在Windows运行框粘贴执行恶意命令，窃取商户后台与支付凭证。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：北美/欧洲/亚太 ｜ **时间**：`2025-03`
- **核心摘要**：Storm-1865 瞄准全球酒店与住宿业员工，发送仿冒酒旅平台差评或预订投诉通知邮件，引导访问高仿门户并弹出假验证码，通过 ClickFix 诱导运行命令窃取商家后台与支付凭证。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者向酒店前台与客服发送仿冒在线旅游平台（OTA）的差评或预订投诉邮件 → 2. 诱导点击邮件链接或 PDF 附件跳转至叠加透明背景的假人机验证页 → 3. 提示员工通过快捷键打开运行框并粘贴执行剪贴板中的恶意命令 → 4. 投放多款凭证窃密器盗取酒旅商家后台权限与客户支付数据用于金融欺诈

## 3. 一手通报与诱骗话术原话

> In the case of this phishing campaign, the user is prompted to use a keyboard shortcut to open a Windows Run window, then paste and launch a command that the phishing page adds to the clipboard.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

酒店与文旅从业者应直接登录官方商家后台核查客诉工单，严禁点击陌生邮件链接并拒绝执行任何网页要求粘贴的系统命令。

## 5. 一手核验信源

1. [Phishing campaign impersonates Booking.com, delivers a suite of credential-stealing malware (Storm-1865) - Microsoft](https://www.microsoft.com/en-us/security/blog/2025/03/13/phishing-campaign-impersonates-booking-com-delivers-a-suite-of-credential-stealing-malware/)
2. [Authorities warn of cyberattack targeting accommodation facilities (Expedia/OTA ClickFix) - VietNamNet](https://vietnamnet.vn/en/authorities-warn-of-cyberattack-targeting-accommodation-facilities-2467539.html)
