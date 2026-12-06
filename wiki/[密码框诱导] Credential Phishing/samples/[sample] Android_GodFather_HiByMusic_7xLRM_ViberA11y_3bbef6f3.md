---
title: "[sample] Android_GodFather_HiByMusic_7xLRM_ViberA11y_3bbef6f3（GodFather银行木马仿海贝音乐com.hiby.music：7枚U+200E零宽字符混淆DEHA Müzik+AOSP泄露密钥+伪Viber无障碍+虚拟屏覆盖全套原语）"
category: 密码框诱导
platform: Android/APK
family: GodFather
sha256: 3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a
archive_sha256: fed2c229c9f25858c4c5ddf39bc9f3e12f5c5d9bc5bece9690472d10d6b6c543
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3bbef6f36e2e673d\3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_overlay_phishing
  - android_virtual_display_hijack
  - android_mediaprojection_capture
coercion_mechanisms:
  - hiby_music_and_viber_service_double_masquerade
  - lockscreen_pin_and_banking_overlay_harvest
evasion_techniques:
  - 7x_unicode_lrm_u200e_and_nbsp_app_name_obfuscation
  - leaked_aosp_platform_test_key_signing
  - native_libviber_so_packaging
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] Android_GodFather_HiByMusic_7xLRM_ViberA11y_3bbef6f3（GodFather银行木马仿海贝音乐com.hiby.music：7枚U+200E零宽字符混淆DEHA Müzik+AOSP泄露密钥+伪Viber无障碍+虚拟屏覆盖全套原语）

> **一句话画像**：`GodFather` 银行木马典型全能实样（4.68 MB，`SDK 31`）：包名仿冒国产无损播放器 **`com.hiby.music`**、无障碍服务又跨品牌仿冒 **`com.viber.voip.InputService`**，应用名 `D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek` 在每个字母间插入 **7 枚不可见 Unicode 从左至右标记 `U+200E` 与不间断空格 `U+00A0`**，采用泄露 AOSP 公钥签名，静态一次性命中 **10 项全套银行劫持 DEX 原语**（`createVirtualDisplay`、`createScreenCaptureIntent`、`TYPE_ACCESSIBILITY_OVERLAY`、`KeyguardManager`、`PackageInstaller$Session`、`dispatchGesture`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `GodFather` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk` / `2023-01-17` / `4,677,804` 字节 |
| 包名 / 显示名 / TargetSDK | `com.hiby.music` / `'D\u200eE\u200eH\u200eA\xa0M\u200eü\u200ez\u200ei\u200ek'` / `SDK 31` |
| 权限数 / 无障碍 / 设备管理 / VPN | `24` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地解包实体路径 | [3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3bbef6f36e2e673d/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3bbef6f36e2e673d\3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.apk`) |
| 本地加密归档包（密码 `infected`） | [3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3bbef6f36e2e673df2620a01463f9b598d0f70c76f450601ec29873d8eba5b7a.zip`) |
| 挂载主事件档案 | [[[事件] GodFather虚拟化宿主与Herodotus与Sturnus与PromptSpy覆盖层木马]] |

## 2. 实际攻击手法与静态逆向实证

- **7× `U+200E` + `U+00A0` 逐字零宽混淆**：肉眼显示为正常土耳其语音乐应用名 `DEHA Müzik`，但原始字节流在几乎每个字符间夹杂 `U+200E`（Left-to-Right Mark），专用于绕过简单品牌名黑名单与人工搜索。
- **十项全能 DEX 攻击原语实测全命中**：单个 APK 同时具备 `a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`KeyguardManager` 锁屏凭据窃取、`MediaProjection` 录屏、`createVirtualDisplay` 隐蔽虚拟屏、`TYPE_ACCESSIBILITY_OVERLAY` 银行密码框覆盖与 `PackageInstaller$Session` 静默装包，并携带 `libviber.so` 与 `libjson.so`。
- **泄露 AOSP 密钥跨样本复现**：使用 `android@android.com` 公开测试密钥签名，与本库多起 `BankBot`/`Pipe`/`Veltrix` 样本共同印证黑产对公开测试证书的规模化滥用。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_virtual_display_hijack, android_mediaprojection_capture`
  - 诱导/胁迫机制：`hiby_music_and_viber_service_double_masquerade, lockscreen_pin_and_banking_overlay_harvest`
  - 规避与对抗特征：`7x_unicode_lrm_u200e_and_nbsp_app_name_obfuscation, leaked_aosp_platform_test_key_signing, native_libviber_so_packaging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：Unicode 规范化检测直接抓获 7 枚 `Cf` 类零宽控制符，叠加 `android@android.com` 黑名单签名 + `com.hiby.music`/`com.viber.voip` 跨品牌包名分裂 + 10 项高危 DEX API 即可 100% 静态阻断。
  - **HSDR（高敏行为识别）**：拦截无障碍服务在金融应用前台期间创建 `VirtualDisplay`、`TYPE_ACCESSIBILITY_OVERLAY` 密码窗或触发 `MediaProjection`。
  - **page-tagger / 3B-Agent**：在覆盖层银行登录页与锁屏 PIN 窃取界面识别跨包名顶层遮罩。
