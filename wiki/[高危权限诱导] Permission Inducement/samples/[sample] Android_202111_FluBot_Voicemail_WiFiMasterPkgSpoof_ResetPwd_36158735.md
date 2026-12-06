---
title: "Android 2021-11 FluBot 语音留言诱饵 Voicemail（冒用国内 WiFi 万能钥匙包名 com.snda.wifilocating + 改密原语实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "FluBot-SmsWorm"
sha256: "36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7"
first_seen: "2021-11-26"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\36158735c5442bb6\36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip"
parent_page: "[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Notification-Listener", "Android-DeviceAdmin-PasswordReset"]
coercion_mechanisms: ["fake-missed-voicemail-smishing-lure", "accessibility-service-coaching"]
evasion_techniques: ["legitimate-chinese-app-packagename-collision", "leaked-aosp-test-key-signing", "dynamic-dex-loader-packing"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2021-11 FluBot 语音留言诱饵 Voicemail（冒用国内 WiFi 万能钥匙包名 com.snda.wifilocating + 改密原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7` |
| **归档 SHA-256（MalwareBazaar）** | `36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7` |
| **原始文件名 / 类型** | `Voicemail52.apk` / `apk`（`5,259,300` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `FluBot-SmsWorm` |
| **首次捕获日期 / 情报标签** | `2021-11-26` / `apk, FluBot, signed` |
| **本地解包实样路径** | [36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/36158735c5442bb6/36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\36158735c5442bb6\36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.apk`) |
| **本地原始加密归档路径** | [36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\36158735c5442bb6a2f5432226403905551f360d7ce99fa51e9d2b54b7cd02e7.zip`) |
| **挂载父页面** | [[[事件] Bumblebee假语音留言Voicemail与OneDrive宏文档及LNK卷土重来加载链]] |

## 2. 实样深度逆向摘要

2021-11-26 捕获的经典 SMS 蠕虫银行木马 **`FluBot` 语音留言变种 `Voicemail`**（`Voicemail52.apk`，16 项权限，`a11y=1 + notif=1`）。该样本极为反常地**冒用了国内高知名度应用“WiFi 万能钥匙”的官方包名 `com.snda.wifilocating`** 却以 `Voicemail` 面向欧美用户分发，内置 `device_admin_reset_pwd`、`keyguard_pin_check`、`dynamic_dex_loader` 与 `webview_js_interface`，并采用泄露 **AOSP 测试密钥** 签名。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.snda.wifilocating` / `Voicemail`（`targetSdk=28`, `minSdk=24`）
- **权限与关键组件**：总计 **16 项权限**；`Accessibility=1`、`DeviceAdmin=0`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`device_admin_reset_pwd, dynamic_dex_loader, keyguard_pin_check, webview_js_interface`
- **签名证书主体**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
- 跨区域高知名包名碰撞：`app_name = Voicemail` 却强行套用 `pkg = com.snda.wifilocating` 叠加 AOSP 测试钥，企图借热门包名绕过部分简单包名信誉表。
- 仅 16 权限却同时具备 `a11y+notif`、`device_admin_reset_pwd` 与 `keyguard_pin_check`。

## 4. 真实诱导与攻击链还原

经“您有一条新语音留言”短信钓鱼链接诱导侧载 `Voicemail52.apk` -> 引导开启无障碍服务 -> 自动窃取通讯录群发病毒短信扩散，并覆盖手机银行与加密钱包界面窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `com.snda.wifilocating` 包名与 AOSP 测试钥冲突 + 无障碍与改密原语 100% 静态判黑；`HSDR` 与 `page-tagger` 阻断无障碍权限滥用。
