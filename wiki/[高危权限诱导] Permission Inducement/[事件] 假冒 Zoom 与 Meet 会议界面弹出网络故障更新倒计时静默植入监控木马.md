---
title: "[事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-62B"
region: "Global"
date: "2026-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62B"
  - "端侧界面诱骗"
---

# [事件] 假冒 Zoom 与 Meet 会议界面弹出网络故障更新倒计时静默植入监控木马

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿Zoom/Google Meet会议网页中被硬编码的“Network Issue”故障弹窗与更新倒计时诱导运行自动下载的伪装MSI安装包，隐身植入Teramind监控代理。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62B` ｜ **活跃地区**：Global ｜ **时间**：`2026-02`
- **核心摘要**：攻击者搭建仿冒 Zoom 与 Google Meet 的会议网页，播放循环人声并在画面硬编码无法关闭的“Network Issue”故障告警，随即弹出客户端更新倒计时自动下载伪装 MSI 安装包，诱使受害者运行后以隐身模式静默植入 Teramind 监控代理。

## 2. 端侧用户诱导行为链（四步法）

1. 点击伪造会议邀请链接进入高仿 Zoom/Meet 页面 → 2. 画面循环播放语音并弹出硬编码“网络故障”告警 → 3. 提示版本过旧并倒计时自动下载伪装 MSI 安装包 → 4. 运行后以 TMSTEALTH 隐身模式静默植入远程监控代理

## 3. 一手通报与诱骗话术原话

> A permanent 'Network Issue' warning is displayed over the main video tile.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

策略层禁止从浏览器下载目录直接执行未校验签名的 MSI 安装包，并提示用户始终通过本机已安装的官方会议客户端加入会议。

## 5. 一手核验信源

1. [Fake Zoom meeting "update" silently installs unauthorized version of monitoring tool abused by cybercriminals to spy on victims - Malwarebytes](https://www.malwarebytes.com/blog/scams/2026/02/fake-zoom-meeting-update-silently-installs-surveillance-software)
2. [Fake Zoom and Google Meet scams install Teramind: A technical deep dive - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/02/fake-zoom-and-google-meet-scams-install-teramind-a-technical-deep-dive)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51|[sample] macOS_FakeMicrosoftTeams_2025May_EnterpriseDMG_7ccf7d51（2025-05-12 仿微软企业会议客户端MicrosoftTeams.dmg：4.74MB无公证DMG体积不足正版3%瞄准企业Mac办公网）]]（`sha256:7ccf7d51c42b` · 本地实样已落盘）
- [[samples/[sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f|[sample] macOS_OverLord_FakeZoomMeetings_40MB_ARM64Go_7878031f（OverLord仿ZoomMeetings 40.4MB ARM64 Go实样：Ad-Hoc a.out签名+大体积Go后门针对Apple Silicon会议社工投毒）]]（`sha256:7878031f2bd9` · 本地实样已落盘）
- [[[sample] WebLure_FakeZoomDropboxMSI_873011c1]] — 2026-07-08 捕获的 5.4 KB 高仿视频会议拦截页 `zoom-update.html`，谎称“当前 Zoom 版本过旧不支持安全连接、必须升级 6.5.1 补丁才能入会”，加载 2 秒后自动切换进度条并从合法 **Dropbox** 直链下载 `Zoomupdateinstaller.msi`。
