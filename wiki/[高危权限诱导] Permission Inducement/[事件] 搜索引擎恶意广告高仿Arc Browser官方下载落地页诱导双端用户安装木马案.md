---
title: "[事件] 搜索引擎恶意广告高仿Arc Browser官方下载落地页诱导双端用户安装木马案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-05"
hop: "Hop-69B"
ui_self_check: "受害者在搜索新版Arc浏览器时点击展示官方图标的置顶搜索广告，在复刻官方视觉的高仿下载落地页上点击下载按钮并运行伪装安装器，导致在安装真浏览器的同时后台植入木马。"
---

# [事件] 搜索引擎恶意广告高仿Arc Browser官方下载落地页诱导双端用户安装木马案

## 0. §四.4 界面诱骗一句话自检
> 受害者在搜索新版Arc浏览器时点击展示官方图标的置顶搜索广告，在复刻官方视觉的高仿下载落地页上点击下载按钮并运行伪装安装器，导致在安装真浏览器的同时后台植入木马。

## 1. 事件摘要与核心载体
借势Arc Browser推出Windows版本热潮，攻击者在搜索引擎投放带官方标志的恶意赞助广告，将Windows与macOS用户重定向至高仿下载落地页，前台调用正版安装程序降低戒心，后台拉取多阶段窃密与远控载荷。

## 2. 端侧交互行为链（4 阶段）
1. 搜索新晋热门浏览器触发带官方标识的恶意搜索赞助广告 → 2. 跳转复刻官方设计的高仿下载落地页诱导点击下载按钮 → 3. 用户双击运行捆绑正版诱饵的木马化安装程序 → 4. 前台展示正常浏览器安装流程并在后台拉取窃密与远控载荷

## 3. 权威披露原话与界面诱骗信号
> We observed an ad campaign impersonating the Arc browser that looks entirely legitimate with official logo and website.

## 4. 3B Agent 端侧防御与检测要点
尝鲜热门桌面软件时应跳过搜索引擎顶部的赞助商链接并核对真实域名，端侧监控安装程序后台拉取外部云存储载荷与异常进程注入行为。

## 5. 权威一手信源
- [Threat actors ride the hype for newly released Arc browser | ThreatDown](https://www.threatdown.com/blog/threat-actors-ride-the-hype-for-newly-released-arc-browser/)
