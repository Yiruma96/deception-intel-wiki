---
title: "[事件] 劫持社媒主页仿冒AI修图工具下载页投放Lumma窃密木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2024-08"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 劫持社媒主页仿冒AI修图工具下载页投放Lumma窃密木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在被劫持改名的摄影社媒付费广告及高仿热门AI修图工具下载网页上，被“免费AI修图桌面版”宣传诱导下载并安装伪装软件，实则部署远控工具与Lumma Stealer窃密。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2024-08`
- **核心摘要**：攻击者劫持摄影类社媒主页并改名仿冒热门AI修图工具，借付费广告引流至高仿官网下载页，诱骗用户安装伪装成AI修图软件的远控工具，进而投放Lumma Stealer窃密。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者通过钓鱼窃取摄影类Facebook专页管理权限，将其改名伪装成热门AI图片编辑工具官方主页 → 2. 投放付费广告推广指向高仿AI修图官网下载页的贴文 → 3. 受害者在下载区被诱导安装伪装为AI修图软件的ITarian终端管理工具 → 4. 攻击者借该远控工具在后台执行Lumma Stealer，大肆窃取浏览器数据、密码库与加密钱包文件

## 3. 一手通报与诱骗话术原话

> Once the attacker gains control of the page, ads are posted promoting the AI photo editor, leading victims to download an endpoint management utility disguised as the photo editor.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿通过社交媒体付费广告下载来历不明的免费AI修图或桌面工具，安装前应核验软件发行商名称与官方渠道一致性。

## 5. 一手核验信源

1. [Social Media Malvertising Campaign Promotes Fake AI Editor Website for Credential Theft - Trend Micro](https://www.trendmicro.com/en_us/research/24/h/malvertising-campaign-fake-ai-editor-website-credential-theft.html)
