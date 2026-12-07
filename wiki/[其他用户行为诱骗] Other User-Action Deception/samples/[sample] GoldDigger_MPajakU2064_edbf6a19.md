---
title: "[sample] GoldDigger_MPajakU2064_edbf6a19（印尼税务M-Pajak仿冒木马：超长MD5哈希包名+U+2064不可见别名+GoldFactory同源）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\edbf6a195a1acb4b\\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_tax_app_lure", "tax_authority_impersonation"]
evasion_techniques: ["libdpt_packer", "random_named_native_libs"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] GoldDigger_MPajakU2064_edbf6a19（印尼税务M-Pajak仿冒木马：超长MD5哈希包名+U+2064不可见别名+GoldFactory同源）

> **一句话核心结论**：18.4 MB 同源 GoldDigger 变体，冒充印尼税务移动门户 `M-Pajak`，无障碍服务类采用 3 段 33 位随机哈希路径（`c0514d02...service.FocusService`），完整复现 `U+2064` 不可见别名、`libgod.so`、加密尾标 `[.Iny]` 与简体中文密码提示串。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85` |
| 威胁家族 / 平台 | **GoldDigger** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 包名 / 应用名 | `com.brjq.zukk.rtf.jacvsu` / `M-Pajak` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=32` / 共 `47` 项 |
| 签名证书 | `Common Name: Th, Organizational Unit: 8e5ade6f15d1446989ac37bd05e96e2d, Organization: 8e5ade6f15d1446989ac37bd05e96e2d, Locality: ` |
| 本地样本实体路径 | [edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/edbf6a195a1acb4b/edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\edbf6a195a1acb4b\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk`) |
| 本地加密归档包（密码 `infected`） | [edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高度自动化的多态变体生成**：与 `cd265fdd` 同为 47 权限、`CN=Th` + 32 位哈希 OU 证书、`libgod.so` + `libwechatbacktrace.so`、`AliasTmpActivity(label='\u2064')` 与泄露中文 `'请输入6–12位，最少1个字母+数字组合'`，仅将字符串加密盐标轮换为 `[.Iny]` 并随机生成哈希类名。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `U+2064` 别名 + `libgod.so` + `asd.kkalive.com` 设备管理器 + 多态哈希类名 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断假税务应用索取无障碍/设备管理员与后续网银/税号凭据套取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_indonesia_mpajak_tax_app_lure`, `chinese_password_rule_phish_form`
- **对抗规避手法（`evasion_techniques`）**：`unicode_u2064_invisible_plus_alias_label`, `md5_style_long_component_package_names`, `custom_base64_bracket_string_cipher`, `native_libgod_so_protection`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含SG：packer_hits=libdpt 非空且仅单个 classes.dex，静态门控无法诚实判定，禁止盲标。
- **落盘二进制精确校验**：`SHA-256 = edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/edbf6a195a1acb4b/edbf6a195a1acb4bc26e681ef9dc41cd3d096762072f4d4160c4eb3c9fbd1f85.apk)

**实证复核摘要**：加壳单 dex 的同源银行木马，权限面完整但仅有通用 login 字符串，未达“真实密码框/银行覆盖层”证据门槛；按严苛口径归入后台窃密投递子轨。

**本地磁盘实测证据锚点**：
- 18,425,045 字节单 dex APK，packer_hits=libdpt；a11y_and_perm_hits 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN、READ_SMS
- ui_pwd_hits 仅 [login]，html_assets 为空，未检出银行卡输入类字符串

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 U+2064 不可见别名与“中文规则假密码表单”，ground_truth 未含相应字节证据，ui_pwd_hits 仅 login
- packer_hits=libdpt + 单 dex，密码 UI 属能力推断而非实测；E8 标记缺 source_pool/parent 字段
<!-- CLAUDE_AUDIT_END -->
