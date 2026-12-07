---
title: "[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-37B"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球"
date: "2024-06"
tactics: ["Initial Access", "Credential Access"]
tags:
  - "Hop-37B"
  - "RealWorldCase"
---

# [事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发

## 1. 事件摘要与核心载体
Malwarebytes 与 Jamf 披露 Poseidon（由 RodStealer 演化）作为 AMOS 竞品大量投放恶意 Google Ads 仿冒 Arc 浏览器等热门软件，通过 DMG 背景图文诱导用户右键“打开”绕过 Gatekeeper，随后弹出假系统密码框窃取钥匙串、Bitwarden/KeePassXC 及 VPN 配置。

## 2. 端侧交互行为链（4 阶段）
1. 购买热门 macOS 工具关键词搜索置顶广告引流至高仿官网 → 2. 诱导下载假 DMG 并按图文指引右键“打开”绕过安全拦截 → 3. 运行定制 AppleScript 弹出假密码框套取系统登录密码 → 4. 窃取浏览器、密码管理器、加密钱包与 VPN 配置回传。

## 3. 权威披露原话与诱骗信号
> The macOS stealer being dropped in this latest campaign is actively being developed as an Atomic Stealer competitor, with a large part of its code base being the same as its predecessor.

## 4. 3B Agent 端侧防御与检测要点
避开搜索引擎顶部赞助广告下载软件，对 DMG 窗体内“教导右键打开绕过安全提示”的视觉图文与随后的 `osascript` 密码框触发强拦截。

## 5. 权威一手信源
- [Malwarebytes: Poseidon Mac Stealer Distributed via Google Ads](https://www.malwarebytes.com/blog/news/2024/06/poseidon-mac-stealer-distributed-via-google-ads)
- [Jamf: Security 360 2025 Mac Report (PDF)](https://media.jamf.com/documents/white_papers/security-360-2025-Mac.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202612_PoseidonStealer_DocSendInstaller_ARM64ObjC_SpoofAppleSoftwareUpdateUA_9a30421a|macOS 2026-12-06 Poseidon Stealer 伪装 DocSend 安装器（371 KB 原生 ARM64 Obj-C Mach-O，直连 Security.framework 并伪造 Apple 官方软件更新 User-Agent 实样）]]（`2026-12-06` | `macOS` | `9a30421a755d`）
- [[samples/[sample] macOS_202612_PoseidonStealer_MagicDiskUpdate_GoMachO_SameDayDualStack_f9260b6f|macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（2026-12-06 实时 Go 编译 Mach-O，与同日 Obj-C 变体构成双技术栈对照实样）]]（`2026-12-06` | `macOS` | `f9260b6f0bca`）
- [[samples/[sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195|[sample] macOS_PoseidonStealer_2024Aug_LauncherDMG_325KB_82bda195（2024-08-24 PoseidonStealer 325KB极简Launcher.dmg实样：与Odyssey共享Launcher.dmg通用壳模板窃密）]]（`sha256:82bda195fd4b` · 本地实样已落盘）
- [[samples/[sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9|[sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9（2026-07-14 Poseidon窃密器AccountsHelper实样：仿冒系统账户助手名+payload-55554944临时签名双架构Mach-O）]]（`sha256:23f900e9fb8f` · 本地实样已落盘）
- [Poseidon (`unix001.bin` / `9447e664`) — 2026-08 双架构C++ filesystem批量遍历与system()派生密码框窃密Mach-O实测逆向](samples/[sample]%20Poseidon_unix001_MachO_9447e664.md)
