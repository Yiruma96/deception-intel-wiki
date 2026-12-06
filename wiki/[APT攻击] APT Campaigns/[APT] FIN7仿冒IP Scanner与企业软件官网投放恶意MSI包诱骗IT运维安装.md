---
title: "[APT] FIN7仿冒IP Scanner与企业软件官网投放恶意MSI包诱骗IT运维安装"
category: "[APT攻击] APT Campaigns"
prefix: "[APT]"
hop: "Hop-66B"
region: "美国 / 欧洲 / 全球企业"
date: "2024-07"
created: "2026-12-06"
tags:
  - "APT攻击"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] FIN7仿冒IP Scanner与企业软件官网投放恶意MSI包诱骗IT运维安装

## 0. §四.4 界面诱骗一句话自检

> 受害者在搜索引擎广告跳转的高仿Advanced IP Scanner或企业工具下载官网界面中，被官方一致的下载按钮与安装向导诱导，下载并双击运行携带恶意载荷的MSI安装包。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：美国 / 欧洲 / 全球企业 ｜ **时间**：`2024-07`
- **核心摘要**：FIN7架设高仿Advanced IP Scanner、AnyDesk等企业软件官网并借恶意广告导流，诱骗IT管理员下载运行恶意MSI安装包，静默部署Carbanak等远控并横向渗透内网。

## 2. 端侧用户诱导行为链（四步法）

1. 批量注册高仿Advanced IP Scanner与AnyDesk等软件域名并投放搜索广告 → 2. 企业IT运维搜索常用运维工具时误入高仿官网下载页面 → 3. 下载并双击运行伪装正版软件的恶意MSI安装程序 → 4. 在完成正常或伪装安装同时植入Carbanak等后门实施内网渗透

## 3. 一手通报与诱骗话术原话

> Download the latest free version of Advanced IP Scanner for Windows.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

企业运维工具应统一通过内部软件源分发，禁止直接从搜索引擎广告下载安装包并启用MSI应用白名单管控。

## 5. 一手核验信源

1. [Silent Push: Largest Group of FIN7 Domains Ever Found: 4,000+ IOFA](https://www.silentpush.com/blog/fin7/)
2. [Recorded Future: GrayAlpha Uses Diverse Infection Vectors to Deploy PowerNet Loader](https://www.recordedfuture.com/research/grayalpha-uses-diverse-infection-vectors-deploy-powernet-loader-netsupport-rat)
3. [Microsoft Security Blog: Financially motivated threat actors misusing App Installer](https://www.microsoft.com/en-us/security/blog/2023/12/28/financially-motivated-threat-actors-misusing-app-installer/)
