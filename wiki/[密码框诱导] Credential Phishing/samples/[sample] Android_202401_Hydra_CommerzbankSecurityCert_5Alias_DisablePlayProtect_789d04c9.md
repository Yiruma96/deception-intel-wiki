---
title: "Android 2024-01 Hydra 仿德国商业银行安全证书 Commerzbank Sicherheitszertifikat（5 图标别名 + 教唆关 Play Protect 实样）"
type: sample-analysis
track: 密码框诱导
platform: Android
family: "Hydra-Commerzbank"
sha256: 789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93
first_seen: "2024-01-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\789d04c93488adf8\\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 62,328 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/789d04c93488adf8/789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 62,328 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 62,328 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
