---
title: "[事件] Phantom Meet 仿冒 Google Meet 音频故障弹窗投递窃密器"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-59A"
region: "全球"
date: "2024-10"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-59A"
  - "端侧界面诱骗"
---

# [事件] Phantom Meet 仿冒 Google Meet 音频故障弹窗投递窃密器

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿Google Meet视频会议网页中遭遇伪造麦克风/音频连接报错弹窗，被“修复音视频故障”指引诱导在Windows运行框或macOS终端粘贴执行恶意命令植入窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59A` ｜ **活跃地区**：全球 ｜ **时间**：`2024-10`
- **核心摘要**：犯罪团伙搭建仿冒 Google Meet 视频会议页面，以麦克风或音视频组件异常为由弹出 ClickFix 修复指引，诱导 Windows 与 macOS 用户执行命令植入 StealC 与 AMOS。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者发送仿冒视频会议邀请链接引流至高仿 Google Meet 页面 → 2. 页面伪造麦克风或音视频连接报错并弹出修复提示框 → 3. 按操作系统分别诱导 Windows 或 macOS 用户复制粘贴执行恶意命令 → 4. 静默投放 StealC、Rhadamanthys 或 AMOS 窃取浏览器凭证与加密钱包

## 3. 一手通报与诱骗话术原话

> The analysed cluster uses fake Google Meet pages to deliver Stealc, Rhadamanthys and, on macOS, AMOS Stealer.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

核验视频会议邀请域名真伪，明确告知员工任何正规会议平台均不会要求通过系统运行框或终端粘贴命令来修复音视频故障。

## 5. 一手核验信源

1. [ClickFix tactic: The Phantom Meet Infostealer Campaign - Sekoia](https://www.sekoia.com/blog/clickfix-tactic-the-phantom-meet)
2. [ClickFix Attacks Sector Alert - HHS](https://www.hhs.gov/sites/default/files/clickfix-attacks-sector-alert-tlpclear.pdf)
