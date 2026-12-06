---
title: "[事件] macOS钓鱼木马操控Finder与AppleScript为系统原生终端及脚本编辑器伪造全盘访问与录屏等六类TCC授权案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球企业终端"
date: "2026-02"
hop: "Hop-101B"
ui_self_check: "Mac用户点击钓鱼载荷触发AppleScript脚本后，木马并未给自身申请隐私权限造成可疑应用名暴露，而是借Finder操纵系统状态为苹果官方签名的Terminal、osascript、Script Editor与bash代领全盘访问、屏幕录制、辅助功能与摄像头等六项TCC特权并藏身~/.nodes。"
---

# [事件] macOS钓鱼木马操控Finder与AppleScript为系统原生终端及脚本编辑器伪造全盘访问与录屏等六类TCC授权案

## 0. §四.4 界面诱骗一句话自检
> Mac用户点击钓鱼载荷触发AppleScript脚本后，木马并未给自身申请隐私权限造成可疑应用名暴露，而是借Finder操纵系统状态为苹果官方签名的Terminal、osascript、Script Editor与bash代领全盘访问、屏幕录制、辅助功能与摄像头等六项TCC特权并藏身~/.nodes。

## 1. 事件摘要与核心载体
Darktrace威胁研究团队深度拆解一起精巧规避应用身份审查的macOS AppleScript钓鱼行动：与直接以陌生木马自身名义弹窗索取隐私权限不同，该载荷不给自身二进制申请任何TCC权限，而是尝试通过受信系统组件Finder操纵TCC状态并为苹果官方签名的四大原生工具（`Terminal`、`osascript`、`Script Editor`与`bash`）批量获取完全磁盘访问（Full Disk Access）、屏幕录制（Screen Recording）、辅助功能（Accessibility）、摄像头、Apple Events自动化与输入监控（Input Monitoring）六大高危权限，随后将按CPU架构拉取的Base64二阶段载荷隐藏于`~/.nodes`目录，全程寄生在已获授权的苹果原生解释器进程名下执行窃密以继承其TCC通行证（尽管新版macOS在MDM纳管机上通过`tccd`完整性校验加强了防护，未纳管个人Mac仍面临极高借壳诱导风险）。

## 2. 端侧交互行为链（4 阶段）
1. 钓鱼邮件或网页诱导Mac用户触发首阶段AppleScript加载器，向C2请求并解码执行按芯片架构适配的Base64脚本 → 2. 避开以未知恶意程序名直接申请权限，转而针对苹果原生签名的`Terminal`、`osascript`、`Script Editor`与`bash`发起或伪造六大类TCC授权 → 3. 在本机创建隐藏目录`~/.nodes`存放后续恶意载荷，并通过已获全盘访问、录屏、辅助功能及输入监控特权的原生解释器代为拉起执行 → 4. 寄生于苹果官方签名工具进程树下静默截屏、记录按键、遍历受保护目录并向远端C2持续回传敏感资产

## 3. 权威披露原话与界面诱骗信号
> Darktrace分析报告指出，该macOS钓鱼木马不向自身授予TCC权限，而是专门为Terminal、osascript、Script Editor与bash等苹果官方签名二进制获取全盘访问、屏幕录制、辅助功能、摄像头、Apple Events及输入监控权限，并将二阶段载荷藏入~/.nodes借壳继承特权。

## 4. 3B Agent 端侧防御与检测要点
在端侧HSDR层对`Terminal`、`osascript`、`Script Editor`或`bash`从`~/.nodes`等用户隐藏点目录加载未签名脚本并并发调用录屏、按键监听与全盘敏感目录读取的“白利用借壳继承TCC”行为实施进程血缘溯源阻断。

## 5. 权威一手信源
- [AppleScript Abuse: Unpacking a macOS Phishing Campaign Inheriting TCC via Trusted Apple Binaries - Darktrace](https://www.darktrace.com/es/blog/applescript-abuse-unpacking-a-macos-phishing-campaign)
