---
title: "Android 2025-04 Anubis 重打包土耳其金融应用 Döviz Altın Borsa（伪造 Google Inc. 证书 + 重置锁屏密码原语实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Android"
family: "Anubis-Trojanized-Banker"
sha256: "9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8"
first_seen: "2025-04-21"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9fc2e5d32b4a4e28\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip"
parent_page: "[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
attack_surface: ["Android-Trojanized-Legit-FinanceApp", "Android-WebView-Bank-Phishing", "Android-DeviceAdmin-PasswordReset"]
coercion_mechanisms: ["legitimate-turkish-forex-gold-app-trojanization", "facebook-login-session-hijack-surface"]
evasion_techniques: ["repackaged-real-finance-app-api-blending", "forged-google-inc-self-signed-cert", "dynamic-dex-loader-concealment"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Android 2025-04 Anubis 重打包土耳其金融应用 Döviz Altın Borsa（伪造 Google Inc. 证书 + 重置锁屏密码原语实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8` |
| **归档 SHA-256（MalwareBazaar）** | `9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8` |
| **原始文件名 / 类型** | `9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk` / `apk`（`6,478,584` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `Anubis-Trojanized-Banker` |
| **首次捕获日期 / 情报标签** | `2025-04-21` / `android, Anubis, apk, banker, Downloader, signed, trojan` |
| **本地解包实样路径** | [9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9fc2e5d32b4a4e28/9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9fc2e5d32b4a4e28\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk`) |
| **本地原始加密归档路径** | [9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip`) |
| **挂载父页面** | [[[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持]] |

## 2. 实样深度逆向摘要

2025-04-21 捕获的土耳其金融行情应用重打包实样 **`Döviz Altın Borsa`**（`pkg=com.finanscepte.borsa`，`Anubis` 家族，27 项权限）。与常见空壳假应用不同，攻击者**完整保留了正版土耳其外汇黄金应用 `api[.]finanscepte[.]com` 真实行情接口与 Facebook 登录 UI** 作为掩护，却暗中植入 **`device_admin_reset_pwd`、`dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`、`a11y_find_by_text` 共 6 项核心银行窃密与勒索原语**，并伪造 **`CN=Android, O=Google Inc., L=Mountain View, C=US`（2019–2049）** 自签名证书！

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.finanscepte.borsa` / `Döviz Altın Borsa`（`targetSdk=27`, `minSdk=16`）
- **权限与关键组件**：总计 **27 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_text, device_admin_reset_pwd, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface`
- **签名证书主体**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `BC EF 91 13 A7 79 E3 61 24 10 D2 20 2B 82 5E 05 C2 C1 D6 FF F1 5E AC BB 18 25 5E E6 1C 22 11 4F`）
- **提取网络/特征 URL（已去活）**：`hxxp://api[.]finanscepte[.]com/json/api/calculation/credit, hxxp://api[.]finanscepte[.]com/json/api/calculation/interestRates, hxxp://api[.]finanscepte[.]com/json/index/getOtherApps?source=androidakur&question=1&v=akur, hxxp://api[.]finanscepte[.]com/json/kbul/find`
- 真应用套壳木马化铁证：保留真实 `api[.]finanscepte[.]com/json/api/calculation/interestRates` 业务流，同时夹带 `device_admin_reset_pwd`（修改受害者锁屏密码）与 `dynamic_dex_loader`。
- 冒名谷歌自签证书：`O=Google Inc.` 但指纹 `BC EF 91 13 ... 11 4F` 属自签伪造（2019–2049），与官方金融开发商完全不符。

## 4. 真实诱导与攻击链还原

通过第三方站点提供“破解去广告版/更新版”土耳其外汇黄金应用 -> 受害者正常查看汇率行情毫无察觉 -> 后台动态加载 `Anubis` 覆盖土耳其各大网银登录框窃取账密与短信验证码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对金融行情应用异常夹带 `device_admin_reset_pwd` + 伪造 `O=Google Inc.` 自签证书精准定黑；`page-tagger` 识别后台弹出与前台无关的第三方银行登录覆盖层。
