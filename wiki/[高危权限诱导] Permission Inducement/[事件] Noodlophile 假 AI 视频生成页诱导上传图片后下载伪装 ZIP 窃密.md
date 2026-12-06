---
title: "[事件] Noodlophile 假 AI 视频生成页诱导上传图片后下载伪装 ZIP 窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2025-05"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] Noodlophile 假 AI 视频生成页诱导上传图片后下载伪装 ZIP 窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿Luma Dream Machine的AI图生视频网页中上传图片并等待虚假渲染进度后，被下载提示诱导运行压缩包内双后缀.mp4.exe程序，植入Noodlophile窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2025-05`
- **核心摘要**：攻击者借 Facebook 蓝标专页推广高仿 Luma Dream Machine 的 AI 图生视频网站，诱导用户上传图片并等待渲染后下载伪装为 MP4 视频的 ZIP 压缩包，双击执行后释放 Noodlophile Stealer 窃取凭据与加密钱包。

## 2. 端侧用户诱导行为链（四步法）

1. Facebook 广告引流至高仿 AI 视频生成网页 → 2. 网页诱导上传素材并模拟生成进度 → 3. 弹出下载按钮投递内含 .mp4.exe 的 ZIP 包 → 4. 双击运行后静默植入 Noodlophile Stealer 与 XWorm

## 3. 一手通报与诱骗话术原话

> At the final stage, users are instructed to download their 'processed' content.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应拦截非官方 AI 域名下载的压缩包内双后缀可执行文件，并对伪装媒体图标的 PE 程序弹出高危阻断告警。

## 5. 一手核验信源

1. [New Noodlophile Stealer Distributes Via Fake AI Video Generation Platforms - Morphisec](https://www.morphisec.com/blog/new-noodlophile-stealer-fake-ai-video-generation-platforms/)
2. [Fake image-to-video AI sites deliver novel 'Noodlophile' infostealer - SC Media](https://www.scworld.com/news/fake-image-to-video-ai-sites-deliver-novel-noodlophile-infostealer)
