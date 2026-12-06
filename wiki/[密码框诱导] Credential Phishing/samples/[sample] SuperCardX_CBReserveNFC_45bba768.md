---
title: "[sample] SuperCardX_CBReserveNFC_45bba768（SDK34 仅10权限零无障碍：冒充俄央行ЦБРезерв+的NFCGate贴卡中继木马）"
category: 密码框诱导
platform: Android
family: SuperCardX
sha256: 45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1
first_seen: 2025-2026
parent_event: "[[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45bba7681e5a2c35\45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip"
attack_surface: ["android_nfc_hce_relay", "android_notification_listener", "android_card_pin_phish"]
coercion_mechanisms: ["fake_central_bank_reserve_lure", "tap_bank_card_and_enter_pin_coaching"]
evasion_techniques: ["minimal_10_permission_footprint", "zero_accessibility_service", "weaponized_open_source_nfcgate", "randomized_package_and_cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, SuperCardX]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SuperCardX_CBReserveNFC_45bba768（SDK34 仅10权限零无障碍：冒充俄央行ЦБРезерв+的NFCGate贴卡中继木马）

> **一句话核心结论**：21.1 MB SDK 34 同家族变体，将外观切换为俄罗斯央行资产保护诱饵 `'ЦБРезерв+'`（包名 `com.lvzzgakt.schovlyz`，自签 `CN=QN, O=RW`），同样保持仅 10 项权限、零无障碍与 `libnfcgate.so` + `HostApduService` 标准化流水线结构。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1` |
| 威胁家族 / 平台 | **SuperCardX** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |
| 包名 / 应用名 | `com.lvzzgakt.schovlyz` / `ЦБРезерв+` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=34` / 共 `10` 项 |
| 签名证书 | `Common Name: QN, Organization: RW, Country: US` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu, notif_listener_jump, type_accessibility_overlay, vpn_service_prepare, webview_js_interface` |
| 本地样本实体路径 | [45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/45bba7681e5a2c35/45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\45bba7681e5a2c35\45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.apk`) |
| 本地加密归档包（密码 `infected`） | [45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\45bba7681e5a2c3512e6337baed739d3af30af5bfc9ffe0ae18e211e068274a1.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **批量换皮 MaaS 流水线实证**：与 `54eac45f` 共享完全一致的 10 权限结构、10 项 DEX API 集合、`libnfcgate.so` 及 NFCGate 免责声明残留，仅更换随机双段包名、自签名证书与央行主题名称，实证 NFC 盗刷 MaaS 已实现分钟级定向换皮。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 央行/金融机构品牌冒名 + `libnfcgate.so` + `HostApduService` 家族指纹 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截非银行应用在假监管核验界面诱导贴卡中继与输入银行卡 PIN | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_nfc_hce_relay`, `android_notification_listener`, `android_card_pin_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_central_bank_reserve_lure`, `tap_bank_card_and_enter_pin_coaching`
- **对抗规避手法（`evasion_techniques`）**：`minimal_10_permission_footprint`, `zero_accessibility_service`, `weaponized_open_source_nfcgate`, `randomized_package_and_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
