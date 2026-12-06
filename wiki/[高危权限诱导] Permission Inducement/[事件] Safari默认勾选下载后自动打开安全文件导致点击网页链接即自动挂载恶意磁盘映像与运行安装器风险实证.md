---
title: "[事件] Safari默认勾选下载后自动打开安全文件导致点击网页链接即自动挂载恶意磁盘映像与运行安装器风险实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-90A"
ui_self_check: "macOS用户在Safari浏览钓鱼或恶意广告页面误点下载链接后，无需去下载栏手动双击，系统即自动解压归档、挂载磁盘映像或直接拉起Installer安装向导窗口诱导下一步点击。"
---

# [事件] Safari默认勾选下载后自动打开安全文件导致点击网页链接即自动挂载恶意磁盘映像与运行安装器风险实证

## 0. §四.4 界面诱骗一句话自检
> macOS用户在Safari浏览钓鱼或恶意广告页面误点下载链接后，无需去下载栏手动双击，系统即自动解压归档、挂载磁盘映像或直接拉起Installer安装向导窗口诱导下一步点击。

## 1. 事件摘要与核心载体
CIS macOS安全基线与终端安全审计指出，Safari浏览器出厂默认启用AutoOpenSafeDownloads（下载后打开“安全”文件）配置，将ZIP压缩包、DMG磁盘映像与PKG安装包等归入自动打开范畴；黑产在伪造更新与ClickFix/DMG战役中广泛利用该默认行为，使Mac用户仅在网页发生一次点击即自动完成解压挂载并将伪装安装向导或去隔离终端脚本直接推至桌面前台，大幅缩短端侧诱骗转化路径。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼落地页或广告脚本针对Safari访客触发包含DMG映像、PKG向导或嵌套归档的下载流 → 2. Safari依据默认开启的AutoOpenSafeDownloads规则自动调用系统工具解压并挂载镜像 → 3. 无需用户二次去下载目录查找点击，桌面自动弹出定制安装向导或拖拽指引窗口 → 4. 结合前置紧迫话术顺势诱导用户在自动弹出的安装器或设置窗口中输入密码放行载荷

## 3. 权威披露原话与界面诱骗信号
> Safari enables Open 'safe' files after downloading (AutoOpenSafeDownloads) by default, automatically unpacking archives, mounting disk images, or launching installer packages immediately after download without manual user confirmation.

## 4. 3B Agent 端侧防御与检测要点
端侧安全基线应辅助用户或企业策略显式禁用Safari的AutoOpenSafeDownloads自动打开开关，并由HSDR对浏览器下载后自动触发hdiutil挂载或Installer拉起的会话加强弹窗核验。

## 5. 权威一手信源
- [CIS macOS Safari Benchmark: Disable Open 'Safe' Files After Downloading](https://www.tenable.com/audits/items/CIS_MacOS_Safari_Benchmark_v2.0.0_L1.audit:d6dc9ac5b11bbc6b922187f961d4a245)
- [macOS Tahoe Security Hardening: Disabling AutoOpenSafeDownloads and Enforcing LSQuarantine](https://medium.com/macoclock/part-7-the-32-terminal-commands-that-shape-macos-tahoe-to-fit-your-hand-62052843ff74)
