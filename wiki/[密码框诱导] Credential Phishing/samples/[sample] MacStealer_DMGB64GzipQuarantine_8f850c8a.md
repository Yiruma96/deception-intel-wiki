---
title: "[sample] MacStealer_DMGB64GzipQuarantine_8f850c8a（2.18MB macOS DMG镜像内嵌Base64+Gzip加载器与隔离清除链）"
category: 密码框诱导
platform: macOS
family: MacStealer-DMG
sha256: 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef
archive_sha256: 947ffedd6287558352d27906bdfdec9be7eb0bbaf11c2d60bed6100a520a8f95
first_seen: 2025-2026
parent_event: "[[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip"
attack_surface: ["macos_dmg_installer_lure", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["dmg_visual_right_click_or_terminal_drag_lure"]
evasion_techniques: ["dmg_embedded_b64_gzip_loader", "quarantine_bypass", "remote_stage_fetch"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DMG]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_DMGB64GzipQuarantine_8f850c8a（2.18MB macOS DMG镜像内嵌Base64+Gzip加载器与隔离清除链）

> **一句话核心结论**：2.18 MB 实测 macOS `.dmg` 窃密投递镜像，内部同时命中 `b64_gzip_loader`、`quarantine_bypass`、`app_data_harvest` 与 `remote_stage_fetch` 四大关键能力，构成从磁盘映像挂载到清除隔离属性拉起假密码弹窗的完整样本证据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef` |
| 威胁家族 / 平台 | **MacStealer-DMG** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 归档内文件名 / 体积 | `8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg` / `2,181,529` 字节 |
| 载荷形态 / 签名链 | `DMG` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, b64_gzip_loader, quarantine_bypass, remote_stage_fetch` |
| 本地样本实体路径 | [8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **DMG 内部多层脚本实证**：镜像内包含清除 `com.apple.quarantine` 扩展属性、Base64+Gzip 解码加载远端二阶段脚本及采集 Safari/Notes/Telegram 等应用数据的全套链条。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | DMG 镜像内含未公证脚本、Base64+Gzip 解码器与隔离标志清除指令 | **直接命中** |
| `HSDR` / `3B-Agent` | 监控挂载卷执行进程移除隔离标志并拉起后续假密码框与凭据外传 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dmg_visual_right_click_or_terminal_drag_lure`
- **对抗规避手法（`evasion_techniques`）**：`dmg_embedded_b64_gzip_loader`, `quarantine_bypass`, `remote_stage_fetch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
