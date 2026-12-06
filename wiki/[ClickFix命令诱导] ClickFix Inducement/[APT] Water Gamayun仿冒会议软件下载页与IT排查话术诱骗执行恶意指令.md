---
title: "[APT] Water Gamayun仿冒会议软件下载页与IT排查话术诱骗执行恶意指令"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[APT]"
hop: "Hop-66B"
region: "全球 / Web3与企业开发者"
date: "2025-03"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Water Gamayun仿冒会议软件下载页与IT排查话术诱骗执行恶意指令

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒Google Meet、WinRAR的软件下载页或Microsoft Teams对话界面中，被软件更新下载提示及假IT支持“系统排障”话术诱导，运行木马化安装包或粘贴执行恶意PowerShell命令。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：全球 / Web3与企业开发者 ｜ **时间**：`2025-03`
- **核心摘要**：Water Gamayun仿冒Google Meet、WinRAR等下载页投放木马安装包，并冒充IT支持在Teams诱骗开发者执行PowerShell排障命令，植入Rhadamanthys等窃密木马盗取凭据。

## 2. 端侧用户诱导行为链（四步法）

1. 架设高仿Google Meet与WinRAR下载站或在Teams冒充IT支持接触目标 → 2. 以软件更新、安全排查或作品评审话术获取开发者及高管信任 → 3. 诱骗目标运行伪装MSI/MSC安装包或在终端执行恶意PowerShell命令 → 4. 植入EncryptHub与Rhadamanthys窃密木马盗取浏览器凭据及加密资产

## 3. 一手通报与诱骗话术原话

> Please run this troubleshooting PowerShell command to resolve your security connection issue.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对来自外部聊天渠道的IT排障命令一律通过官方工单二次核实，并在终端监控异常PowerShell与未授权MSI执行。

## 5. 一手核验信源

1. [Trend Micro: A Deep Dive into Water Gamayun's Arsenal and Infrastructure](https://www.trendmicro.com/en/research/25/c/deep-dive-into-water-gamayun.html)
2. [Outpost24: Unveiling EncryptHub: Analysis of a multi-stage malware campaign](https://outpost24.com/blog/unveiling-encrypthub-multi-stage-malware/)
