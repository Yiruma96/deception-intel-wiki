---
title: "[sample] SuperCardX_MirPayCB8PermNFC_31fdaa61（SDK34 8权限仿冒俄本土支付MirPayCB贴卡中继木马）"
category: 密码框诱导
platform: Android
family: SuperCardX
sha256: 31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43
first_seen: 2025-2026
parent_event: "[[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31fdaa61cadd545c\31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip"
attack_surface: ["android_nfc_hce_relay", "android_card_pin_phish"]
coercion_mechanisms: ["fake_mir_pay_payment_app_lure", "tap_card_and_enter_pin_coaching"]
evasion_techniques: ["minimal_8_permission_footprint", "zero_accessibility_service", "weaponized_open_source_nfcgate"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, SuperCardX]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SuperCardX_MirPayCB8PermNFC_31fdaa61（SDK34 8权限仿冒俄本土支付MirPayCB贴卡中继木马）

> **一句话核心结论**：SDK 34 极简 8 权限 SuperCard X+ 变体，直接冒充俄罗斯本土非接支付品牌 **`MirPayCB`**（`com.svzqkoiy.gygflxqn`），完美合理化“打开 NFC 并贴近银行卡”操作要求，配合 `libnfcgate.so` 实时转发 APDU 盗刷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43` |
| 威胁家族 / 平台 | **SuperCardX** / Android |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |
| 包名 / 应用名 | `com.svzqkoiy.gygflxqn` / `MirPayCB` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=34` / 共 `8` 项 |
| 签名证书 | `Common Name: YD, Organization: AU, Country: US` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu, notif_listener_jump, type_accessibility_overlay, vpn_service_prepare, webview_js_interface` |
| 本地样本实体路径 | [31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/31fdaa61cadd545c/31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\31fdaa61cadd545c\31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.apk`) |
| 本地加密归档包（密码 `infected`） | [31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\31fdaa61cadd545c4c859ed255ada413cbb09b2201f047745a7374ec1d54aa43.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高合理性支付品牌伪装**：相比政务/安全证书伪装，冒充 `MirPayCB` 让“请将银行卡贴至手机背面并输入 PIN 激活闪付”极具日常合理性，显著提升社会工程转化率；静态仍暴露随机自签（`CN=YD, O=AU`）与 `libnfcgate.so`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非官方包名/自签冒充 `MirPay` 支付品牌 + `libnfcgate.so` + `HostApduService` | **直接命中** |
| `HSDR` / `3B-Agent` | 校验支付品牌签名合法性，阻断山寨 MirPay 读取银行卡 NFC 与套取 PIN | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_nfc_hce_relay`, `android_card_pin_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_mir_pay_payment_app_lure`, `tap_card_and_enter_pin_coaching`
- **对抗规避手法（`evasion_techniques`）**：`minimal_8_permission_footprint`, `zero_accessibility_service`, `weaponized_open_source_nfcgate`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
