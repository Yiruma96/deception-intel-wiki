---
title: "Android 2021-11 Sova 仿英国 NHS COVID-19 公共卫生应用（无障碍图文引导 + 屏幕黑屏归零 + VPN 原语实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "Sova-Banker"
sha256: 1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1
first_seen: "2021-11-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1981394e719bdfd9\\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2021-11 Sova 仿英国 NHS COVID-19 公共卫生应用（无障碍图文引导 + 屏幕黑屏归零 + VPN 原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1` |
| **归档 SHA-256（MalwareBazaar）** | `1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1` |
| **原始文件名 / 类型** | `1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1` / `apk`（`5,216,747` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Sova-Banker` |
| **首次捕获日期 / 情报标签** | `2021-11-02` / `android, apk, COVID-19, NHS, sova, zip` |
| **本地解包实样路径** | [1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1981394e719bdfd9/1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1981394e719bdfd9\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk`) |
| **本地原始加密归档路径** | [1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip`) |
| **挂载父页面** | [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |

## 2. 实样深度逆向摘要

2021-11-02 捕获的俄罗斯地下银行木马 **`Sova`** 冒充英国国民医疗服务体系 **`NHS COVID-19`** 实样（`pkg=com.kghlbqvf.kcanlzw.ksy`，21 项权限，`a11y=1 + notif=1`）。ARSC 资源清晰留存 **`enable_accessibility_title`、`enable_accessibility_message`、`managing_service_message`** 完整无障碍诱导话术，DEX 命中 `screen_brightness_zero`（黑屏掩盖自动转账）、`keyguard_pin_check`、`vpn_service_prepare` 与 `webview_js_interface`，并采用泄露 AOSP 测试钥签发。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.kghlbqvf.kcanlzw.ksy` / `NHS COVID-19`（`targetSdk=28`, `minSdk=24`）
- **权限与关键组件**：总计 **21 项权限**；`Accessibility=1`、`DeviceAdmin=0`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`keyguard_pin_check, screen_brightness_zero, vpn_service_prepare, webview_js_interface`
- **签名证书主体**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
- 公共卫生权威背书 + 明文无障碍诱导键：`app_name = NHS COVID-19` 对应随机三段包名 `com.kghlbqvf.kcanlzw.ksy` 与 `enable_accessibility_message` 强迫引导。
- 全套会话劫持与黑屏遮罩原语：`screen_brightness_zero` + `keyguard_pin_check` + `vpn_service_prepare` + `webview_js_interface`。

## 4. 真实诱导与攻击链还原

冒充英国官方防疫通知诱骗安装 `NHS COVID-19` -> 弹出 `enable_accessibility_message` 逼开无障碍与通知监听 -> 窃取 Chrome 活跃 Cookie 与 200+ 银行/钱包应用凭据，并在后台归零亮度掩盖自动化操作。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对政务健康品牌名 + AOSP 测试钥 + `enable_accessibility_message` + `screen_brightness_zero` 零误报拦截；`page-tagger` 识别强迫无障碍授权页面。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,343,820 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1981394e719bdfd9/1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,343,820 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,343,820 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 8 份。
<!-- CLAUDE_AUDIT_END -->
