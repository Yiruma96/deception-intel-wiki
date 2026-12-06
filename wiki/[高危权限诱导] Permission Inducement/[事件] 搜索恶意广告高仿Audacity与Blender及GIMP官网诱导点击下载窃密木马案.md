---
title: "[事件] 搜索恶意广告高仿Audacity与Blender及GIMP官网诱导点击下载窃密木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-01"
hop: "Hop-69B"
ui_self_check: "受害者在搜索引擎检索开源创作软件时点击排名第一的仿冒广告，进入外观与正版官网一致的克隆页面并点击醒目下载按钮，将经空字节填充增肥的窃密木马当作正版安装包双击运行。"
---

# [事件] 搜索恶意广告高仿Audacity与Blender及GIMP官网诱导点击下载窃密木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在搜索引擎检索开源创作软件时点击排名第一的仿冒广告，进入外观与正版官网一致的克隆页面并点击醒目下载按钮，将经空字节填充增肥的窃密木马当作正版安装包双击运行。

## 1. 事件摘要与核心载体
攻击者购买针对Audacity、Blender与GIMP等开源创作软件的搜索广告，展示正版名称却导向克隆官网，用户点击下载按钮即下发填充至数百兆字节以规避杀软扫描的伪装安装包，运行后释放Vidar等窃密木马。

## 2. 端侧交互行为链（4 阶段）
1. 搜索开源音视频与图像创作软件点击置顶仿冒赞助广告 → 2. 进入视觉一比一复刻的高仿官网点击醒目下载按钮 → 3. 下载经零字节填充至数百兆的伪装安装程序并双击运行 → 4. 规避体积扫描并执行Vidar窃密木马外传浏览器凭据与钱包

## 3. 权威披露原话与界面诱骗信号
> the adverts appear at the top of the search results and lead to a website mimicking the legitimate Blender website. Clicking the download button serves Vidar Stealer.

## 4. 3B Agent 端侧防御与检测要点
下载开源软件时核对项目官方代码仓库入口，端侧切勿仅凭安装包体积庞大而豁免查杀，需校验二进制签名与释放行为。

## 5. 权威一手信源
- [Fake Software Malvertising Spreads IcedID and Infostealers - HP Wolf Security](https://threatresearch.ext.hp.com/adverts-mimicking-popular-software-leads-to-malware/)
- [Rogue GIMP Google Ad Pushed Info-Stealer Malware Through Website Replica - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/rogue-gimp-google-ad-pushed-info-stealer-malware-through-website-replica)
