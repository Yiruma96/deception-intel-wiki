---
title: "[事件] 仿冒Midjourney与Sora桌面下载页借社媒广告投放窃密木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2024-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Midjourney与Sora桌面下载页借社媒广告投放窃密木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在被劫持的Facebook专页广告及高仿Midjourney、Sora桌面版下载页上，被“官方桌面版抢先体验”话术诱导下载可执行文件，导致设备感染Rilide与Vidar等窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2024-04`
- **核心摘要**：攻击团伙劫持Facebook账号投放高仿Midjourney与Sora桌面版赞助广告，诱骗用户跳转假官网下载安装包，实则植入Rilide、Vidar等窃密木马盗取账密、信用卡与加密钱包。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者接管高信任度Facebook专页并伪装成Midjourney、Sora AI或DALL-E 3官方页面投放付费广告 → 2. 受害者被“官方桌面版”宣传吸引点击跳转至仿冒下载站 → 3. 落地页提供伪装为AI客户端的恶意可执行文件诱导下载运行 → 4. 木马落地释放Rilide、Vidar或Nova Stealer窃取浏览器密码、自动填充信用卡与加密钱包数据

## 3. 一手通报与诱骗话术原话

> The malicious pages on Facebook are meticulously designed to trick users into downloading purportedly official desktop versions of popular AI software.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿轻信社交媒体广告中宣称提供纯网页AI服务“官方桌面版”的下载链接，端侧应启用恶意URL拦截与可执行文件行为监控。

## 5. 一手核验信源

1. [AI meets next-gen info stealers in social media malvertising campaigns - Bitdefender](https://www.bitdefender.com/en-us/blog/labs/ai-meets-next-gen-info-stealers-in-social-media-malvertising-campaigns)
