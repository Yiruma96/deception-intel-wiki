---
title: "[sample] Vultur_RecoverFilesDropper_4c950bb7（12权限零无障碍假数据恢复工具RecoverFiles以更新协议掩护二阶段投放）"
category: 高危权限诱导
platform: Android
family: Vultur
sha256: 4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0
first_seen: 2025-2026
parent_event: "[[[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4c950bb7556d287b\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip"
attack_surface: ["android_stage1_dropper"]
coercion_mechanisms: ["fake_file_recovery_utility_lure", "fake_update_general_conditions_prompt"]
evasion_techniques: ["minimal_12_permission_footprint", "zero_accessibility_manifest_dropper", "clean_utility_ui_camouflage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Vultur]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Vultur_RecoverFilesDropper_4c950bb7（12权限零无障碍假数据恢复工具RecoverFiles以更新协议掩护二阶段投放）

> **一句话核心结论**：3.45 MB 仅 12 权限零无障碍的 Vultur 一阶段释放器 `RecoverFiles`（`com.umac.recoverallfilepro`，`CN=Umair, L=Rwp`），以“免费恢复误删文件”为诱饵，仅在资源中显露 `general_conditions`（`By installing the update, you agree to...`）引导静默拉取二阶段完整 AlphaVNC 无障碍控屏载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0` |
| 威胁家族 / 平台 | **Vultur** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马]] |
| 包名 / 应用名 | `com.umac.recoverallfilepro` / `RecoverFiles` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=30` / 共 `12` 项 |
| 签名证书 | `Common Name: Umair, Organizational Unit: u, Organization: Umairco, Locality: Rwp, State/Province: Punjab, Country: 0092` |
| DEX 敏感 API 命中 | `a11y_find_by_text` |
| 本地样本实体路径 | [4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c950bb7556d287b/4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4c950bb7556d287b\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk`) |
| 本地加密归档包（密码 `infected`） | [4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高度洁净化的一阶段商店外衣**：清单无无障碍、无设备管理器、无短信与通知权限，仅留 12 项常规权限与 `a11y_find_by_text` 辅助引用，通过“安装应用更新即同意服务条款”的常规软件更新流程完成二阶段恶意包投递。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态极薄（仅 12 权限无高敏组件），需结合签名信誉与动态热更新监控协同判定 | 弱辅助（诚实边界） |
| `HSDR` / `3B-Agent` | 捕获数据恢复工具通过应用内假更新弹窗拉起未知来源/Session 二阶段安装高危 VNC 无障碍木马 | **核心拦截层** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_file_recovery_utility_lure`, `fake_update_general_conditions_prompt`
- **对抗规避手法（`evasion_techniques`）**：`minimal_12_permission_footprint`, `zero_accessibility_manifest_dropper`, `clean_utility_ui_camouflage`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
