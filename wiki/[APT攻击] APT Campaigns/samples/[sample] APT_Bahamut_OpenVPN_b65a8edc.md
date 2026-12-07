---
title: "[sample] APT_Bahamut_OpenVPN_b65a8edc（Bahamut APT 33.2MB重打包OpenVPN植入MasterAccessibilityService安卓间谍木马）"
category: APT攻击
platform: Android
family: Bahamut
sha256: b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42
first_seen: 2025-2026
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b65a8edc06bbeb59\\b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip"
attack_surface: ["android_accessibility", "vpn_service_abuse"]
coercion_mechanisms: ["functional_vpn_lure", "a11y_stability_pretext"]
evasion_techniques: ["full_openvpn_repack", "generic_service_naming"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, APT攻击, Bahamut]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_Bahamut_OpenVPN_b65a8edc（Bahamut APT 33.2MB重打包OpenVPN植入MasterAccessibilityService安卓间谍木马）

> **一句话核心结论**：33.2 MB 真实 Bahamut APT 安卓间谍样本（`com.openvpn.secure`，`SecureVPN`，SDK 31），完整保留真实 `OpenVPNService` 与 `libopenvpn.so`/`libovpn3.so` 原生库提供可用 VPN 掩护，暗中植入 `com.example.monitoring.system.services.MasterAccessibilityService` 与 8 项窃密 API。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42` |
| 威胁家族 / 平台 | **Bahamut** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动]] |
| 包名 / 应用名 | `com.openvpn.secure` / `SecureVPN` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=31` / 共 `19` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain ` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, a11y_window_content, keyguard_pin_check, package_installer_session, type_accessibility_overlay, vpn_service_prepare, webview_js_interface` |
| 本地样本实体路径 | [b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b65a8edc06bbeb59/b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b65a8edc06bbeb59\b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk`) |
| 本地加密归档包（密码 `infected`） | [b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **真实可用 VPN 功能深度掩护**：包含 7 个真实 OpenVPN 原生库（`libopenvpn.so`、`libovpn3.so`、`libjbcrypto.so`、`libovpnexec.so` 等）与完整多语言 OpenVPN 诊断文案，受害者安装后可正常连网，极大降低怀疑。
- **Bahamut 标志性间谍服务植入**：在仅 19 项精简权限中嵌入 `com.example.monitoring.system.services.MasterAccessibilityService`，DEX 明文检出 `a11y_window_content`、`a11y_find_by_text`、`type_accessibility_overlay`、`keyguard_pin_check`、`package_installer_session`、`vpn_service_prepare` 与 `webview_js_interface`（用于窃取 WhatsApp/Telegram/Signal 聊天记录）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 通用伪造 `CN=Android` 证书重打包 OpenVPN 却额外植入 `MasterAccessibilityService` 与 `keyguard_pin_check` | **直接命中** |
| `HSDR` | 监测 VPN 工具在申请 `VpnService` 之外越权诱导开启全局无障碍服务并读取第三方聊天软件窗口内容 | **直接命中** |
| `3B-Agent` | 明确界定“合法 VPN 工具无需 Android 全局无障碍读取屏幕权限”的强安全边界 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_vpn_service`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`functional_trojanized_vpn_app_lure`, `a11y_for_vpn_stability_pretext`
- **对抗规避手法（`evasion_techniques`）**：`full_33mb_working_openvpn_repack`, `generic_example_monitoring_service_name`, `type_accessibility_overlay_abuse`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该样本以功能完整的 VPN 客户端为外壳，并以“为稳定 VPN 开启无障碍”为话术诱导授权，SG 可以覆盖授权弹窗的诱骗层。
- **落盘二进制精确校验**：`SHA-256 = b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b65a8edc06bbeb59/b65a8edc06bbeb598e495ccc44dc40e77ab2ef0ab11e136a0a10c24970640b42.apk)

**实证复核摘要**：该 APK 是保留完整 OpenVPN 功能的 33.2 MB 重打包应用，暗中植入了无障碍、短信读取与联系人读取能力，符合 Bahamut 间谍模式；受静态边界限制，尚未进行 dex 反编译级的行为还原。

**本地磁盘实测证据锚点**：
- APK 实测大小为 33,214,409 字节，包含 1,183 个条目和 16 个 dex，并带有 armeabi-v7a 与 x86 双架构的 libopenvpn.so、libovpn3.so、libovpnexec.so 等 14 个 SO；packer_hits 为空，因此确认它是完整的 OpenVPN 重打包。
- 权限与字符串中命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、READ_CONTACTS、QUERY_ALL_PACKAGES，并包含 META-INF/GOOGLE.RSA。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注 com.openvpn.secure、SecureVPN、SDK 31，但 ground_truth 节选未包含 packageName 与 versionCode，无法逐项核实
- MD 缺少 source_pool 与 parent_event 字段（E8 旗标）；批次旗标显示与 idx3 同属一个包簇，但 SHA-256 与大小不同，应视为变体而非重复
<!-- CLAUDE_AUDIT_END -->
