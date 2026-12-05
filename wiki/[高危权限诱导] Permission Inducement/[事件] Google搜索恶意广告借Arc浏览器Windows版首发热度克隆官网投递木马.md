---
title: "[事件] Google搜索恶意广告借Arc浏览器Windows版首发热度克隆官网投递木马"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球桌面浏览器用户"
date: "2024-05"
ui_self_check: "受害者在Google搜索点击置顶广告进入的高仿Arc浏览器官网下载界面，被首发尝鲜下载按钮诱导下载并运行木马化安装程序导致凭据与金融数据被窃。"
tags:
  - "Hop-53A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Google搜索恶意广告借Arc浏览器Windows版首发热度克隆官网投递木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在Google搜索点击置顶广告进入的高仿Arc浏览器官网下载界面，被首发尝鲜下载按钮诱导下载并运行木马化安装程序导致凭据与金融数据被窃。

## 1. 事件摘要与核心载体
香港电脑保安事故协调中心（HKCERT）等机构发布警报：黑产紧抓热门网红浏览器 Arc 推出 Windows 正式版的市场热度，大举投放 Google 搜索赞助商广告，将尝鲜用户重定向至像素级克隆官网（如拼写近似域名），诱导点击下载捆绑远控与信息窃密木马的伪装安装包。

## 2. 端侧交互行为链（4 阶段）
1. 围绕“Arc browser Windows”首发关键词批量投放置顶 Google 搜索赞助商广告 → 2. 点击广告经跳板重定向至 1:1 复刻官方视觉的假 Arc 浏览器下载落地页 → 3. 用户点击“Download Arc for Windows”下载并双击运行木马化安装器 → 4. 释放信息窃密木马与远控载荷盗取浏览器保存密码及金融会话。

## 3. 权威披露原话与界面诱骗信号
> a new Google Ads malvertising campaign targeting the launch of the Arc web browser for Windows, which is tricking people into downloading trojanized installers.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器对热门新发布软件的搜索广告落地页执行域名注册时长与官方主体交叉比对，拦截捆绑高熵载荷与远程脚本拉取行为的伪装安装器。

## 5. 权威一手信源
- [HKCERT Security Bulletin: Google Ads Malvertising Targets Arc Browser Launch](https://www.hkcert.org/security-bulletin/malware-alert-google-ads-malvertising-campaign-targets-arc-browser-s-windows-launch-malware-alert_20240527)
