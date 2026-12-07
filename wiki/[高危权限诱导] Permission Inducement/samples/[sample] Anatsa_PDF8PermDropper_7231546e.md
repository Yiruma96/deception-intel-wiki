---
title: "[sample] Anatsa_PDF8PermDropper_7231546e（仅8权限零无障碍：Play商店型假PDF阅读器一阶段动态加载Dropper）"
category: 高危权限诱导
platform: Android
family: Anatsa
sha256: 7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7231546ee377738c\\7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip"
attack_surface: ["android_stage1_dropper", "install_package_request"]
coercion_mechanisms: ["fake_pdf_reader_lure", "install_package_prompt"]
evasion_techniques: ["minimal_permission_footprint", "no_accessibility_declaration"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Anatsa]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] Anatsa_PDF8PermDropper_7231546e（仅8权限零无障碍：Play商店型假PDF阅读器一阶段动态加载Dropper）

> **一句话核心结论**：19.6 MB Play 商店型 Anatsa 一阶段释放器（`PDF Reader & Editor`，`moh.filemanagerrespdf`），Manifest 仅 **8 项权限、零无障碍与特殊组件**，表面具备真实 PDF 转换与加密码说明，DEX 却内埋 `dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check` 与 `type_accessibility_overlay` 准备拉起二阶段银行木马。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028` |
| 威胁家族 / 平台 | **Anatsa** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]] |
| 包名 / 应用名 | `moh.filemanagerrespdf` / `PDF Reader & Editor` |
| SDK 范围 / 权限数 | `minSdk=28 -> targetSdk=31` / 共 `8` 项 |
| 签名证书 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, flag_secure_check, keyguard_pin_check, type_accessibility_overlay` |
| 本地样本实体路径 | [7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7231546ee377738c/7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7231546ee377738c\7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.apk`) |
| 本地加密归档包（密码 `infected`） | [7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简 8 权限商店过审策略**：全清单仅 8 项常规权限，表面资源仅见 `"Allow permissions to view files"`、`"An easy to use Android application to convert your files to PDF."` 等良性文案，完美解释为何传统权限阈值策略无法拦截 Play 商店 Dropper。
- **二阶段恶意接口暴露本色**：在伪装成 PDF 工具的 DEX 中直接检出与文档阅读毫无关联的 `dynamic_dex_loader`、`flag_secure_check`（侦测银行 App 防截屏标记）、`keyguard_pin_check` 与 `type_accessibility_overlay`；且证书冒用 `O=Google Inc.` 伪造调试签。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 仅 8 权限的 PDF 阅读器却含 `flag_secure_check` + `keyguard_pin_check` + `type_accessibility_overlay` + `dynamic_dex_loader` 强矛盾 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截 PDF 工具热更新下载并借 Session 安装二阶段高危无障碍木马 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_stage1_dropper`, `android_accessibility`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_pdf_reader_utility_lure`, `storage_permission_warmup_before_stage2`
- **对抗规避手法（`evasion_techniques`）**：`minimal_8_permission_footprint`, `zero_accessibility_manifest_dropper`, `fake_google_inc_debug_cert`, `dynamic_dex_loader_with_flag_secure_check`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实测无引导开启无障碍或输入密码的 UI 证据，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = 7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7231546ee377738c/7231546ee377738cbe9075791eb6e76b7bc163c1b91831e05e81b4756fff4028.apk)

**实证复核摘要**：4 个 dex 共 31.2 MB 完整可解析，manifest 仅 9 条常规权限并请求安装包，无任何无障碍组件与 UI 密码框证据；应移出高危权限诱导，按一阶段零无障碍 dropper 归类。

**本地磁盘实测证据锚点**：
- dex_count=4，total_dex_bytes=31,212,872，packer_hits 为空且 so_files 为空，APK 可深度解析。
- manifest_permissions 共 9 条，a11y_and_perm_hits 仅 REQUEST_INSTALL_PACKAGES，不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService；urls 仅 hxxps://play[.]google[.]com/store。

**自查纠偏记录（较旧版报告修正项）**：
- MD attack_surface 标注含 android_accessibility，但实测 9 条权限零无障碍，a11y 命中仅 REQUEST_INSTALL_PACKAGES。
- MD 标题称“仅8权限”，ground_truth manifest_permissions 列出 9 条（含 BIND_JOB_SERVICE 组件级权限）。
<!-- CLAUDE_AUDIT_END -->
