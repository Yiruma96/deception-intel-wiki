---
title: "[APT] Winter Vivern仿冒欧洲政务与外交在线安全扫描页诱骗运行恶意脚本"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "波兰 / 乌克兰 / 欧洲多国"
date: "2023-03"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Winter Vivern仿冒欧洲政务与外交在线安全扫描页诱骗运行恶意脚本

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒波兰网警或乌克兰外交部的网页及Office文档界面中，被“在线病毒安全扫描”提示或政务主题诱饵诱导，下载运行伪装扫描器的恶意批处理或启用宏执行远控脚本。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：波兰 / 乌克兰 / 欧洲多国 ｜ **时间**：`2023-03`
- **核心摘要**：Winter Vivern（UAC-0114）仿冒波兰网警及乌克兰外交部网站搭建虚假“在线防病毒/安全扫描”页面，并配合主题表格诱饵，诱骗欧洲政军人员下载运行伪装扫描器的恶意批处理或启用宏加载远控。

## 2. 端侧用户诱导行为链（四步法）

1. 注册高仿波兰网警与乌克兰外交部域名的网页并投递政务主题钓鱼诱饵 → 2. 受害者访问假政务页看到“在线防病毒扫描”提示或打开恶意Excel文档 → 3. 轻信官方标识下载运行伪装扫描器的批处理脚本或启用宏 → 4. 通过PowerShell从远端拉取恶意载荷窃取政务与外交敏感文件

## 3. 一手通报与诱骗话术原话

> Run the official online antivirus security scanner to verify your system before accessing government documents.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

限制终端普通用户执行来自互联网下载目录的批处理及PowerShell脚本，并在网关拦截高仿政务域名。

## 5. 一手核验信源

1. [SentinelOne: Winter Vivern | Uncovering a Wave of Global Espionage](https://www.sentinelone.com/labs/winter-vivern-uncovering-a-wave-of-global-espionage/)
2. [Proofpoint: Winter Vivern Uses Zimbra Vulnerability to Target NATO Email](https://www.proofpoint.com/us/blog/threat-insight/exploitation-dish-best-served-cold-winter-vivern-uses-known-zimbra-vulnerability)
