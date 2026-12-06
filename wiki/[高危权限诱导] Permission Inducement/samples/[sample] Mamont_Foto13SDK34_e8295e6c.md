---
title: "[sample] Mamont_Foto13SDK34_e8295e6c（SDK34 仅12权限零无障碍：默认模板包名com.example.application假Foto(13).窃密）"
category: 高危权限诱导
platform: Android
family: Mamont
sha256: e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd
first_seen: 2025-2026
parent_event: "[[[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e8295e6cfc8fbc9d\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip"
attack_surface: ["android_notification_listener", "android_default_sms"]
coercion_mechanisms: ["fake_photo_file_foto13_lure"]
evasion_techniques: ["minimal_12_permission_footprint", "zero_accessibility_service", "default_example_package_name", "target_sdk_34_adaptation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Mamont]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Mamont_Foto13SDK34_e8295e6c（SDK34 仅12权限零无障碍：默认模板包名com.example.application假Foto(13).窃密）

> **一句话核心结论**：SDK 34 极简 12 权限 Mamont 样本，甚至未改掉 Android Studio 默认模板包名 `com.example.application`，应用名伪装成私信常见文件 `'Foto(13).'`，零无障碍仅靠 `NotificationListener` + `default_sms_change` 窃取银行短信验证码，DEX 仍保留 `type_accessibility_overlay` 与 `keyguard_pin_check`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd` |
| 威胁家族 / 平台 | **Mamont** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Mamont 假快递包裹追踪APK（2025全球第一大Android银行木马）]] |
| 包名 / 应用名 | `com.example.application` / `Foto(13).` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=34` / 共 `12` 项 |
| 签名证书 | `Common Name: akodpofkkaiidoapodjjajdomsls, Organizational Unit: akodpofkkaiidoapodjjajdomsls, Organization: akodpofkkaiidoapo` |
| DEX 敏感 API 命中 | `a11y_find_by_id, a11y_find_by_text, default_sms_change, keyguard_pin_check, notif_listener_jump, type_accessibility_overlay` |
| 本地样本实体路径 | [e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e8295e6cfc8fbc9d/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e8295e6cfc8fbc9d\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.apk`) |
| 本地加密归档包（密码 `infected`） | [e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **低门槛快餐化投毒特征**：使用默认示例包名 `com.example.application` 与键盘乱敲式证书 `CN=akodpofkkaiidoapodjjajdomsls`，面向 Android 14（`targetSdk=34`）以仅 12 权限精准收割短信与通知栏 OTP。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 默认模板包名 `com.example.application` + 假照片名 `Foto(13).` + 通知监听/默认短信组合 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断相册/图片文件名伪装应用请求系统通知监听与默认短信角色 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_photo_file_foto13_lure`
- **对抗规避手法（`evasion_techniques`）**：`minimal_12_permission_footprint`, `zero_accessibility_service`, `default_example_package_name`, `target_sdk_34_adaptation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
