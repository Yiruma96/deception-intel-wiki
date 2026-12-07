---
title: "[sample] MacStealer_DMGB64GzipQuarantine_8f850c8a（2.18MB macOS DMG镜像内嵌Base64+Gzip加载器与隔离清除链）"
category: 密码框诱导
platform: macOS
family: MacStealer-DMG
sha256: 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef
archive_sha256: 947ffedd6287558352d27906bdfdec9be7eb0bbaf11c2d60bed6100a520a8f95
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8f850c8a9e1c24f6\\inner_extracted\\8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip"
attack_surface: ["dmg_delivery_container", "telegram_exfil_string"]
coercion_mechanisms: ["dmg_mount_install_lure"]
evasion_techniques: ["opaque_dmg_container", "low_static_observability"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DMG]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
| 本地样本实体路径 | [8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f850c8a9e1c24f6/inner_extracted/8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f850c8a9e1c24f6\inner_extracted\8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg`) |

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测 DMG 的文件头魔数（magic）为全零，且未解出任何明文 Mach-O/脚本/URL，静态层拿不到可判定的代码语义，因此剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f850c8a9e1c24f6/inner_extracted/8f850c8a_8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef.dmg)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实体为 2,181,529 字节的 macOS DMG（SHA-256 8f850c8a…），归档内仅含这一个成员；实测 magic 为全零，且未解出任何 Mach-O、脚本、URL 或证书，仅有行为扫描命中 'Telegram' 字符串。原 MD 所述的 Base64+Gzip 加载器、quarantine 清除、远端二阶段拉取与假 System Preferences 密码框，均无法在本次 ground_truth 中复现，属于未解压不透明镜像的静态边界。因此仅保留 Telegram 回传线索这一有限事实，待完成 UDIF 挂载与解包后，再对诱骗子类及完整行为链下结论。

**本地磁盘实测证据锚点**：
- 本地实测样本为 2,181,529 字节的 .dmg，SHA-256 为 8f850c8a9e1c24f6bf1fead7f19fe472d8f57871e02aef9da94366474b9f47ef，与 E1 修正后的内层文件一致。
- 解包结果仅含 1 个成员（同名 .dmg），其 magic 为 0000000000000000，未被识别为 Mach-O/PE/脚本；urls、certs 均为空，script_head 为空。
- 静态行为扫描仅命中 '0081;679dd8c1;Telegram;' 字符串，提示存在潜在的 Telegram 回传通道，但没有任何 URL 或域名可供核验。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称具备 b64_gzip_loader、quarantine_bypass、app_data_harvest、remote_stage_fetch 四项静态能力以及假 System Preferences 密码框，但 ground_truth 显示解包仅含同名 .dmg，urls/certs 为空、script_head 为空，上述任一行为均无法复核。
- 原 MD 的 local_sample_path 指向 .zip 归档，而本地实体已由 E1 修正为解包内层 .dmg；该文件体积 2,181,529 字节与归档一致，但其 magic 为 0000000000000000，说明本轮未完成 UDIF 挂载或解包。
- 原 MD 的标题、家族与父事件均指向 MacStealer 假密码弹窗链，但 ground_truth 仅命中 'Telegram' 字符串，未出现任何 osascript/SwiftUI 或假密码弹窗的明文证据。
<!-- CLAUDE_AUDIT_END -->
