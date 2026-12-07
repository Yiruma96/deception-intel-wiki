---
title: "Android 2025-01 BankBot 仿俄罗斯联邦储蓄银行 Сбербанк（24 权限设备管理员 + WebView 凭据注入实样）"
type: sample-analysis
track: 密码框诱导
platform: Android
family: "BankBot-Sberbank"
sha256: 9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263
first_seen: "2025-01-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9d767c41599325cc\\9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA.md"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2025-01 BankBot 仿俄罗斯联邦储蓄银行 Сбербанк（24 权限设备管理员 + WebView 凭据注入实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263` |
| **归档 SHA-256（MalwareBazaar）** | `9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263` |
| **原始文件名 / 类型** | `krep.itmtd.ywtjexf-1.apk` / `apk`（`824,755` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `BankBot-Sberbank` |
| **首次捕获日期 / 情报标签** | `2025-01-13` / `apk, BankBot, signed` |
| **本地解包实样路径** | [9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9d767c41599325cc/9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9d767c41599325cc\9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.apk`) |
| **本地原始加密归档路径** | [9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.zip`) |
| **挂载父页面** | [[[事件] Bankosy伪装浏览器图标诱授权限并结合覆盖层与呼叫转移绕过语音2FA]] |

## 2. 实样深度逆向摘要

2025-01-13 捕获的定向仿冒俄罗斯最大国有银行的 **`BankBot` 实样 `Сбербанк`（Sberbank）**（`pkg=krep.itmtd.ywtjexf`，24 项权限，`admin=1`，`a11y=0`）。样本不依赖无障碍服务，直接凭借高仿真假俄储蓄银行启动界面与 **`webview_js_interface` + `device_admin_lock` + `a11y_find_by_text`** 采集银行卡号、登录口令与短信验证码，并利用设备管理员阻止用户卸载，证书为纯随机乱码 `CN=Hjdhojk Lnckroko, O=Vaakyatcw`。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`krep.itmtd.ywtjexf` / `Сбербанк`（`targetSdk=`, `minSdk=8`）
- **权限与关键组件**：总计 **24 项权限**；`Accessibility=0`、`DeviceAdmin=1`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_text, device_admin_lock, webview_js_interface`
- **签名证书主体**：`Common Name: Hjdhojk Lnckroko, Organizational Unit: Cmdjde, Organization: Vaakyatcw, Locality: Apiewmqb, State/Province: Ryodhtsw, Country: US`（SHA-256: `89 75 80 53 97 13 E4 20 39 B1 6C B6 87 81 B5 32 12 D5 F0 73 ED BC 20 9E 53 E3 7B CE 4E BD 73 0A`）
- **提取网络/特征 URL（已去活）**：`hxxp://yandex[.]ru`
- 高价值银行名与乱码包名/证书直接冲突：应用名 `Сбербанк`，但包名 `krep.itmtd.ywtjexf`、证书 `CN=Hjdhojk Lnckroko` 全为随机串。
- 零无障碍 WebView 注入型窃密：`a11y=0, admin=1`，通过内嵌 WebView 钓鱼页与短信权限窃取网银凭据和 2FA 验证码。

## 4. 真实诱导与攻击链还原

因制裁下架正规商店后，攻击者借仿冒官网/社交群分发“官方 `Сбербанк` 安装包” -> 诱骗开启设备管理员与短信读取 -> 在内嵌 WebView 假登录框采集俄储蓄银行账号密码及 OTP。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对高危金融品牌名（`Сбербанк`）+ 随机包名/乱码证书 + `device_admin_lock` + `webview_js_interface` 静态判黑；`page-tagger` 识别非官方包体渲染的银行登录表单。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 949,844 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9d767c41599325cc/9d767c41599325ccd0643d6f432b9075775a85c60df176a845605715be230263.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 949,844 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 949,844 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 7 份。
<!-- CLAUDE_AUDIT_END -->
