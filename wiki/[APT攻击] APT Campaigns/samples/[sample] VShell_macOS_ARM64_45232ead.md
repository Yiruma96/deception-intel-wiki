---
title: "[sample] VShell_macOS_ARM64_45232ead（2026-12-06 ARM64原生Go远控后门含LaunchAgents持久化）"
category: APT攻击
platform: macOS
family: VShell
sha256: 45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba
first_seen: 2026-12-06
parent_event: "[[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45232ead1953a2d1\45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.zip"
attack_surface: ["macos_native_apt_implant", "macos_launchagent_persistence"]
coercion_mechanisms: ["post_exploitation_or_trojanized_delivery"]
evasion_techniques: ["go_arm64_native_binary", "adhoc_codesign_aout", "tls_chacha20_c2_encryption", "launchagents_service_install"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, APT攻击, VShell]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] VShell_macOS_ARM64_45232ead（2026-12-06 ARM64原生Go远控后门含LaunchAgents持久化）

> **一句话核心结论**：2026-12-06 捕获的 7.36 MB Apple Silicon 原生 Go 语言 VShell 后门（`vshell_182_16_98_90_m64`），Ad-Hoc 临时签名（`a.out`），静态链接 `Security.framework` 并内建 `/Library/LaunchAgents/` 持久化安装与 `ChaCha20-Poly1305`/TLS 加密远控通道。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba` |
| 威胁家族 / 平台 | **VShell** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |
| 原始样本名 / 体积 | `vshell_182_16_98_90_m64_45232ead1953.macho` / `7,362,514` 字节 |
| 本地样本实体路径 | [45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/45232ead1953a2d1/45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45232ead1953a2d1\45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.macho`) |
| 本地加密归档包（密码 `infected`） | [45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45232ead1953a2d1e20116f28c71f75217bb84c51a53ac29e1438092c92d6cba.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **架构与签名指纹**：7,362,514 字节 ARM64 Mach-O 二进制，仅具 Ad-Hoc 临时签名（`flags=0x20002`，identifier `a.out`，无苹果开发者证书与公证记录），文件名直接暴露控制端指向 `182[.]16[.]98[.]90` 与架构标识 `m64`。
- **Go 运行时与加密/持久化能力**：动态链接 `CoreFoundation`、`Security.framework` 与 `libresolv.9.dylib`；二进制内保留完整 Go 加密库与服务安装提示串（`Service Install Success`、`No service system detected.`、`/Library/LaunchAgents/`、`socks bind`、`chacha20poly1305`、`SecTrustSetVerifyDate`）。
- **边界诚实声明**：VShell 属后渗透/多渠道落地远控载荷本身，不含直接用户诱导 UI；对评审委员会而言应归类为由 `SG + HSDR`（未签名二进制启动 + `LaunchAgents` 写入 + 外联代理）覆盖，若经前置 ClickFix/假更新落地则叠加 `page-tagger + 3B-Agent` 前置截断。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名/Ad-Hoc `a.out` 7.3 MB Go Mach-O + `LaunchAgents` 服务安装特征 + C2/VShell 静态结构 | **直接命中** |
| `HSDR` | 拦截非公证进程写入 `/Library/LaunchAgents/` 及建立异常加密长连接/SOCKS 隧道 | **直接命中** |
| `page-tagger` / `3B-Agent` | 载荷本身无前端诱骗界面（诚实边界），仅在存在前置社工投递页时发挥拦截作用 | 仅限前置投递 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_apt_implant`, `macos_launchagent_persistence`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`post_exploitation_or_trojanized_delivery`
- **对抗规避手法（`evasion_techniques`）**：`go_arm64_native_binary`, `adhoc_codesign_aout`, `tls_chacha20_c2_encryption`, `launchagents_service_install`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
