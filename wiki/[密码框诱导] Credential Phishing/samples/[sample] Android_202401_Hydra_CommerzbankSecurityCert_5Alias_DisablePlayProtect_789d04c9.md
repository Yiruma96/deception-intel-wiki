---
title: "Android 2024-01 Hydra 仿德国商业银行安全证书 Commerzbank Sicherheitszertifikat（5 图标别名 + 教唆关 Play Protect 实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Android"
family: "Hydra-Commerzbank"
sha256: "789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93"
first_seen: "2024-01-15"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\789d04c93488adf8\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip"
parent_page: "[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Bank-Overlay-Phishing", "Android-PlayProtect-Disable-Coaching"]
coercion_mechanisms: ["german-commerzbank-security-certificate-pretext", "explicit-disable-play-protect-coaching", "battery-optimization-whitelist-prompt"]
evasion_techniques: ["5-launcher-activity-alias-icon-morphing", "dynamic-dex-loader-packing", "minimal-xyz-self-signed-cert"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2024-01 Hydra 仿德国商业银行安全证书 Commerzbank Sicherheitszertifikat（5 图标别名 + 教唆关 Play Protect 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93` |
| **归档 SHA-256（MalwareBazaar）** | `789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93` |
| **原始文件名 / 类型** | `dl.apk` / `apk`（`1,125,670` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `Hydra-Commerzbank` |
| **首次捕获日期 / 情报标签** | `2024-01-15` / `apk, Hydra, signed` |
| **本地解包实样路径** | [789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/789d04c93488adf8/789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\789d04c93488adf8\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk`) |
| **本地原始加密归档路径** | [789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip`) |
| **挂载父页面** | [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |

## 2. 实样深度逆向摘要

2024-01-15 捕获的 **`Hydra` 欧洲顶级银行木马标杆实样 `Commerzbank Sicherheitszertifikat`**（“德国商业银行安全证书”，`pkg=com.grand.brothan`，28 项权限，`a11y=1 + admin=1 + notif=1` 三冠组件）。该样本与 Wiki 既有事件完全一一对应：ARSC 资源中赫然内置 **`enablePlayProtect_message`**（图文教唆受害者手动关闭 Google Play Protect）、**`enable_control_battery_usage`**、**`acc_message`** 与 **`instruction_button_activate`**，且注册高达 **5 个桌面启动别名（`launchers=5` + `alternative_app_name`）** 以在感染后动态变脸躲避追查，证书为极简伪造 `CN=x, OU=y, O=z`。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.grand.brothan` / `Commerzbank Sicherheitszertifikat`（`targetSdk=28`, `minSdk=26`）
- **权限与关键组件**：总计 **28 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=5`
- **DEX 高敏行为命中**：`dynamic_dex_loader`
- **签名证书主体**：`Common Name: x, Organizational Unit: y, Organization: z, Locality: x, State/Province: y, Country: z`（SHA-256: `51 12 59 D7 A3 92 1E 17 D0 AE 2D 71 74 D3 2F 58 8F F1 30 90 72 93 87 E7 08 0A 27 59 64 26 5E 99`）
- ARSC 完整保留五步社工指令链：`enablePlayProtect_message`（教唆关防护）-> `acc_message` + `instruction_button_activate`（诱开无障碍）-> `enable_control_battery_usage`（保活白名单）-> `alternative_app_name`（5 别名换标隐匿）。
- 三冠组件 + 动态脱壳：`a11y=1, admin=1, notif=1, launchers=5`，主 DEX 经加壳保留 `dynamic_dex_loader`。

## 4. 真实诱导与攻击链还原

冒充德国商业银行短信通知“必须安装新版安全证书” -> 诱骗侧载 `Commerzbank Sicherheitszertifikat` -> 按页面指引先关闭 Play Protect 再开启无障碍与电池白名单 -> 借动态换标隐身并覆盖德国商业银行真 App 窃取网银凭据与 TAN 码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `enablePlayProtect_message` + 银行品牌冒充 + 5 启动别名 + `CN=x,O=z` 证书零误报判黑；`page-tagger` 对“教唆关闭 Play Protect/安全防护”高危诱导页直接红牌阻断。
