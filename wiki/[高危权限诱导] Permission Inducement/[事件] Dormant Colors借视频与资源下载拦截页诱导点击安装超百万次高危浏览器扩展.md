---
title: "[事件] Dormant Colors借视频与资源下载拦截页诱导点击安装超百万次高危浏览器扩展"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-56B"
category: "[高危权限诱导] Permission Inducement"
is_apt: false
region: "全球超百万Chrome与Edge用户"
date: "2022-10"
ui_self_check: "受害者在广告重定向的视频播放或文件下载前置拦截页及浏览器扩展确认框界面，被“须先添加官方辅助扩展方可继续观看或下载”话术诱导，点击“添加扩展程序”授予全站数据读写权限。"
tags:
  - "Hop-56B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] Dormant Colors借视频与资源下载拦截页诱导点击安装超百万次高危浏览器扩展

## 0. §四.4 界面诱骗一句话自检
> 受害者在广告重定向的视频播放或文件下载前置拦截页及浏览器扩展确认框界面，被“须先添加官方辅助扩展方可继续观看或下载”话术诱导，点击“添加扩展程序”授予全站数据读写权限。

## 1. 事件摘要与核心载体
Guardio Labs 与 Malwarebytes 披露感染超百万台终端的 Dormant Colors 恶意扩展战役（含 30 余款伪装配色与样式工具的 Chrome/Edge 扩展）：当用户点击视频或资源下载时重定向至拦截页谎称“必须先安装扩展解锁”，诱导在官方商店点击确认授予全站读写权限，随后经侧载脚本静默劫持搜索结果与上万家电商站点会话。

## 2. 端侧交互行为链（4 阶段）
1. 在视频播放或资源下载站通过广告重定向弹出“需安装插件继续”前置拦截页 → 2. 自动跳转 Chrome/Edge 官方应用商店并唤起浏览器原生“添加扩展”授权框 → 3. 用户为解锁当前下载点击确认并授予访问修改全部网站数据的高危权限 → 4. 空壳扩展经跳转页静默侧载恶意指令劫持搜索流量与电商返利。

## 3. 权威披露原话与界面诱骗信号
> If a site visitor attempts to download what an ad offers or watch a video stream, they are redirected to a page informing them they need to download an extension first.

## 4. 3B Agent 端侧防御与检测要点
端侧监控由视频/下载拦截页直接跳转触发的浏览器扩展安装事件，对功能描述为简单配色/小工具却声明 `<all_urls>` 全站读写权限的扩展强阻断。

## 5. 权威一手信源
- [Guardio Labs: Dormant Colors Campaign With Over 1M Extensions Installed](https://guard.io/labs/dormant-colors-live-campaign-with-over-1m-data-stealing-extensions-installed)
- [Malwarebytes: Dormant Colors Browser Hijackers Analysis](https://www.malwarebytes.com/blog/news/2022/10/report-popular-yet-harmful-browser-hijackers-could-be-used-for-more-nefarious-tasks)
