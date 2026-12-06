---
title: "[sample] ClickFix_macOS_TmpUpdateDropper_58cb0b62（170字节macOS ClickFix终端单行下载器：落地TMPDIR清除隔离并直接执行）"
category: ClickFix
platform: macOS
family: ClickFix-macOSDropper
sha256: 58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a
archive_sha256: f3052ecf4fd600e70d16b7cd9717c74afd990c02568c0405204a4dffbf7b8078
first_seen: 2025-2026
parent_event: "[[[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip"
attack_surface: ["macos_clickfix_terminal_paste", "macos_quarantine_bypass"]
coercion_mechanisms: ["clickfix_copy_paste_terminal_coaching"]
evasion_techniques: ["170_byte_shell_dropper", "tmpdir_update_staging", "xattr_quarantine_strip"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, ClickFix, ClickFix-macOSDropper]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] ClickFix_macOS_TmpUpdateDropper_58cb0b62（170字节macOS ClickFix终端单行下载器：落地TMPDIR清除隔离并直接执行）

> **一句话核心结论**：170 字节标准 macOS ClickFix 终端粘贴载荷，切换至临时目录后从 `54654[.]alphacinder[.]digital/apps.bin` 下载二阶段二进制存为 `update`，立即调用 `xattr -c` 清除 macOS Gatekeeper 隔离标记并赋权执行。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a` |
| 威胁家族 / 平台 | **ClickFix-macOSDropper** / macOS |
| 归属主线 / 挂接母页 | ClickFix / [[[事件] 假验证页识别macOS诱导终端粘贴命令投递MacSync与AMOS]] |
| 归档内文件名 / 体积 | `58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.sh` / `170` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `quarantine_bypass, remote_stage_fetch` |
| 本地样本实体路径 | [58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\58cb0b629ff837a841f5ff070bff443e9dccc7e10ee2cab1805d994816efc00a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **ClickFix 终端链路最小化载荷实证**：脚本完整呈现 macOS ClickFix 攻击链中最经典的三步范式——远程拉取伪装成 `update` 的无签名二进制至临时目录 → 清除 `com.apple.quarantine` 扩展属性绕过 Gatekeeper 拦截 → 立即启动后续假密码框与钥匙串窃密进程。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` / `3B-Agent` | 在上游网页剪贴板写入“打开 Terminal 粘贴修复命令”阶段结合剪贴板静态检测即时拦截 | **直接命中** |
| `HSDR` | 监测终端进程向临时目录下载可执行文件、调用 `xattr -c` 清除隔离标志并立即运行 | **直接命中** |
| `SG` | 静态脚本直接命中远程下载可执行文件 + 清除扩展属性 + 立即执行三联特征 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_clickfix_terminal_paste`, `macos_quarantine_bypass`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_copy_paste_terminal_coaching`
- **对抗规避手法（`evasion_techniques`）**：`170_byte_shell_dropper`, `tmpdir_update_staging`, `xattr_quarantine_strip`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
