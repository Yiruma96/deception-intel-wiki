---
title: "[sample] SharkBot_XFileManagerOEMCoach_25e2a148（SDK32 零无障碍假文件管理器X-File Manager内置Additional Settings拆盾指引+Session投放）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366
first_seen: 2025-2026
parent_event: "[[[事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\25e2a148a586acc6\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip"
attack_surface: ["android_stage1_dropper", "android_package_installer_session"]
coercion_mechanisms: ["fake_file_manager_lure", "oem_additional_settings_coaching"]
evasion_techniques: ["zero_accessibility_manifest_dropper", "package_installer_session_restricted_bypass", "fake_google_inc_cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SharkBot_XFileManagerOEMCoach_25e2a148（SDK32 零无障碍假文件管理器X-File Manager内置Additional Settings拆盾指引+Session投放）

> **一句话核心结论**：SDK 32 Play 商店型 SharkBot 释放器 `X-File Manager`（`com.victorsoftice.llc`，17 权限零无障碍），明文内嵌面向小米/国产与原生系统的 `'Additional Settings'` / `'Advance settings'` 权限入口指引，配合 `package_installer_session` 投放二阶段自动转账木马。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366` |
| 威胁家族 / 平台 | **SharkBot** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账]] |
| 包名 / 应用名 | `com.victorsoftice.llc` / `X-File Manager` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=32` / 共 `17` 项 |
| 签名证书 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif` |
| DEX 敏感 API 命中 | `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地样本实体路径 | [25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/25e2a148a586acc6/25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\25e2a148a586acc6\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk`) |
| 本地加密归档包（密码 `infected`） | [25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **针对厂商定制设置的拆盾指引**：资源包含 `additional_setting="Additional Settings"` 与 `advance_setting="Advance settings"`，专门引导用户在定制 ROM 深层菜单完成安装未知应用与后续权限放行；DEX 同步检出 `package_installer_session`、`dynamic_dex_loader`、`keyguard_pin_check` 与 `webview_js_interface`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 伪 Google Inc. 调试签 + 文件管理器含 `package_installer_session` + `keyguard_pin_check` + `Additional Settings` 拆盾串 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截文件管理器发起 Session 二阶段安装并引导深层系统设置放行 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_file_manager_lure`, `oem_additional_settings_coaching`
- **对抗规避手法（`evasion_techniques`）**：`zero_accessibility_manifest_dropper`, `package_installer_session_restricted_bypass`, `fake_google_inc_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
