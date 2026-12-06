---
title: "[sample] SuperCardX_GosuslugiNFC_54eac45f（SDK34 仅10权限零无障碍：冒充俄政务Gosuslugi的libnfcgate.so贴卡NFC中继盗刷）"
category: 密码框诱导
platform: Android
family: SuperCardX
sha256: 54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed
first_seen: 2025-2026
parent_event: "[[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\54eac45f3f5ac121\54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip"
attack_surface: ["android_nfc_hce_relay", "android_notification_listener", "android_card_pin_phish"]
coercion_mechanisms: ["fake_russian_egov_gosuslugi_verification_lure", "tap_bank_card_and_enter_pin_coaching"]
evasion_techniques: ["minimal_10_permission_footprint", "zero_accessibility_service", "weaponized_open_source_nfcgate", "target_sdk_34_adaptation"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, SuperCardX]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SuperCardX_GosuslugiNFC_54eac45f（SDK34 仅10权限零无障碍：冒充俄政务Gosuslugi的libnfcgate.so贴卡NFC中继盗刷）

> **一句话核心结论**：23.5 MB SDK 34 SuperCard X+ 实测样本，冒充俄罗斯官方电子政务验证应用 `'Гос Услуги Верификация клиента'`，全清单仅 **10 项权限且完全无无障碍服务**，内部直接夹带 `libnfcgate.so` 与开源 NFCGate 原始免责声明，借 HCE 卡模拟实时中继实体银行卡与诱骗 PIN 码。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed` |
| 威胁家族 / 平台 | **SuperCardX** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |
| 包名 / 应用名 | `com.ykhcdsvo.rsgvutid` / `Гос Услуги Верификация клиента` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=34` / 共 `10` 项 |
| 签名证书 | `Common Name: YQ, Organization: IU, Country: US` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu, notif_listener_jump, type_accessibility_overlay, vpn_service_prepare, webview_js_interface` |
| 本地样本实体路径 | [54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/54eac45f3f5ac121/54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\54eac45f3f5ac121\54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.apk`) |
| 本地加密归档包（密码 `infected`） | [54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **学术工具武器化铁证**：原生库直接包含 `libnfcgate.so`，资源字符串保留开源研究项目 NFCGate 原文 `about_text: "<p><b>DISCLAIMER</b>: This application was built for research purposes only."`，确凿证明 SuperCard X+ 为开源 NFCGate 的黑产商业改包分支。
- **10 权限零无障碍绕过传统评分**：适配 Android 14（`targetSdk=34`），完全不声明 `BIND_ACCESSIBILITY_SERVICE`，仅注册 `HostApduService`（`com.ykhcdsvo.rsgvutid.nfc.hce.ApduService`）与 `NotificationListenerService`，却在 DEX 检出 10 项高敏 API（`nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`keyguard_pin_check`、`webview_js_interface`）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非政务签名冒充俄政务品牌 + `libnfcgate.so` + `HostApduService` 与 `NotificationListener` 异常组合 | **直接命中** |
| `HSDR` | 监测非钱包/银行应用激活 NFC IsoDep/HCE 中继并同步拉起通知监听权限 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识破假政务核验界面诱导“将银行卡贴近手机背面并输入 4 位卡密”的高危 NFC 盗刷话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_nfc_hce_relay`, `android_notification_listener`, `android_card_pin_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_russian_egov_gosuslugi_verification_lure`, `tap_bank_card_and_enter_pin_coaching`
- **对抗规避手法（`evasion_techniques`）**：`minimal_10_permission_footprint`, `zero_accessibility_service`, `weaponized_open_source_nfcgate`, `target_sdk_34_adaptation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
