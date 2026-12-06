---
title: "[事件] Autolycos社媒广告导流假相机键盘诱导短信权限增值扣费案"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球"
date: "2022-07"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] Autolycos社媒广告导流假相机键盘诱导短信权限增值扣费案

## 0. §四.4 界面诱骗一句话自检

> 受害者经Facebook/Instagram广告安装假相机与键盘应用后，在应用初始化界面被功能启用话术诱导授予短信读取权限，导致后台隐蔽访问付费增值页并截获确认短信完成扣费。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球 ｜ **时间**：`2022-07`
- **核心摘要**：Evina披露Autolycos通过大量Facebook与Instagram广告推广8款Play商店相机与键盘应用，累计下载超300万次。应用借美化功能界面诱导用户授予短信读取权限，后台隐蔽访问付费增值页完成扣费。

## 2. 端侧用户诱导行为链（四步法）

1. 投放大量社媒信息流广告导流下载Play商店假相机与键盘 → 2. 应用界面以功能初始化为由诱导授予短信读取权限 → 3. 后台通过远端浏览器隐蔽访问付费增值服务URL → 4. 窃取确认短信静默完成高价订阅扣费

## 3. 一手通报与诱骗话术原话

> The cybercriminals behind Autolycos are using Facebook pages and running ads on Facebook and Instagram to promote the malware.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应警惕社媒广告导流的轻量美化类应用在首次启动时索要短信读取权限，并结合应用权限最小化策略实时拦截异常授权。

## 5. 一手核验信源

1. [Google Boots Multiple Malware-laced Android Apps from Marketplace - Threatpost](https://threatpost.com/google-boots-malware-marketplace/180241/)
2. [Google Play Store 中再現惡意軟體，下載次數達300 萬次 - TWCERT/CC](https://www.twcert.org.tw/newepaper/cp-96-6311-9d46a-3.html)
