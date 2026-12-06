---
title: "Android 2026-12 俄语投票 GolosRu（四冠权限 a11y+admin+notif+vpn + 43 权限 14 项全栈 DEX + 假白域 API 混淆实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "GolosRu-Aether-SpyRAT"
sha256: "e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e33e0e623528c21c\e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip"
parent_page: "[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-DeviceAdmin-Lock", "Android-Notification-Listener", "Android-VpnService-MITM", "Android-MediaProjection-ScreenSpy", "Android-WirelessADB-Abuse"]
coercion_mechanisms: ["forced-enable-google-play-services-lure", "device-management-automation-pretext", "hidden-zero-launcher-persistence"]
evasion_techniques: ["quadruple-component-zero-launcher", "obfuscated-r-prefix-arsc-keys", "decoy-benign-cloud-api-chaff-urls", "unsigned-or-stripped-v1-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2026-12 俄语投票 GolosRu（四冠权限 a11y+admin+notif+vpn + 43 权限 14 项全栈 DEX + 假白域 API 混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897` |
| **归档 SHA-256（MalwareBazaar）** | `e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897` |
| **原始文件名 / 类型** | `aether_s4_ZaPOzQUOun_e33e0e623528.apk` / `apk`（`8,526,212` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `GolosRu-Aether-SpyRAT` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `Aether, Android, apk, RAT` |
| **本地解包实样路径** | [e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e33e0e623528c21c/e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e33e0e623528c21c\e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.apk`) |
| **本地原始加密归档路径** | [e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e33e0e623528c21c0e8271495b03c3e730943765167e3a8e261c489e99086897.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的极端高危全能远控实样 `GolosRu`（`aether_s4_ZaPOzQUOun`，`pkg=com.softlab.sync`，`targetSdk=34`，**43 项权限**）。样本在 Manifest 同时集齐 **`AccessibilityService` + `DeviceAdminReceiver` + `NotificationListenerService` + `VpnService` 四冠组件** 且 `launchers=0`，DEX 更是命中全部 **14 项顶级劫持原语**（含 `wireless_adb_pair`、`virtual_display`、`mediaprojection_capture`、`call_forwarding_ussd`、`keyguard_pin_check`、`package_installer_session`）。更值得注意的是，样本在 DEX 中成批填充 **`api[.]adobe[.]io`、`api[.]airtable[.]com/v0/appXXXXXXXX/Table`、`api[.]alchemy[.]com/v2/getNFTs`、`api[.]algolia[.]com`** 等伪合法云 API 噪声 URL 以稀释静态 URL 异常评分。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.softlab.sync` / `GolosRu`（`targetSdk=34`, `minSdk=26`）
- **权限与关键组件**：总计 **43 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=1`、`HCE_NFC=0`、`Launchers=0`
- **DEX 高敏行为命中**：`a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, call_forwarding_ussd, device_admin_lock, keyguard_pin_check, mediaprojection_capture, package_installer_session, virtual_display, vpn_service_prepare, webview_js_interface, wireless_adb_pair`
- **提取外联/特征 URL（已去活）**：`hxxps://api[.]adobe[.]io/creative/v1/assets, hxxps://api[.]airtable[.]com/v0/appXXXXXXXX/Table, hxxps://api[.]alchemy[.]com/v2/getNFTs, hxxps://api[.]algolia[.]com/1/indexes`
- 四冠组件 + 14/14 满编 DEX 原语：`a11y=1, admin=1, notif=1, vpn=1, launchers=0`，命中 5 项无障碍操控原语及 `wireless_adb_pair`、`virtual_display`、`mediaprojection_capture`、`call_forwarding_ussd` 等全部 14 项高敏行为。
- 多语言强迫开启话术与混淆 ARSC：`r_psbhwgvuajgw` 伪称 `Accessibility service for convenient device management and task automation`，`r_btxabpzivual` 逼迫启用假 Google Play 服务（`%1$s won't work unless you enable Google Play services`）。
- 白域 API 稻草人反静态检测：硬编码占位符式 `api[.]airtable[.]com/v0/appXXXXXXXX/Table` 与 Adobe/Alchemy/Algolia 接口混淆传统网络指标模型。

## 4. 真实诱导与攻击链还原

由前置俄语投票投放器经 Session 释放落盘 -> 零桌面图标潜伏 -> 弹出“必须开启 Google Play 服务/任务自动化”强迫引导 -> 获取四冠高权后实施 USSD 呼叫转移、虚拟屏黑屏操作、录屏与无线 ADB 持久化。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `launchers=0` + 四冠系统组件 + `wireless_adb_pair`/`virtual_display`/`call_forwarding_ussd` 直接定黑（免疫白域稻草人 URL 干扰）；`HSDR` 与 `page-tagger` 拦截强迫无障碍授权与设备管理员激活。
