---
title: "[sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201（2026-11-18 AndroRAT伪Google Service Framework实样：免无障碍清单却内置录屏/虚拟屏/锁屏全套DEX原语）"
category: 高危权限诱导
platform: Android/APK
family: AndroRAT
sha256: 9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031
archive_sha256: 74a3ea19d0d160d7e06c6ea2ab3a084305d26a978024cfdc32987c35b5422008
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9fed0201321ea492\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_mediaprojection_capture
  - android_virtual_display_hijack
  - google_service_framework_impersonation
coercion_mechanisms:
  - google_service_framework_system_label_spoof
evasion_techniques:
  - example_reverseshell2_debug_cert_pkg
  - zero_a11y_manifest_with_full_capture_dex_apis
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] Android_AndroRAT_2026Nov_GoogleServiceFramework_ZeroA11y_9fed0201（2026-11-18 AndroRAT伪Google Service Framework实样：免无障碍清单却内置录屏/虚拟屏/锁屏全套DEX原语）

> **一句话画像**：**2026-11-18** 最新捕获的 **`AndroRAT`** 实样（开源默认包名 `com.example.reverseshell2`，对外标签冒充 **`Google Service Framework`**，16 项权限，`Android Debug` 证书）：Manifest 未声明无障碍或设备管理，却申请了 `CAMERA`、`RECORD_AUDIO`、`READ_CALL_LOG`、`READ_SMS` 并在 DEX 中保留 `mediaprojection_capture`、`virtual_display`、`keyguard_pin_check` 与 `type_accessibility_overlay` 能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `AndroRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `test2.apk` / `2026-11-18` / `2,332,330` 字节 |
| 包名 / 显示名 / TargetSDK | `com.example.reverseshell2` / `'Google Service Framework'` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `16` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, keyguard_pin_check, mediaprojection_capture, type_accessibility_overlay, virtual_display` |
| 本地解包实体路径 | [9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9fed0201321ea492/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9fed0201321ea492\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.apk`) |
| 本地加密归档包（密码 `infected`） | [9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9fed0201321ea4925bdf029b60fb937482da6e15b9d60712f58563eeb56e4031.zip`) |
| 挂载主事件档案 | [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |

## 2. 实际攻击手法与静态逆向实证

- **开源远控低门槛武器化实证**：直接套用 GitHub 开源 `com.example.reverseshell2` 并将显示名改为 `Google Service Framework` 即可绕过纯无障碍检测，证明头部系统组件名称强校验与开源 RAT 家族签名库缺一不可。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_mediaprojection_capture, android_virtual_display_hijack, google_service_framework_impersonation`
  - 诱导/胁迫机制：`google_service_framework_system_label_spoof`
  - 规避与对抗特征：`example_reverseshell2_debug_cert_pkg, zero_a11y_manifest_with_full_capture_dex_apis`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接秒杀 `com.example.reverseshell2` 开源远控包名 + `Android Debug` 证书却自称 `Google Service Framework`。
  - **HSDR（高敏行为识别）**：阻断非系统应用后台静默录音、拍照、读取短信通话记录及反向 Shell 回连。
