---
title: "[sample] APT_Bahamut_AnchorFreeVPN_a40c7cab（Bahamut APT 30.4MB重打包AnchorFree VPN+MasterAccessibilityService+电池白名单教学）"
category: APT攻击
platform: Android
family: Bahamut
sha256: a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0
first_seen: 2025-2026
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a40c7cabf874517f\\a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, APT攻击, Bahamut]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Bahamut_AnchorFreeVPN_a40c7cab（Bahamut APT 30.4MB重打包AnchorFree VPN+MasterAccessibilityService+电池白名单教学）

> **一句话核心结论**：30.4 MB 另一支 Bahamut APT 变体（`com.secure.vpn`，`SECURE VPN`，SDK 29），改用 AnchorFree 商业 VPN SDK（`AFVpnService` + `libhydra.so`）作掩护，植入完全同名的 `MasterAccessibilityService`，并新增 `flag_secure_check`、`dynamic_dex_loader` 与手动关闭电池优化分步教学。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0` |
| 威胁家族 / 平台 | **Bahamut** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动]] |
| 包名 / 应用名 | `com.secure.vpn` / `SECURE VPN` |
| SDK 范围 / 权限数 | `minSdk=23 -> targetSdk=29` / 共 `19` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain ` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, a11y_window_content, dynamic_dex_loader, flag_secure_check, keyguard_pin_check, package_installer_session, type_accessibility_overlay, vpn_service_prepare` |
| 本地样本实体路径 | [a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a40c7cabf874517f/a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a40c7cabf874517f\a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk`) |
| 本地加密归档包（密码 `infected`） | [a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨 VPN SDK 的统一 APT 植入模块**：对比 `b65a8edc`（OpenVPN 底座）与 `a40c7cab`（AnchorFree `libhydra.so` 底座），两者虽更换了完全不同的合法 VPN 载体，却植入一字不差的 `com.example.monitoring.system.services.MasterAccessibilityService`，确凿验证 Bahamut 工业化重打包流水线。
- **保活教学与防截屏侦测**：字符串明文含 `"In most Android devices, open Android's Setting-->Battery-->Battery optimization"` 引导保活，DEX 检出 9 项高敏行为含 `flag_secure_check`、`dynamic_dex_loader`、`keyguard_pin_check` 与 `type_accessibility_overlay`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非官方重打包商业 VPN SDK + `MasterAccessibilityService` + `flag_secure_check` + `dynamic_dex_loader` | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断 VPN 应用索取无障碍权限与跨应用聊天内容采集行为 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_vpn_service`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`functional_trojanized_vpn_app_lure`, `oem_battery_optimization_manual_coaching`
- **对抗规避手法（`evasion_techniques`）**：`full_30mb_anchorfree_sdk_repack`, `flag_secure_check`, `dynamic_dex_loader`, `generic_example_monitoring_service_name`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（5 DEX, 16,103,844 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a40c7cabf874517f/a40c7cabf874517f5d3d069e0377fa9348e10344000e39717c1a6571939ba7c0.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（5 个 DEX 共 16,103,844 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 5 个未加壳 DEX（总计 16,103,844 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
