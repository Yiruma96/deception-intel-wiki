---
title: "[事件] OSX-UpdateAgent伪装正规软件安装向导诱导执行多阶段木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2022-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] OSX-UpdateAgent伪装正规软件安装向导诱导执行多阶段木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒正规办公软件下载页获取DMG/PKG后，在标准macOS安装向导界面被常规更新流程诱导点击授权，导致后台从公有云拉取二阶段恶意组件。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-02`
- **核心摘要**：OSX/UpdateAgent通过仿冒办公与常用工具下载页投放伪装正规软件的DMG或PKG安装器，利用标准安装向导界面降低警惕并滥用用户已有权限，安装后经云存储拉取并部署Adload等二阶段载荷。

## 2. 端侧用户诱导行为链（四步法）

1. 在仿冒下载页获取伪装正规软件的安装包 → 2. 运行标准macOS安装向导完成点击授权 → 3. 利用安装后脚本与权限绕过Gatekeeper限制 → 4. 从公有云拉取并持久化部署二阶段恶意组件

## 3. 一手通报与诱骗话术原话

> Install the required software update package to continue using the application.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

安装PKG或DMG前核验开发者签名归属与下载域名真伪，对非官方站点提供的通用更新器保持零信任。

## 5. 一手核验信源

1. [The evolution of a Mac trojan: UpdateAgent's progression - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/02/02/the-evolution-of-a-mac-trojan-updateagents-progression/)
2. [Top 10 macOS Malware Discoveries in 2021 - SentinelOne](https://www.sentinelone.com/blog/top-10-macos-malware-discoveries-in-2021-a-guide-to-prevention-detection/)
