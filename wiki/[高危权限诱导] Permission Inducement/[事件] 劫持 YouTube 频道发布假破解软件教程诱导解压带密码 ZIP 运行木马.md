---
title: "[事件] 劫持 YouTube 频道发布假破解软件教程诱导解压带密码 ZIP 运行木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2024-07"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 劫持 YouTube 频道发布假破解软件教程诱导解压带密码 ZIP 运行木马

## 0. §四.4 界面诱骗一句话自检

> 观众在被劫持YouTube频道的免费破解软件教程视频简介界面中，被免费获取诱饵诱导下载加密ZIP、复制简介密码解压并运行伪装补丁，植入RedLine/Vidar窃密木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2024-07`
- **核心摘要**：黑产劫持正常 YouTube 频道并批量上传 AI 生成的 Photoshop、Premiere Pro 或 After Effects 免费破解教程，引导观众展开视频简介点击短链，使用简介提供的固定密码解压加密 ZIP 以绕过查杀，运行后植入 RedLine/Vidar 窃密木马。

## 2. 端侧用户诱导行为链（四步法）

1. 搜索免费软件教程命中被劫持频道发布的破解视频 → 2. 展开视频简介点击网盘下载链接并复制解压密码 → 3. 本地输入密码解压绕过安全软件静态扫描 → 4. 运行伪装破解补丁后触发 RedLine/Vidar 窃取全盘凭据

## 3. 一手通报与诱骗话术原话

> The videos lure users by pretending to be tutorials on how to download cracked versions of software such as Photoshop.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安全代理应对“外部下载+手动输密解压+立即执行未签名程序”的行为链实施强拦截，并阻断来源不明的软件破解包运行。

## 5. 一手核验信源

1. [Threat Actors Abuse AI-Generated Youtube Videos to Spread Stealer Malware - CloudSEK](https://www.cloudsek.com/blog/threat-actors-abuse-ai-generated-youtube-videos-to-spread-stealer-malware)
2. [Hijacked: How hacked YouTube channels spread scams and malware - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/hijacked-hacked-youtube-channels-scams-malware/)
