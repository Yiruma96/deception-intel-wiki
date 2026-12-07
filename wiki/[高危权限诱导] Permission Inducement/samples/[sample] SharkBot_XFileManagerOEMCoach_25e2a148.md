---
title: "[sample] SharkBot_XFileManagerOEMCoach_25e2a148（SDK32 零无障碍假文件管理器X-File Manager内置Additional Settings拆盾指引+Session投放）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\25e2a148a586acc6\\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.zip"
attack_surface: ["android_package_installer_session", "android_stage1_dropper"]
coercion_mechanisms: ["fake_file_manager_lure", "oem_settings_coaching"]
evasion_techniques: ["zero_a11y_declaration", "bloated_dex_footprint"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot仿冒文件管理器诱授未知来源安装与无障碍自动转账.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：清单无无障碍服务声明而持安装包会话与包枚举权限，dex 未加壳、URL 明文可读，静态可解。
- **落盘二进制精确校验**：`SHA-256 = 25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/25e2a148a586acc6/25e2a148a586acc6b741a64f42c618796a08ec9745eb3d1170acabf9e732a366.apk)

**实证复核摘要**：7.5MB 双 dex APK 无加壳命中，实测清单 16 项权限中无无障碍服务声明却持安装器会话与包枚举能力，静态可读性足以支撑零无障碍释放器判定并改派子轨；MD 中'17 权限'与代码层无障碍能力表述需按实测证据改写，静态边界止于清单与明文字符串层。

**本地磁盘实测证据锚点**：
- manifest 实测 16 项权限不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，仅保留 REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、PACKAGE_USAGE_STATS 等高危项，符合零无障碍释放器画像
- dex 共 2 个、合计约 9.89MB（likely_packed_or_zero_dex=false、packer_hits 为空），明文可见 play[.]google[.]com/store 与 'signin' 字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 17 项权限，manifest_permissions 实测为 16 项
- 标题 SDK32/Play 商店型在 ground_truth 中无 SDK 版本实测字段，无法核验
- a11y_and_perm_hits 仅含 AccessibilityNodeInfo 类引用，清单无 BIND_ACCESSIBILITY_SERVICE，'零无障碍'在权限层成立、代码层不成立
<!-- CLAUDE_AUDIT_END -->
