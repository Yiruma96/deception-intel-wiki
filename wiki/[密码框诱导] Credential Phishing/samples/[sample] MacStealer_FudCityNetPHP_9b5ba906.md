---
title: "[sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）"
category: 密码框诱导
platform: macOS
family: MacStealer-FudCity
sha256: 9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695
archive_sha256: aa9f6aa322c0b565885f1c7ffb84a68079e2f13aee89c9799d9f45936de475de
first_seen: 2025-2026
parent_event: "[[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["lightweight_stage1_stealer_dropper"]
evasion_techniques: ["ultra_compact_36kb_macho", "dual_domain_php_c2_failover"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-FudCity]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）

> **一句话核心结论**：仅 36 KB 的极简无签名 x86_64 Mach-O 加载器，硬编码双备选 PHP 控制端 `fudcitydelivers[.]com/net.php`（直白带地下免杀暗语 `fud`）与 `sctemarkets[.]com/net.php`，用于静默下发窃密与弹窗任务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695` |
| 威胁家族 / 平台 / 日期 | **MacStealer-FudCity** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始文件名 / 体积 | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho` / `36,072` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 本地样本实体路径 | [9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **地下免杀服务直白域名实证**：极薄 36 KB 二进制双域冗余回连 `fudcitydelivers[.]com/net.php` 与 `sctemarkets[.]com/net.php`，降低一阶段文件静态特征暴露。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`lightweight_stage1_stealer_dropper`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_36kb_macho`, `dual_domain_php_c2_failover`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
