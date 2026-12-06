---
title: "[sample] MacStealer_GoNginxPersist_88d88b49（7.68MB Go语言macOS浏览器凭据窃密与LaunchAgents驻留载荷）"
category: 密码框诱导
platform: macOS
family: GoStealer-Persist
sha256: 88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d
archive_sha256: 6bbc3e0d1b6257156fd9bb384ac301ed7d1210128ece32cc7926fcbfb4d903a1
first_seen: 2025-2026
parent_event: "[[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft", "macos_launchagent_persistence"]
coercion_mechanisms: ["developer_or_server_tool_camouflage"]
evasion_techniques: ["go_static_binary_7_6mb", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, GoStealer-Persist]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_GoNginxPersist_88d88b49（7.68MB Go语言macOS浏览器凭据窃密与LaunchAgents驻留载荷）

> **一句话核心结论**：7.68 MB 未签名 Go 语言 macOS 窃密与驻留载荷，链接 `Security.framework`，融合浏览器/钱包凭据提取与 `LaunchAgents` 持久化回连，面向同时安装开发与运维工具的 Mac 终端。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d` |
| 威胁家族 / 平台 / 日期 | **GoStealer-Persist** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 原始文件名 / 体积 | `88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.macho` / `7,680,704` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `browser_or_wallet_theft, launchd_persist` |
| 本地样本实体路径 | [88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\88d88b49cdad22a516267f4f8404a0d732f5152d5a0d314273bd1fc132c8861d.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **凭据窃取 + 持久化双轨 Go 载荷**：静态检出 `browser_or_wallet_theft` 与 `launchd_persist`，无苹果签名与公证记录。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_launchagent_persistence`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`developer_or_server_tool_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`go_static_binary_7_6mb`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
