---
title: "[sample] Anatsa_QRScannerBlackscreen_ddabe599（NP南京签名假QR扫描插件：仅17权限集齐零亮度黑屏+录屏+锁屏侦测+无障碍）"
category: 高危权限诱导
platform: Android
family: Anatsa
sha256: ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32
first_seen: 2025-2026
parent_event: "[[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ddabe5999dbc9ffb\ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip"
attack_surface: ["android_accessibility", "android_media_projection", "android_blackscreen_hvnc"]
coercion_mechanisms: ["fake_qr_scanner_addon_lure"]
evasion_techniques: ["np_nanjing_packer_cert", "screen_brightness_zero_stealth", "target_sdk_28_downgrade", "dynamic_dex_loader"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, Anatsa]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Anatsa_QRScannerBlackscreen_ddabe599（NP南京签名假QR扫描插件：仅17权限集齐零亮度黑屏+录屏+锁屏侦测+无障碍）

> **一句话核心结论**：伪装成 `QR Code Scanner: Add-on Recognizer`（`com.rmowa.wpamz`）的 Anatsa 变体，压低 `targetSdk=28` 并采用 `CN=np, L=南京, 江苏` 加固测试签，在仅 17 项权限内直接集成无障碍、`screen_brightness_zero` 黑屏、`mediaprojection_capture` 录屏与 `keyguard_pin_check`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32` |
| 威胁家族 / 平台 | **Anatsa** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anatsa TeaBot借Play商店PDF与清理工具热更新波及831家金融机构]] |
| 包名 / 应用名 | `com.rmowa.wpamz` / `QR Code Scanner: Add-on Recognizer` |
| SDK 范围 / 权限数 | `minSdk=24 -> targetSdk=28` / 共 `17` 项 |
| 签名证书 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` |
| DEX 敏感 API 命中 | `dynamic_dex_loader, keyguard_pin_check, mediaprojection_capture, screen_brightness_zero, webview_js_interface` |
| 本地样本实体路径 | [ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ddabe5999dbc9ffb/ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ddabe5999dbc9ffb\ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.apk`) |
| 本地加密归档包（密码 `infected`） | [ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ddabe5999dbc9ffbc8b804a7ea6bb61415bc88e346b2d2c0d53bfff9dcc88d32.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简权限 + 黑屏远控全套**：与传统 40+ 权限重型银行木马不同，仅申请 17 项权限即完成无障碍控屏、零亮度黑屏掩护、录屏与锁屏密码侦测，并借 `dynamic_dex_loader` 动态扩展银行注入列表。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `CN=np, L=南京` 证书 + 二维码工具却含 `screen_brightness_zero` + `mediaprojection_capture` + 无障碍 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截扫码工具诱导开启无障碍与录屏并调零屏幕亮度实施后台操作 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_media_projection`, `android_blackscreen_hvnc`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_qr_scanner_addon_lure`
- **对抗规避手法（`evasion_techniques`）**：`np_nanjing_packer_cert`, `screen_brightness_zero_stealth`, `target_sdk_28_downgrade`, `dynamic_dex_loader`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
