---
title: "[APT] MuddyWater关联DCHSpy伪装反审查免费应用EarthVPN与ComodoVPN诱导授权窃密案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "伊朗与中东及全球"
date: "2025-07"
hop: "Hop-87A"
ui_self_check: "记者与活动人士在电报频道看到宣称突破封锁的HideVPN、EarthVPN或ComodoVPN下载页，侧载启动并批准网络与存储相机权限后WhatsApp消息被打包加密外传。"
---

# [APT] MuddyWater关联DCHSpy伪装反审查免费应用EarthVPN与ComodoVPN诱导授权窃密案

## 0. §四.4 界面诱骗一句话自检
> 记者与活动人士在电报频道看到宣称突破封锁的HideVPN、EarthVPN或ComodoVPN下载页，侧载启动并批准网络与存储相机权限后WhatsApp消息被打包加密外传。

## 1. 事件摘要与核心载体
Lookout披露伊朗关联组织MuddyWater在Telegram频道以反对审查的波斯语和英语宣传话术推广伪装虚拟专网应用HideVPN、EarthVPN与ComodoVPN（冒充加拿大和罗马尼亚服务商），诱导记者与目标群体从独立落地页下载安装并授予VpnService、存储与相机录音权限，后台部署DCHSpy监控模块通过SFTP窃取聊天与照片。

## 2. 端侧交互行为链（4 阶段）
1. 在Telegram频道发布反审查宣传导流至伪造的EarthVPN与ComodoVPN独立下载落地页 → 2. 目标下载侧载伪装虚拟专网应用并在启动首屏批准网络隧道及存储音视频权限 → 3. 前台维持简易免费加速器连接界面掩护后台DCHSpy间谍载荷初始化 → 4. 搜刮即时通讯数据、通话录音与相册并用C2下发密码压缩通过SFTP上传

## 3. 权威披露原话与界面诱骗信号
> MuddyWater leveraged a malicious VPN app that was distributed via Telegram, advertising HideVPN, EarthVPN and ComodoVPN to lure activists and journalists into installing the DCHSpy Android surveillanceware.

## 4. 3B Agent 端侧防御与检测要点
利用page-tagger识别冒用海外随机商户地址的山寨VPN下载落地页，结合SG + HSDR拦截免费VPN应用越权读取通讯录相册及建立SFTP外传通道。

## 5. 权威一手信源
- [Lookout Discovers MuddyWater Leveraging DCHSpy For Israel-Iran Conflict](https://www.lookout.com/threat-intelligence/article/lookout-discovers-iranian-dchsy-surveillanceware)
