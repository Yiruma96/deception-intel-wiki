---
title: "[事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-04"
hop: "Hop-82A"
ui_self_check: "受害者在伪装办公软件弹出的带系统偏好设置齿轮系统图标原生密码输入框界面，被系统偏好设置需要访问权限的话术欺骗，诱导输入本机管理员开机密码并授予钥匙串解锁权限。"
---

# [事件] Atomic macOS Stealer伪装办公设计软件借原生系统设置密码框循环索密案

## 0. §四.4 界面诱骗一句话自检
> 受害者在伪装办公软件弹出的带系统偏好设置齿轮系统图标原生密码输入框界面，被系统偏好设置需要访问权限的话术欺骗，诱导输入本机管理员开机密码并授予钥匙串解锁权限。

## 1. 事件摘要与核心载体
Atomic窃密木马伪装热门办公与设计软件磁盘映像，启动后调用带隐藏输入参数的osascript原生框循环索密，经dscl验密后解锁钥匙串。

## 2. 端侧交互行为链（4 阶段）
1. 挂载伪装办公设计软件的磁盘映像并启动应用程序 → 2. 弹出带系统设置齿轮系统图标的osascript隐藏密码框索密 → 3. 后台调用dscl循环校验本机密码直至正确否则无限重弹 → 4. 解锁登录钥匙串并打包窃取浏览器凭据与加密货币钱包

## 3. 权威披露原话与界面诱骗信号
> MacOS wants to access System Preferences You entered invalid password. Please enter your password.

## 4. 3B Agent 端侧防御与检测要点
关联监控osascript隐藏输入参数调用与紧随其后的dscl本地目录密码验证异常进程链。

## 5. 权威一手信源
- [Atomic Stealer | Threat Actor Spawns Second Variant of macOS Malware Sold on Telegram - SentinelOne](https://www.sentinelone.com/blog/atomic-stealer-threat-actor-spawns-second-variant-of-macos-malware-sold-on-telegram/)
- [From Amos to Poseidon | A SOC Team's Guide to Detecting macOS Atomic Stealers 2024 - SentinelOne](https://www.sentinelone.com/blog/from-amos-to-poseidon-a-soc-teams-guide-to-detecting-macos-atomic-stealers-2024/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf|[sample] macOS_FakeSafari652_2024Dec_10MBBrowserUpdateDMG_748581bf（2024-12-17 仿苹果原生Safari浏览器更新Safari_6.52.dmg：10.7MB无公证DMG违背Safari仅随系统更新铁律）]]（`sha256:748581bf2586` · 本地实样已落盘）
- [[samples/[sample] macOS_FakeAdobeDownloader_2025Jan_DMG_1dbf354d|[sample] macOS_FakeAdobeDownloader_2025Jan_DMG_1dbf354d（2025-01-20 仿Adobe官方下载器Adobe.Downloader.dmg：3.34MB无公证DMG诱骗设计创意人员绕过Gatekeeper）]]（`sha256:1dbf354dc194` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530|[sample] macOS_AMOS_ClearFake_CompromisedSiteUpdateDMG_a40d6530（ClearFake水坑跨平台分流AMOS实样Update.dmg：1.91MB假浏览器更新磁盘映像诱导Mac访客挂载窃密）]]（`sha256:a40d65307e67` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654|[sample] macOS_AMOS_2025May_FakeGoogleChrome7262_DMG_0fd29654（2025-05-20 AMOS仿Chrome浏览器Google_Chrome_7.26.2.dmg：虚构版本号+1.23MB无公证DMG诱骗更新窃密）]]（`sha256:0fd29654721c` · 本地实样已落盘）
