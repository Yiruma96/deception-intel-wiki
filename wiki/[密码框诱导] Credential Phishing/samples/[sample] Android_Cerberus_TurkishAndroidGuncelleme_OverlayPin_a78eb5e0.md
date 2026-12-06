---
title: "[sample] Android_Cerberus_TurkishAndroidGuncelleme_OverlayPin_a78eb5e0（Cerberus土耳其语系统更新实样Android Güncelleme：28权限+悬浮窗+黑屏+锁屏窃PIN+WebView银行注入）"
category: 密码框诱导
platform: Android/APK
family: Cerberus
sha256: a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81
archive_sha256: 29e5337d024e3888ae414272bf00c91e418276dde867209b7a56e98f362281ed
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a78eb5e01531b42d\a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_overlay_phishing
  - android_lockscreen_pin_harvest
  - android_device_admin_lock
coercion_mechanisms:
  - turkish_android_system_update_guncelleme_lure
evasion_techniques:
  - leaked_aosp_test_key_signing
  - screen_brightness_zero_cloak
  - lizard_ketchup_randomized_a11y_pkg
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] Android_Cerberus_TurkishAndroidGuncelleme_OverlayPin_a78eb5e0（Cerberus土耳其语系统更新实样Android Güncelleme：28权限+悬浮窗+黑屏+锁屏窃PIN+WebView银行注入）

> **一句话画像**：瞄准土耳其银行用户的 **`Cerberus`** 实样 **`Android Güncelleme`**（“安卓更新”，`com.share.seed`，`SDK 30`，28 项权限，`a11y=1` + `admin=1`，泄露 AOSP 公钥）：无障碍标签直接仿冒系统更新 `Android Güncelleme`（内部类名为奇特随机英文词 `com.lizard.ketchup.xvrcwxapn.ctld`），完整命中 `ACTION_MANAGE_OVERLAY_PERMISSION`、`keyguard_pin_check`、`screen_brightness_zero`、`webview_js_interface`、`DexClassLoader` 与录音/短信权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Cerberus` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `base.apk` / `2023-12-05` / `1,793,026` 字节 |
| 包名 / 显示名 / TargetSDK | `com.share.seed` / `'Android Güncelleme'` / `SDK 30` |
| 权限数 / 无障碍 / 设备管理 / VPN | `28` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `dynamic_dex_loader, keyguard_pin_check, screen_brightness_zero, webview_js_interface` |
| 本地解包实体路径 | [a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a78eb5e01531b42d/a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a78eb5e01531b42d\a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.apk`) |
| 本地加密归档包（密码 `infected`） | [a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip`) |
| 挂载主事件档案 | [[[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密]] |

## 2. 实际攻击手法与静态逆向实证

- **全栈银行覆盖 + 黑屏掩护 + 锁屏窃密四联原语**：单实样精准验证土耳其区网银覆盖木马同时具备锁屏 PIN 窃取与屏幕调黑能力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_lockscreen_pin_harvest, android_device_admin_lock`
  - 诱导/胁迫机制：`turkish_android_system_update_guncelleme_lure`
  - 规避与对抗特征：`leaked_aosp_test_key_signing, screen_brightness_zero_cloak, lizard_ketchup_randomized_a11y_pkg`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出泄露 AOSP 公钥 + 冒充 `Android Güncelleme` 系统更新 + 无障碍/设备管理/悬浮窗/黑屏/WebView JSInterface 组合。
  - **HSDR（高敏行为识别）**：拦截假系统更新拉起土耳其网银覆盖页或窃取锁屏密码。
  - **page-tagger / 3B-Agent**：在土耳其语系统更新引导弹窗与高仿网银覆盖层双重截断。
