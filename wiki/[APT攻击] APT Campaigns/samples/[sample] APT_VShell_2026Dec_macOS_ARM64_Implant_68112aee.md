---
title: "[sample] APT_VShell_2026Dec_macOS_ARM64_Implant_68112aee（2026-12-06 最新macOS ARM64 VShell跨平台后门实样：5.77MB无签名Go/Apple框架后门+LaunchAgents持久化+双架构同源投放）"
category: APT攻击
platform: macOS/Mach-O
family: VShell-APT
sha256: 68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390
archive_sha256: 1617f845f76b0c0deb9a259eebeba3e42bfb116938296b9773bbd16c5a395616
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\68112aee76941c6f\68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - macos_cross_platform_go_backdoor
  - macos_launchagents_persistence
coercion_mechanisms:
  - social_engineered_mac_tool_or_cf_authenticator_delivery
evasion_techniques:
  - native_arm64_and_x86_64_parallel_builds
  - unsigned_5_77mb_go_runtime_implant
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] APT_VShell_2026Dec_macOS_ARM64_Implant_68112aee（2026-12-06 最新macOS ARM64 VShell跨平台后门实样：5.77MB无签名Go/Apple框架后门+LaunchAgents持久化+双架构同源投放）

> **一句话画像**：**2026-12-06** 最新捕获的 **VShell 跨平台后门 macOS Apple Silicon (`arm64`) 实样**（`vshell_115_89_98_94_m64_68112aee7694.macho`，5.77 MB，完全无代码签名）：与同日面向同基础设施（`115[.]89[.]98[.]94`）编译的 Intel `x86_64` 版本（`3e327ad58e77`，5.64 MB）成对投放，基于 Go 运行时链接 Apple 原生 `Security/Foundation` 框架并内含 `LaunchAgents` 驻留逻辑，常作为仿冒 Cloudflare 安全验证器或盗版工具 DMG 社工诱骗后的最终远控阶段。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/Mach-O` / `VShell-APT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `vshell_115_89_98_94_m64_68112aee7694.macho` / `2026-12-06` / `5,767,168` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `arm64` / `N/A` / `无代码签名` |
| 静态行为命中 | `wallet, launchd` |
| 本地解包实体路径 | [68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/68112aee76941c6f/68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\68112aee76941c6f\68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.macho`) |
| 本地加密归档包（密码 `infected`） | [68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\68112aee76941c6fec6a945fa903881e6db12ff2d0ce4c783eb6a9b71caa2390.zip`) |
| 挂载主事件档案 | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12-06 双架构成对实测**：在野同日捕获针对同一 C2 地址编译的 `arm64`（`m64`, 5.77 MB）与 `x86_64`（`d64`, 5.64 MB）双版本无签名 Mach-O，印证 VShell 运营方持续面向企业 Mac 办公终端维护双架构投放基础设施。
- **静态取证边界**：无签名大型 Go 二进制依赖内存加密通信与运行时配置解码，需要 `SG` 对未签名 Go 远控框架指纹 + `HSDR` 对 `LaunchAgents` 写入及反向加密长连接协同拦截。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_cross_platform_go_backdoor, macos_launchagents_persistence`
  - 诱导/胁迫机制：`social_engineered_mac_tool_or_cf_authenticator_delivery`
  - 规避与对抗特征：`native_arm64_and_x86_64_parallel_builds, unsigned_5_77mb_go_runtime_implant`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对来源为下载/磁盘映像的无签名 5MB 级 Go Mach-O 且包含 `LaunchAgents` 持久化与异常加密通信节区特征实施高危预警。
  - **HSDR（高敏行为识别）**：实时阻断无签名二进制写入 `~/Library/LaunchAgents/` 持久化 plist 及向外部未备案 IP 建立反向远控隧道。
