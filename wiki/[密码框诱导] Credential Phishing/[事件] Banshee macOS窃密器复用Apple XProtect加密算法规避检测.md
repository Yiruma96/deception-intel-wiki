---
title: "[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2025-01"
tactics: ["Defense Evasion", "Credential Access"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测

## 1. 事件摘要与核心载体
Elastic 与 Check Point Research（2025 年 1 月）披露，macOS 窃密器 Banshee 在源码泄露后演化出新变种，竟窃取并复用苹果自带 XProtect 引擎的字符串加密算法以规避静态检测，通过钓鱼站与恶意 GitHub 仓库分发并弹出假密码框搜刮 6 大浏览器与近百款扩展。

## 2. 端侧交互行为链（4 阶段）
1. 经钓鱼页或预热多周的恶意 GitHub Release 分发虚假 DMG 安装包 → 2. 运行时调用窃自 XProtect 的算法动态解密关键字符串规避静态查杀 → 3. 弹出 `osascript` 假密码框并经 `dscl` 校验保存明文口令解锁钥匙串 → 4. 窃取主流浏览器、百款插件、加密钱包与本地文件回传。

## 3. 权威披露原话与诱骗信号
> One notable difference between the leaked source code and the version discovered by Check Point Research is the use of a string encryption algorithm. This algorithm is the same as Apple uses in its Xprotect antivirus engine for MacOS.

## 4. 3B Agent 端侧防御与检测要点
不依赖单一静态字符串特征，而是在运行期捕获“未公证程序 + 假密码框 + `dscl` 口令校验 + 批量读取浏览器与钥匙串目录”的行为不变量。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `Banshee` / `install_setup_v1.2.0.dmg` | `5aac4d558554a895...` | 30 秒高频重弹假 `System Preferences` 更新密码框 + 主动静音掩护（`output muted`）+ 本机 `dscl` 验密 + `tccutil reset` 与 2026-12 新变体 | [查看完整逆向](./samples/%5Bsample%5D%20Banshee_install_setup_5aac4d55.md) |

## 5. 权威一手信源
- [Check Point Research: Banshee Stealer Stole Code From macOS XProtect](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/)
- [Elastic Security Labs: Deconstructing BANSHEE Infostealer](https://www.elastic.co/security-labs/threat-command/beyond-the-wail)
- [Banshee (`Chrome_6.53` / `f3309b78`) — 2026-12-03 仿冒Chrome Ad-Hoc双架构极简Mach-O全密文窃密器实测逆向](samples/[sample]%20Banshee_Chrome653_MachO_f3309b78.md)
- [[[sample] Banshee_RustStealer_dea72cdd]] — 2025-12-15 捕获的 Rust 原生重构 ARM64 macOS 窃密器 `crypto-win`（576 KB，Ad-Hoc 标识 `mac_os_stealer-0063b5638896729d`），覆盖 8 款主流浏览器凭据库与 7 款加密钱包，集成 VM/调试器检测与 `killall` 解锁数据库机制。
- [[[sample] MacStealer_RustEguiHeartbreaker_6bdf42a5]] — 7.53 MB Apple Silicon 原生 Rust 窃密器（Ad-Hoc 标识 `heartbreaker-e2c97a640967e3f6`），基于 GPU 即时模式绘图库 **`egui`** 自绘前端界面（无标准 AppKit 控件树），同时集成浏览器/钱包窃密与 LaunchAgents 驻留，直接印证端侧需要按需模态视觉/OCR（Tier-2）兜底自绘 UI。
