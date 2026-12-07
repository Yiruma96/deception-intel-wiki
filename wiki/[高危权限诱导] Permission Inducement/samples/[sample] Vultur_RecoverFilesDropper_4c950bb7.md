---
title: "[sample] Vultur_RecoverFilesDropper_4c950bb7（12权限零无障碍假数据恢复工具RecoverFiles以更新协议掩护二阶段投放）"
category: 高危权限诱导
platform: Android
family: Vultur
sha256: 4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4c950bb7556d287b\\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.zip"
attack_surface: ["android_stage1_dropper", "external_storage_access"]
coercion_mechanisms: ["fake_file_recovery_lure", "fake_update_agreement_prompt"]
evasion_techniques: ["zero_accessibility_manifest", "minimal_permission_footprint"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Vultur]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Vultur 伪装McAfee Security与短信电话混合社工VNC控屏木马.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 否：ui_pwd_hits 为空，无任何凭证类 UI 文本，SG 无输入面。
- **落盘二进制精确校验**：`SHA-256 = 4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c950bb7556d287b/4c950bb7556d287bb740e7dcadabbb46d467df25a3309e664a8255c18b1715b0.apk)

**实证复核摘要**：实测为 3.45 MB 单 dex、13 项权限、无无障碍命中的精简投放器；与 MD 的“12 权限”及证书主体描述存在出入，行为细节未越出静态元数据边界。

**本地磁盘实测证据锚点**：
- APK 3,454,589 字节，仅 1 个 dex（3,245,176 字节）、730 条目、无原生库、packer_hits 为空，likely_packed_or_zero_dex=false。
- 清单 13 项权限含 REQUEST_INSTALL_PACKAGES、QUERY_ALL_PACKAGES、DUMP、READ/WRITE_EXTERNAL_STORAGE；a11y 命中为空；证书仅 META-INF/BNDLTOOL.RSA；URL 仅 hxxps://play[.]google[.]com/store。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与正文均称“12 权限”，而 ground_truth 的 manifest_permissions 实为 13 项。
- MD 称证书主体 CN=Umair, L=Rwp，ground_truth 仅解析到 META-INF/BNDLTOOL.RSA（bundletool 构建痕迹），证书主体未获印证。
- MD 引用的 general_conditions 假更新文案未出现在 ground_truth 字符串/URL 中。
- 清单声明 android.permission.DUMP 等普通应用无法获得的权限，属异常清单特征，需谨慎解读其来源。
<!-- CLAUDE_AUDIT_END -->
