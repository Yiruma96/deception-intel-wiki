---
title: "[sample] GodFather_ExpressVPN_MYTMuzik_138551cd（双重包名劫持ExpressVPN+Viber无障碍类+OPPO白名单）"
category: 高危权限诱导
platform: Android
family: GodFather
sha256: 138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4
first_seen: 2023-02-01
parent_event: "[[[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\138551cd96762283\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip"
attack_surface: ["android_accessibility", "android_overlay", "android_notification_listener", "android_media_projection", "android_package_installer_session"]
coercion_mechanisms: ["fake_music_app_lure", "manual_settings_fallback_prompt"]
evasion_techniques: ["hijacked_expressvpn_package_name", "hijacked_viber_accessibility_class", "oppo_oem_safe_permission", "type_accessibility_overlay_abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, GodFather]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] GodFather_ExpressVPN_MYTMuzik_138551cd（双重包名劫持ExpressVPN+Viber无障碍类+OPPO白名单）

> **一句话核心结论**：GodFather 样本（6.10 MB，SDK 31）呈现罕见的“跨品牌三重拼贴伪装”：包名劫持 `com.expressvpn.vpn`、桌面冒充土耳其音乐应用 `MYT Müzik`、无障碍服务类名劫持 `com.viber.voip.InputService`，并内嵌 `OPPO_COMPONENT_SAFE` 厂商适配与 10 类控屏/录屏/锁屏侦测 API。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4` |
| 威胁家族 / 平台 | **GodFather** / Android |
| 捕获日期（MalwareBazaar） | `2023-02-01` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] GodFather 2025新型虚拟化安卓银行木马在沙箱容器内运行真银行App劫持]] |
| 包名 / 应用名 | `com.expressvpn.vpn` / `MYT Müzik` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=31` / 共 `22` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地样本实体路径 | [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/138551cd96762283/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\138551cd96762283\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.apk`) |
| 本地加密归档包（密码 `infected`） | [138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\138551cd967622832f8a816ea1697a5d08ee66c379d32d8a6bd7fca9fdeaecc4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨品牌三重身份拼贴**：APK 包名直接盗用 `com.expressvpn.vpn`，桌面显示为土耳其热门音乐下载工具 `MYT Müzik`，而 Manifest 中注册的无障碍服务类名却伪装为即时通讯软件 Viber 的 `com.viber.voip.InputService`（证书为通用伪造 `CN=Android`）。
- **国产厂商定制权限与降级文案**：清单除无障碍、悬浮窗、通知监听与电池白名单外，显式申请 `OPPO_COMPONENT_SAFE` 权限以规避国产 ROM 后台查杀；字符串资源内置兜底提示 `"Could not find the default accessibility settings activity. Please configure..."` 应对定制系统设置页路径差异。
- **完整控屏窃密武器库**：DEX 明文检出 10 项高敏行为，涵盖 `a11y_dispatch_gesture`、`type_accessibility_overlay`（借无障碍层免悬浮窗权限遮屏）、`keyguard_pin_check`、`mediaprojection_capture`、`virtual_display` 与 `package_installer_session`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 包名（ExpressVPN）/应用名（MYT Müzik）/服务类（Viber）/签名证书四重身份严重冲突 + 10 项高敏 DEX API | **直接命中** |
| `HSDR` | 监测音乐类应用跳转无障碍设置页并申请 `TYPE_ACCESSIBILITY_OVERLAY` 与录屏权限 | **直接命中** |
| `3B-Agent` | 识别音乐播放器与无障碍+录屏+包安装能力的强语义矛盾 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_notification_listener`, `android_media_projection`, `android_package_installer_session`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_music_app_lure`, `manual_settings_fallback_prompt`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_expressvpn_package_name`, `hijacked_viber_accessibility_class`, `oppo_oem_safe_permission`, `type_accessibility_overlay_abuse`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
