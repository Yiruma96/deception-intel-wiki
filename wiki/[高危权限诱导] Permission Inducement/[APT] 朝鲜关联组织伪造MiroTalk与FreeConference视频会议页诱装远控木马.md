---
title: "[APT] 朝鲜关联组织伪造MiroTalk与FreeConference视频会议页诱装远控木马"
schema_version: "2.3"
entry_type: "APT"
hop: "Hop-53A"
category: "[高危权限诱导] Permission Inducement"
is_apt: true
region: "全球科技与Web3求职者"
date: "2024-10"
ui_self_check: "受害者在假猎头发送的仿冒MiroTalk或FreeConference在线视频面试网页及客户端登录界面，被“远程技术面试需下载专属桌面会议客户端登录”话术诱导，下载运行跨平台伪装安装包感染BeaverTail与InvisibleFerret。"
tags:
  - "Hop-53A"
  - "APT"
  - "UI诱骗合标"
---

# [APT] 朝鲜关联组织伪造MiroTalk与FreeConference视频会议页诱装远控木马

## 0. §四.4 界面诱骗一句话自检
> 受害者在假猎头发送的仿冒MiroTalk或FreeConference在线视频面试网页及客户端登录界面，被“远程技术面试需下载专属桌面会议客户端登录”话术诱导，下载运行跨平台伪装安装包感染BeaverTail与InvisibleFerret。

## 1. 事件摘要与核心载体
Unit 42 与 Group-IB 披露朝鲜 Contagious Interview 行动的界面诱骗变种：假招聘官在面试阶段向求职者发送自建高仿 MiroTalk 或 FreeConference 视频会议链接，提示浏览器受限诱导下载 Qt 跨平台编译的 MSI/DMG 客户端；运行后前台弹出逼真会议登录框，后台搜刮 13 款加密钱包并拉取 Python 部署 InvisibleFerret。

## 2. 端侧交互行为链（4 阶段）
1. 假 HR 在求职平台接洽开发者邀约视频面试并发送自建仿冒会议室链接 → 2. 高仿 MiroTalk/FreeConference 网页提示需下载桌面客户端入会下发 MSI/DMG → 3. 启动后桌面弹出逼真的会议账号登录图形窗口维持正常软件假象 → 4. 后台静默遍历浏览器密码与 13 款加密钱包扩展并部署 InvisibleFerret 后门。

## 3. 权威披露原话与界面诱骗信号
> threat actors set up fake video conferencing websites imitating MiroTalk and FreeConference. Attackers lured targets into downloading conference call installers embedded with BeaverTail malware.

## 4. 3B Agent 端侧防御与检测要点
核验视频会议域名与安装包代码签名，对首次启动展示登录框同时后台批量读取 MetaMask/Phantom/Rabby 扩展目录并静默下载便携式 Python 的行为实时阻断。

## 5. 权威一手信源
- [Unit 42: DPRK Lures Job Seekers via Fake MiroTalk & FreeConference Apps](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
- [Group-IB: APT Lazarus BeaverTail Video Calls Campaign](https://www.group-ib.com/blog/apt-lazarus-python-scripts/)
