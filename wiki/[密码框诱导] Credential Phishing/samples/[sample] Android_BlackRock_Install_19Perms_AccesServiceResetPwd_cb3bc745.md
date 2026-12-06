---
title: "[sample] Android_BlackRock_Install_19Perms_AccesServiceResetPwd_cb3bc745（BlackRock 337应用覆盖木马实样Install：19权限+三英文词包名leg.tilt.rocket+无障碍AccesService+黑屏改密）"
category: 密码框诱导
platform: Android/APK
family: BlackRock
sha256: cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051
archive_sha256: 959265063e527f637e4653bb7f2ab63f30d0aa3385b119579b286d14af46bb19
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cb3bc74583a9db08\cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_overlay_phishing
  - android_device_admin_lock
coercion_mechanisms:
  - generic_install_update_lure
evasion_techniques:
  - three_word_natural_pkg_leg_tilt_rocket
  - leaked_aosp_test_key_19_perms
  - screen_brightness_zero_plus_reset_pwd
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] BlackRock 覆盖337款社交约会与金融应用Android木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] Android_BlackRock_Install_19Perms_AccesServiceResetPwd_cb3bc745（BlackRock 337应用覆盖木马实样Install：19权限+三英文词包名leg.tilt.rocket+无障碍AccesService+黑屏改密）

> **一句话画像**：以覆盖 **337 款金融、社交与约会应用登录界面** 闻名的 **`BlackRock`** 家族在野实样（显示名 `Install`，三英文词自然包名 `leg.tilt.rocket`，19 项权限，`a11y=1` + `admin=1`，泄露 AOSP 公钥）：保留标志性无障碍组件拼写 **`north.snap.AccesService`**（印证其与 `LokiBot`/`Xerxes`/`ERMAC` 同源演化谱系），集齐 `device_admin_reset_pwd`、`screen_brightness_zero`、`DexClassLoader` 与全量 SMS 权限实施静默覆盖窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `BlackRock` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `CB3BC74583A9DB083753AD994AD7B99A26E584DCB12ADC6EFC8699DCEFDC7051.apk` / `2021-05-14` / `3,830,677` 字节 |
| 包名 / 显示名 / TargetSDK | `leg.tilt.rocket` / `'Install'` / `SDK 28` |
| 权限数 / 无障碍 / 设备管理 / VPN | `19` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `device_admin_reset_pwd, dynamic_dex_loader, screen_brightness_zero` |
| 本地解包实体路径 | [cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cb3bc74583a9db08/cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cb3bc74583a9db08\cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.apk`) |
| 本地加密归档包（密码 `infected`） | [cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cb3bc74583a9db083753ad994ad7b99a26e584dcb12adc6efc8699dcefdc7051.zip`) |
| 挂载主事件档案 | [[[事件] BlackRock 覆盖337款社交约会与金融应用Android木马]] |

## 2. 实际攻击手法与静态逆向实证

- **`BlackRock` <-> `ERMAC` 跨家族 `AccesService` 拼写基因实证**：直接对比 Wave 33 `ERMAC`（`51f9c37c`）与本实样 `BlackRock`（`cb3bc745`），二者均共享完全相同的拼写错误无障碍类名 `AccesService` 与泄露 AOSP 公钥，为家族谱系溯源提供直接源码级佐证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_device_admin_lock`
  - 诱导/胁迫机制：`generic_install_update_lure`
  - 规避与对抗特征：`three_word_natural_pkg_leg_tilt_rocket, leaked_aosp_test_key_19_perms, screen_brightness_zero_plus_reset_pwd`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 `AccesService` 家族类名 + 泄露 AOSP 公钥 + `Install` 泛化诱饵名 + 19 权限含无障碍/设备管理/黑屏/改密。
  - **HSDR（高敏行为识别）**：拦截无障碍获权后调零屏幕亮度并针对 337 款目标 App 弹出登录/绑卡覆盖窗。
  - **page-tagger / 3B-Agent**：在跨应用 WebView 钓鱼密码/信用卡表单瞬间拦截。
