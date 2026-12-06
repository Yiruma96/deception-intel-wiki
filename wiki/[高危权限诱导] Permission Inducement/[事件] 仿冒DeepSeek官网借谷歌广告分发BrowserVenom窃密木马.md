---
title: "[事件] 仿冒DeepSeek官网借谷歌广告分发BrowserVenom窃密木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2025-03"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 仿冒DeepSeek官网借谷歌广告分发BrowserVenom窃密木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索引擎点击赞助广告进入高仿DeepSeek官网下载页，被醒目的“Download”免费桌面客户端按钮诱导下载并运行恶意安装程序，植入BrowserVenom及MSIL窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-03`
- **核心摘要**：攻击者借谷歌赞助广告将搜索DeepSeek的用户引流至高仿官网下载页，诱使点击“Download”安装假PC客户端，实则植入BrowserVenom或MSIL木马劫持浏览器流量并窃取凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者注册deepseek-pc-ai等仿冒域名并投放谷歌赞助搜索广告 → 2. 搜索DeepSeek桌面端的用户点击广告进入与官方高度相似的下载落地页 → 3. 页面以醒目“Download”与“Start Now”按钮诱使下载所谓Windows客户端安装包 → 4. 受害者运行安装程序后被静默植入BrowserVenom或MSIL木马，浏览器流量遭代理劫持并被窃取账号凭据

## 3. 一手通报与诱骗话术原话

> You'll quickly see the bright Download and slightly duller Start Now buttons that greet visitors to the site. Whichever of these buttons you click, an installer starts downloading.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

下载热门AI工具时应避开搜索引擎赞助广告位，直接核验官方主域名并查验安装程序的合法数字签名。

## 5. 一手核验信源

1. [DeepSeek users targeted with fake sponsored Google ads that deliver malware - Malwarebytes](https://www.malwarebytes.com/blog/news/2025/03/deepseek-users-targeted-with-fake-sponsored-google-ads-that-deliver-malware)
2. [New malware posing as an AI assistant steals user data - Kaspersky](https://me-en.kaspersky.com/about/press-releases/new-malware-posing-as-an-ai-assistant-steals-user-data)
3. [Attackers distributing Trojans disguised as DeepSeek or Grok clients for Windows - Kaspersky](https://www.kaspersky.com/blog/trojans-disguised-as-deepseek-grok-clients/53116/)
