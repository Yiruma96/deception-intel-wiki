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
- [[samples/[sample] APT_VShell_20261206_GoGarble_x86_64_HistfileDel_3e327ad5|VShell APT 2026-12-06 macOS x86_64 Go 远控实样（Garble 包名混淆 + HISTFILE=/tmp/.del 反取证 + 115[.]89[.]98[.]94）]]（`3e327ad58e77`，`macOS`，永久落盘验证）
- [[samples/[sample] APT_UNC5174_Snowlight_ARM64_MachO_Loader_202611_b4507d1d|UNC5174 Snowlight（2026-11 33KB ARM64 Mach-O macOS 极简原生 C2 加载器实样）]]（`b4507d1dbf43`，`macOS`，永久落盘验证）
- [[samples/[sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e|[sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64超轻WebSocket阶段加载器ws_stager_darwin_arm64：34.6KB精简Ad-Hoc内存加载远控跳板）]]（`sha256:8fed438ede57` · 本地实样已落盘）
- [[samples/[sample] APT_VShell_2026Dec_macOS_ARM64_Implant_68112aee|[sample] APT_VShell_2026Dec_macOS_ARM64_Implant_68112aee（2026-12-06 最新macOS ARM64 VShell跨平台后门实样：5.77MB无签名Go/Apple框架后门+LaunchAgents持久化+双架构同源投放）]]（`sha256:68112aee7694` · 本地实样已落盘）
- [[samples/[sample] APT_VShell_2026Dec_macOSGoImplant_48ae1400|[sample] APT_VShell_2026Dec_macOSGoImplant_48ae1400（2026-12-06最新活跃VShell macOS Go远控后门7.5MB：LaunchAgents驻留与182.16.98.90 C2实样）]]（`sha256:48ae14001241` · 本地实样已落盘）
- [[[sample] VShell_macOS_ARM64_45232ead]] — 2026-12-06 捕获的 7.36 MB Apple Silicon 原生 Go 语言 VShell 后门（`vshell_182_16_98_90_m64`），Ad-Hoc 临时签名（`a.out`），静态链接 `Security.framework` 并内建 `/Library/LaunchAgents/` 持久化安装与 `ChaCha20-Poly1305`/TLS 加密远控通道。
