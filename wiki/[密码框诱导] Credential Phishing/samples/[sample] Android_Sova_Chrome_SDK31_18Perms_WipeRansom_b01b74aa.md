---
title: "[sample] Android_Sova_Chrome_SDK31_18Perms_WipeRansom_b01b74aa（Sova银行覆盖与勒索木马仿Chrome：SDK 31仅18权限+泄露AOSP密钥+引导开启无障碍+远程擦除device_admin_wipe与Cookie窃密）"
category: 密码框诱导
platform: Android/APK
family: Sova
sha256: b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52
archive_sha256: edab713fc4e0cff5840744f6ca6628366f8527e98215285d48b5b532acbf5ab7
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b01b74aaf249d074\b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_overlay_phishing
  - android_session_cookie_theft
  - android_remote_wipe_capability
coercion_mechanisms:
  - fake_chrome_enable_accessibility_message_lure
evasion_techniques:
  - compact_18_permissions_sdk31
  - leaked_aosp_test_key_signing
  - dynamic_dex_loader_cookie_and_overlay
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-33
---

# [sample] Android_Sova_Chrome_SDK31_18Perms_WipeRansom_b01b74aa（Sova银行覆盖与勒索木马仿Chrome：SDK 31仅18权限+泄露AOSP密钥+引导开启无障碍+远程擦除device_admin_wipe与Cookie窃密）

> **一句话画像**：知名防卸载银行覆盖与加密勒索木马 **`Sova`** 实样（`com.gdwicoopc.mlwmelkys`，`SDK 31`，仅 **18 项权限**，`a11y=1`，泄露 AOSP 公钥）：冒充 `Chrome` 并以直白文案 `Enable accessibility access` 诱导授权，仅用 18 项权限即同时集成 `device_admin_wipe`、`DexClassLoader`、`QUERY_ALL_PACKAGES`、`REQUEST_DELETE/INSTALL_PACKAGES` 与短信拦截，用于劫持网银登录框、窃取已登录会话 Cookie 及阻断卸载。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `Sova` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `B01B74AAF249D0740F541C081C0C0DE4BF455B4B68F2634FAB6CF8AAFCD95D52.apk` / `2022-08-12` / `2,439,146` 字节 |
| 包名 / 显示名 / TargetSDK | `com.gdwicoopc.mlwmelkys` / `'Chrome'` / `SDK 31` |
| 权限数 / 无障碍 / 设备管理 / VPN | `18` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `device_admin_wipe, dynamic_dex_loader` |
| 本地解包实体路径 | [b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b01b74aaf249d074/b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b01b74aaf249d074\b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.apk`) |
| 本地加密归档包（密码 `infected`） | [b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip`) |
| 挂载主事件档案 | [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **18 权限高致死性银行木马实证**：虽未在 Manifest 显式注册传统 `DeviceAdminReceiver`，但 DEX 仍含 `wipeData` 与动态 DEX 能力，印证 `Sova` 以精简清单配合无障碍防卸载保护自身持续驻留。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_session_cookie_theft, android_remote_wipe_capability`
  - 诱导/胁迫机制：`fake_chrome_enable_accessibility_message_lure`
  - 规避与对抗特征：`compact_18_permissions_sdk31, leaked_aosp_test_key_signing, dynamic_dex_loader_cookie_and_overlay`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中伪 `Chrome`（非 `com.android.chrome`）+ 泄露 AOSP 公钥 + `enable_accessibility_message` + `wipeData`/`DexClassLoader`。
  - **HSDR（高敏行为识别）**：拦截假 Chrome 监听银行应用并弹出 WebView 凭据覆盖窗或阻止用户进入卸载页面。
  - **page-tagger / 3B-Agent**：在无障碍诱导弹窗与银行覆盖页双重阻断。
