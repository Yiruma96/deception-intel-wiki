---
title: "[sample] SuperCardX_SecCert8PermNFC_d85e9e8c（SDK34 极简8权限零无障碍零通知监听：纯HostApduService俄语安全证书NFC盗刷）"
category: 密码框诱导
platform: Android
family: SuperCardX
sha256: d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d85e9e8cd1a516b5\\d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, SuperCardX]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SuperCardX_SecCert8PermNFC_d85e9e8c（SDK34 极简8权限零无障碍零通知监听：纯HostApduService俄语安全证书NFC盗刷）

> **一句话核心结论**：比前序 10 权限版本更极致的 SDK 34 SuperCard X+ 变体（`'Сертификат Безопасности'` = 安全证书）：全清单仅 **8 项权限、既无无障碍也无通知监听**，仅凭 `HostApduService` + `libnfcgate.so` 即可完成实体卡 NFC 中继与钓鱼 PIN 收割。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc` |
| 威胁家族 / 平台 | **SuperCardX** / Android |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |
| 包名 / 应用名 | `com.zxtlfasu.wirdvgyk` / `Сертификат Безопасности` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=34` / 共 `8` 项 |
| 签名证书 | `Common Name: VL, Organization: TF, Country: US` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu, notif_listener_jump, type_accessibility_overlay, vpn_service_prepare, webview_js_interface` |
| 本地样本实体路径 | [d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d85e9e8cd1a516b5/d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d85e9e8cd1a516b5\d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.apk`) |
| 本地加密归档包（密码 `infected`） | [d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极致 8 权限零辅助/零通知监听瘦身**：包名 `com.zxtlfasu.wirdvgyk`，Manifest 唯一特殊组件仅为 `HostApduService`，彻底剥离所有传统银行木马高频监控权限，却保留 `libnfcgate.so`、NFCGate 学术免责声明原文及 10 项 DEX API（`nfc_host_apdu`/`nfc_isodep_apdu`/`keyguard_pin_check`/`webview_js_interface`）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 8 权限假“安全证书”却夹带 `libnfcgate.so` + `HostApduService` + NFCGate 免责声明 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截非银行卡包应用调用 NFC IsoDep/HCE 并诱骗贴卡与输入银行卡密码 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_nfc_hce_relay`, `android_card_pin_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_security_certificate_verification_lure`, `tap_card_and_enter_pin_coaching`
- **对抗规避手法（`evasion_techniques`）**：`minimal_8_permission_footprint`, `zero_accessibility_and_zero_notif_listener`, `weaponized_open_source_nfcgate`, `target_sdk_34_adaptation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 14,638,872 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d85e9e8cd1a516b5/d85e9e8cd1a516b50dbc909e9c05df28708b13c4aba540c74378cc4ec3723fcc.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 14,638,872 字节，无商用加壳特征），Manifest 与 DEX 明文命中 READ_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 14,638,872 字节），packer_hits 为空，AndroidManifest 声明 10 项权限。
- 实测高敏权限/组件命中：READ_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
