---
title: "Android 2021-11 Sova 仿英国 NHS COVID-19 公共卫生应用（无障碍图文引导 + 屏幕黑屏归零 + VPN 原语实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Android"
family: "Sova-Banker"
sha256: "1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1"
first_seen: "2021-11-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1981394e719bdfd9\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1981394e719bdfd9e29d57386d8ca05ceecc2ddd31f658255c068d6963df17c1.zip"
parent_page: "[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
attack_surface: ["Android-Accessibility-Abuse", "Android-Notification-Listener", "Android-ZeroBrightness-BlackScreen-Fraud"]
coercion_mechanisms: ["uk-nhs-covid19-public-health-authority-lure", "explicit-enable-accessibility-modal"]
evasion_techniques: ["leaked-aosp-test-key-signing", "zero-brightness-covert-overlay-operation", "randomized-package-name"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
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
