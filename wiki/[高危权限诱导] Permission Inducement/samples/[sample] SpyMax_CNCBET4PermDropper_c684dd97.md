---
title: "[sample] SpyMax_CNCBET4PermDropper_c684dd97（仅4权限零无障碍：冒充博彩平台CNCBET的双Launcher极简Session释放器）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c684dd975ab9900f\\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip"
attack_surface: ["android_stage1_dropper", "android_media_projection"]
coercion_mechanisms: ["fake_gambling_app_lure", "installer_session_prompt"]
evasion_techniques: ["minimal_permission_footprint", "dual_launcher_entries"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SpyMax]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] SpyMax_CNCBET4PermDropper_c684dd97（仅4权限零无障碍：冒充博彩平台CNCBET的双Launcher极简Session释放器）

> **一句话核心结论**：仅申请 **4 项权限**、零无障碍的 SpyMax 一阶段释放器（包名 `com.appd.instll.load`，桌面名 `CNCBET` 冒充线上博彩应用），以双 Launcher 入口配合 `package_installer_session`、`type_accessibility_overlay` 与 `keyguard_pin_check` 投放二阶段远控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b` |
| 威胁家族 / 平台 | **SpyMax** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] SpyMax衍生木马Craxs Rat伪装东南亚电商与反诈及交友应用采用L3分步指引诱导开启无障碍远控]] |
| 包名 / 应用名 | `com.appd.instll.load` / `CNCBET` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=29` / 共 `4` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, package_installer_session, type_accessibility_overlay` |
| 本地样本实体路径 | [c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c684dd975ab9900f/c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c684dd975ab9900f\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk`) |
| 本地加密归档包（密码 `infected`） | [c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **博彩社工场景 + 4 权限极简壳**：面向博彩/灰产客群的包名 `com.appd.instll.load` 直白暴露安装加载器意图，Manifest 压减至仅 4 权限，却在 DEX 明文携带 `package_installer_session`、`keyguard_pin_check` 与 `type_accessibility_overlay`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 仅 4 权限博彩壳却内嵌 `package_installer_session` + `type_accessibility_overlay` + `keyguard_pin_check` | **直接命中** |
| `HSDR` | 拦截 4 权限外壳拉起未知来源/Session 安装投放全权限远控 APK | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_gambling_app_cncbet_lure`
- **对抗规避手法（`evasion_techniques`）**：`minimal_4_permission_footprint`, `zero_accessibility_manifest_dropper`, `dual_launcher_entries`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：manifest 6 权限与明文地图静态图 URL 可读，AccessibilityService/MediaProjection 类引用可在 dex 字符串层命中。
- **落盘二进制精确校验**：`SHA-256 = c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c684dd975ab9900f/c684dd975ab9900f3ac0e7a5f0a0853f28a700513fa96f69d42a3276a47f061b.apk)

**实证复核摘要**：6.9MB 单 dex APK 无加壳命中，清单仅 6 项权限且无无障碍服务声明，但 dex 字符串含无障碍与 MediaProjection 类引用并与地图静态图 URL 共存，符合借覆盖层与安装器会话投二阶段释放器的画像；'仅 4 权限/零无障碍'的标题口径与实测不符，静态边界止于清单与字符串层。

**本地磁盘实测证据锚点**：
- manifest 仅 ACCESS_COARSE/FINE_LOCATION、READ/WRITE_EXTERNAL_STORAGE、REQUEST_INSTALL/DELETE_PACKAGES 六项，无 BIND_ACCESSIBILITY_SERVICE 声明，无法证实其自有无障碍服务
- 单 dex、无 so 与 html 资产、packer_hits 为空；dex 字符串含 AccessibilityService/AccessibilityNodeInfo/MediaProjection，并与 maps[.]googleapis[.]com、static-maps[.]yandex[.]ru 静态地图 URL 共存

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题称'仅 4 权限零无障碍'，实测 manifest 为 6 项且 a11y_and_perm_hits 含 AccessibilityService、AccessibilityNodeInfo、MediaProjection
- MD 称双 Launcher 入口与 type_accessibility_overlay，本 ground_truth 未提供组件级或 overlay 实测字段
<!-- CLAUDE_AUDIT_END -->
