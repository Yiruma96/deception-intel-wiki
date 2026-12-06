---
title: "[sample] SharkBot_FileVoyagerDropper_900fe34d（SDK32 同源批量上架Play商店的FileVoyager文件管理器Dropper）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8
first_seen: 2025-2026
parent_event: "[[[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\900fe34d5394689c\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip"
attack_surface: ["android_stage1_dropper", "android_package_installer_session"]
coercion_mechanisms: ["fake_file_manager_lure", "oem_additional_settings_coaching"]
evasion_techniques: ["zero_accessibility_manifest_dropper", "multi_account_play_store_reskinning", "package_installer_session_restricted_bypass"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SharkBot_FileVoyagerDropper_900fe34d（SDK32 同源批量上架Play商店的FileVoyager文件管理器Dropper）

> **一句话核心结论**：与 `X-File Manager` 高度同源的另一款批量换壳 SharkBot 文件管理器释放器 `FileVoyager`（`com.potsepko9.FileManagerApp`，SDK 32，17 权限零无障碍），实证黑产通过更换个人开发者包名批量向官方商店铺货同构 Dropper。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8` |
| 威胁家族 / 平台 | **SharkBot** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SharkBot官方商店文件管理器Dropper地理围栏ATS银行木马]] |
| 包名 / 应用名 | `com.potsepko9.FileManagerApp` / `FileVoyager` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=32` / 共 `17` 项 |
| 签名证书 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: Calif` |
| DEX 敏感 API 命中 | `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地样本实体路径 | [900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/900fe34d5394689c/900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\900fe34d5394689c\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.apk`) |
| 本地加密归档包（密码 `infected`） | [900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\900fe34d5394689c86ead76666e79620ad7a10109c75d661af9bc7d8fb0c27b8.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **同构多账号商店铺货铁证**：对比 `25e2a148`（`X-File Manager`）与 `900fe34d`（`FileVoyager`），两者拥有一模一样的 17 项权限、5 项 DEX API 集合、`Additional Settings`/`Advance settings` 拆盾字符串与伪 `Google Inc.` 调试签名，仅替换包名与应用图标进行多点投放。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 同构文件管理器 Dropper 静态图谱（零无障碍但含 `package_installer_session` + `keyguard_pin_check`） | **直接命中** |
| `HSDR` / `3B-Agent` | 在热更新/二阶段 Session 安装弹窗触发瞬间予以阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_file_manager_lure`, `oem_additional_settings_coaching`
- **对抗规避手法（`evasion_techniques`）**：`zero_accessibility_manifest_dropper`, `multi_account_play_store_reskinning`, `package_installer_session_restricted_bypass`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
