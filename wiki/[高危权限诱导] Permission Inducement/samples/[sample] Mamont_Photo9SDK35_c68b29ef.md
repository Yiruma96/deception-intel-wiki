---
title: "[sample] Mamont_Photo9SDK35_c68b29ef（SDK35 零无障碍俄语Photo 9 штук混排诱饵+NP南京签名+定向过滤即时会话通知）"
category: 高危权限诱导
platform: Android
family: Mamont
sha256: c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0
first_seen: 2025-2026
parent_event: "[[[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68b29ef6a0f8d49\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip"
attack_surface: ["android_notification_listener", "android_default_sms"]
coercion_mechanisms: ["fake_photo_album_9_items_lure", "notification_access_and_default_sms_coercion"]
evasion_techniques: ["target_sdk_35_zero_accessibility", "mixed_latin_cyrillic_label", "notification_filter_ongoing_conversations_alerting", "np_nanjing_packer_cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Mamont]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Mamont_Photo9SDK35_c68b29ef（SDK35 零无障碍俄语Photo 9 штук混排诱饵+NP南京签名+定向过滤即时会话通知）

> **一句话核心结论**：适配 Android 15（`targetSdk=35`）的 Mamont 样本，以社交私信高频诱饵 `'Photo (9 штук)'`（拉丁/西里尔混排）诱导侧载，完全不声明无障碍服务，专门配置通知监听元数据 `default_filter_types="ongoing|conversations|alerting"` 精准过滤并窃取银行与聊天验证码。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0` |
| 威胁家族 / 平台 | **Mamont** / Android |
| 捕获日期（MalwareBazaar） | `2025-2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Mamont安卓短信银行木马伪装包裹追踪占2026一季度银行木马七成]] |
| 包名 / 应用名 | `ru.putisha.gay` / `Photo (9 штук)` |
| SDK 范围 / 权限数 | `minSdk=25 -> targetSdk=35` / 共 `21` 项 |
| 签名证书 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 敏感 API 命中 | `a11y_find_by_text, default_sms_change, notif_listener_jump` |
| 本地样本实体路径 | [c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c68b29ef6a0f8d49/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c68b29ef6a0f8d49\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.apk`) |
| 本地加密归档包（密码 `infected`） | [c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c68b29ef6a0f8d4945665264e33d8fe32ff4ccc1935d20eb9f18497330e4c5c0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Android 15 精准通知过滤器滥用**：在 Manifest 通知监听服务元数据中显式配置 `default_filter_types="ongoing|conversations|alerting"` 且排除 `silent|system`，屏蔽低价值静音通知、只精准截留银行交易短信与即时通讯 OTP，并搭配 `default_sms_change` 与 `notif_listener_jump`。
- **NP 南京证书与跨字母混排**：包名 `ru.putisha.gay`，由常见加固工具测试证书 `CN=np, L=南京` 签发，应用名检出拉丁/西里尔跨脚本混排可疑标记。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `CN=np, L=南京` 测试签 + 假相册名却声明通知监听定向会话过滤 + 默认短信抢占 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截“查看 9 张照片”却请求系统通知使用权与默认短信角色的强语义矛盾 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_photo_album_9_items_lure`, `notification_access_and_default_sms_coercion`
- **对抗规避手法（`evasion_techniques`）**：`target_sdk_35_zero_accessibility`, `mixed_latin_cyrillic_label`, `notification_filter_ongoing_conversations_alerting`, `np_nanjing_packer_cert`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
