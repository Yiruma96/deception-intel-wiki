---
title: "[sample] SharkBot_PhoneAIDSpamCleanup_844efcee（假手机清理Phone AID借清理垃圾通知话术骗取通知监听与Session二阶段投放）"
category: 高危权限诱导
platform: Android
family: SharkBot
sha256: 844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\844efceeeeff73da\\844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip"
attack_surface: ["android_notification_listener", "android_package_installer_session"]
coercion_mechanisms: ["fake_cleaner_lure", "one_tap_enable_cta"]
evasion_techniques: ["zero_a11y_declaration", "decoy_app_identity"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SharkBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] SharkBot_PhoneAIDSpamCleanup_844efcee（假手机清理Phone AID借清理垃圾通知话术骗取通知监听与Session二阶段投放）

> **一句话核心结论**：16.5 MB SharkBot 伪清理工具 `Phone AID, Cleaner, Booster`（`com.sidalistudio.developer.app`），清单零无障碍，通过极具迷惑性的“一键清理垃圾通知（`Sort out spam notifications and clear them in one tap`）”诱导开启 `NotificationListener`，同时内嵌 `package_installer_session`、`dynamic_dex_loader` 与 `accessibility_permission` 引导串。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd` |
| 威胁家族 / 平台 | **SharkBot** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |
| 包名 / 应用名 | `com.sidalistudio.developer.app` / `Phone AID, Cleaner, Booster` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=30` / 共 `33` 项 |
| 签名证书 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California` |
| DEX 敏感 API 命中 | `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, notif_listener_jump, package_installer_session, webview_js_interface` |
| 本地样本实体路径 | [844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/844efceeeeff73da/844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\844efceeeeff73da\844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk`) |
| 本地加密归档包（密码 `infected`） | [844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **以合法功能痛点包装高敏权限**：资源字符串直出 `Notificationbarcleanup_Guide1: "Sort out spam notifications and clear them in one tap"` 与 `Enable now` 引导按钮，借“通知栏清理”合理化全局通知监听窃取短信/OTP；同时暗藏 `accessibility_permission` 文案与 `package_installer_session` 用于后续投放完整 ATS 自动转账木马。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 清理工具同时携带 `NotificationListener` + `package_installer_session` + `dynamic_dex_loader` + `keyguard_pin_check` + 伪 Google 签 | **直接命中** |
| `HSDR` / `3B-Agent` | 监测清理软件在获通知权限后进一步诱导未知来源安装或跳转无障碍设置 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_package_installer_session`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_spam_notification_cleaner_lure`, `one_tap_enable_now_cta`
- **对抗规避手法（`evasion_techniques`）**：`zero_accessibility_manifest_dropper`, `benign_cleaner_ui_camouflage`, `package_installer_session_stage2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：清单明文可见，零无障碍声明却持有通知监听与安装器会话权限，静态规则可直接命中。
- **落盘二进制精确校验**：`SHA-256 = 844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/844efceeeeff73da/844efceeeeff73da35ac13c217ad5723c456ecec01fada7f92b9203fc29e7dcd.apk)

**实证复核摘要**：字节与清单层可确认该 16.5MB 单 dex APK 无加壳命中，清单持通知监听与安装器会话能力但零无障碍声明，符合伪造清理工具的零无障碍阶段投放画像，应改派至零无障碍投递子轨；静态边界止于元数据与清单层，通知诱导文案与二阶段载荷本次未获字节级复现。

**本地磁盘实测证据锚点**：
- manifest 实测 28 项权限中无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，却保留 BIND_NOTIFICATION_LISTENER_SERVICE、REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、PACKAGE_USAGE_STATS 等敏感项
- 唯一密码相关命中为 ui_pwd_hits=[password] 单串，html_assets 为空、无网页或弹窗密码框资产，不构成真实 UI 密码框

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 page-tagger 层可解，但 html_assets 为空、无任何页面 HTML 文本实证
- 清单出现拼写异常权限 FOREFGROUND_SERVICE（疑为清单残留），MD 未提示
<!-- CLAUDE_AUDIT_END -->
