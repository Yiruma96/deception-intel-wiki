---
title: "[sample] Android_Mirai_2026Dec_SystemTripleFacadeSDK34_bdabc4ee（2026-12-03 Android 14 Mirai移动僵尸木马bot.apk：伪装System+系统屏保+系统键盘+无障碍+设备管理四重系统外壳）"
category: 高危权限诱导
platform: Android/APK
family: Mirai-Android
sha256: bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e
archive_sha256: e40bafbff953bfd9b865866fe4da8eb91faf273e559263a2db8828d10d598fdf
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bdabc4eef28e4a6d\bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - android_accessibility_hijack
  - android_device_admin_lock
  - android_notification_listener
  - android_ime_and_dream_persistence
coercion_mechanisms:
  - generic_system_service_impersonation
  - system_keyboard_and_screensaver_camouflage
evasion_techniques:
  - android14_sdk34_targeting
  - native_libbot_so_execution
  - quadruple_system_component_masquerade
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] Android_Mirai_2026Dec_SystemTripleFacadeSDK34_bdabc4ee（2026-12-03 Android 14 Mirai移动僵尸木马bot.apk：伪装System+系统屏保+系统键盘+无障碍+设备管理四重系统外壳）

> **一句话画像**：**2026-12-03** 最新在野捕获的 **Android 14 (`SDK 34`)** `Mirai` 移动端木马 `bot.apk`（730 KB）：使用调试证书（`CN=Android Debug`）与随机包名 `com.xeps7mcm7.rv8o7rnt`，却同时伪装成 **`System`、`System Screensaver`（`dream_name`）、`System Keyboard`（`ime_name`）与 `System accessibility service`** 四重系统组件，后台通过 `libbot.so` 执行僵尸网络控制并叠加设备管理与通知监听。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Mirai-Android` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `bot.apk` / `2026-12-03` / `729,936` 字节 |
| 包名 / 显示名 / TargetSDK | `com.xeps7mcm7.rv8o7rnt` / `'System'` / `SDK 34` |
| 权限数 / 无障碍 / 设备管理 / VPN | `26` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android Debug, Organization: Android, Country: US` |
| 本地解包实体路径 | [bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bdabc4eef28e4a6d/bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bdabc4eef28e4a6d\bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.apk`) |
| 本地加密归档包（密码 `infected`） | [bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bdabc4eef28e4a6d6ff403734af600ad470667310b7cdfcb7dd1842694b5048e.zip`) |
| 挂载主事件档案 | [[[事件] Shopper木马伪装系统服务图标诱开无障碍后用透明窗掩护自动关闭Google Play防护案]] |

## 2. 实际攻击手法与静态逆向实证

- **四重系统外衣降低用户排查怀疑**：ARSC 资源同时定义 `app_name="System"`、`dream_name="System Screensaver"`、`ime_name="System Keyboard"` 与 `accessibility_description="System accessibility service"`，无论在输入法、屏保还是无障碍设置页都以“系统内置组件”形象示人。
- **Android 14 适配 + 高危系统权限集合**：26 项权限精准聚焦 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`INSTALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE` 与 `PACKAGE_USAGE_STATS`，并携带原生二进制 `libbot.so`。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_device_admin_lock, android_notification_listener, android_ime_and_dream_persistence`
  - 诱导/胁迫机制：`generic_system_service_impersonation, system_keyboard_and_screensaver_camouflage`
  - 规避与对抗特征：`android14_sdk34_targeting, native_libbot_so_execution, quadruple_system_component_masquerade`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接识别 `Android Debug` 证书 + 非系统分区随机包名却自称 `System / System Keyboard / System Screensaver` 的高置信度伪装，并核验 `libbot.so` 僵尸网络特征。
  - **HSDR（高敏行为识别）**：拦截无障碍+设备管理+通知监听并发激活及异常高频外联发包。
  - **page-tagger / 3B-Agent**：在设置页提示“该 `System` 服务系外部自签安装应用而非系统组件”，打破泛化系统名欺骗。
