---
title: "[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留"
category: APT攻击
tags: [APT攻击, VShell, Go远控, macOS, ARM64, LaunchAgents, 后渗透]
created: 2026-12-06
updated: 2026-12-06
---

# [APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留

## 1. 威胁背景与活动脉络
VShell 是一款以 Go 语言编写的跨平台内存/轻量远控框架（在多起 UNC5174 及亚太/全球定向入侵行动中被观测用于 Linux 与 macOS 终端持久化控制），支持加密通信、交互式 Shell、端口转发与系统服务驻留。2026 年末在野样本持续出现针对 Apple Silicon（ARM64）原生编译的 Ad-Hoc 临时签名载荷。

## 2. 端侧检测切入点
- **SG 静态特征**：无合法 Apple Developer ID 公证（Ad-Hoc `a.out` 标识）的大型 Go Mach-O 可执行文件，静态链接 `Security.framework` 与 `CoreFoundation` 并内含 `/Library/LaunchAgents/` 持久化及服务安装提示串。
- **HSDR 行为监控**：拦截未签名/临时签名进程写入 `LaunchAgents` 持久化项及非常规长连接外联。

### 实测在野样本逆向剖析（直接挂载）
- [[[sample] VShell_macOS_ARM64_45232ead]] — 2026-12-06 捕获的 7.36 MB Apple Silicon 原生 Go 语言 VShell 后门（`vshell_182_16_98_90_m64`），Ad-Hoc 临时签名（`a.out`），静态链接 `Security.framework` 并内建 `/Library/LaunchAgents/` 持久化安装与 `ChaCha20-Poly1305`/TLS 加密远控通道。
