---
title: "Android 2025-04 Anubis 重打包土耳其金融应用 Döviz Altın Borsa（伪造 Google Inc. 证书 + 重置锁屏密码原语实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Android
family: "Anubis-Trojanized-Banker"
sha256: 9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8
first_seen: "2025-04-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9fc2e5d32b4a4e28\\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Android-Trojanized-FinanceApp", "WebView-Shortlink-Delivery"]
coercion_mechanisms: ["legitimate-finance-app-repackage", "drop-and-install-prompt"]
evasion_techniques: ["forged-google-inc-cert", "shortlink-obfuscated-c2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：伪造 Google Inc. 证书重打包、REQUEST_INSTALL_PACKAGES/INSTALL_PACKAGES 与 WRITE_SETTINGS 原语、goo[.]gl 短链 C2 构成可静态直判的强特征。
- **落盘二进制精确校验**：`SHA-256 = 9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9fc2e5d32b4a4e28/9fc2e5d32b4a4e2886cd835a9dddd6a2c94c85bf175700a0655a70d422e2deb8.apk)

**实证复核摘要**：该样本为以伪造 Google 证书重打包的土耳其金融应用，具备安装包投放与系统设置修改原语，属重打包银行木马/投递器；但未捆绑 HTML 钓鱼页，亦无覆盖层或 UI 密码框的实测证据，按严苛口径不应归入「密码框诱导」真实 UI 子类。静态边界为 APK 元数据加行为字符串研判，未做 smali 级逆向，故改判为无 UI 密码框的后台窃密投递器。

**本地磁盘实测证据锚点**：
- APK 内置伪造的 Google Inc. 自签名证书（META-INF/GOOGPLAY.RSA），manifest 含 REQUEST_INSTALL_PACKAGES、INSTALL_PACKAGES 与 WRITE_SETTINGS，具备投放更新包与修改系统设置（含锁屏密码）原语。
- DEX 内仅有 password/login/bank/webview 等字符串，html_assets 为空、无覆盖层实测证据；分发侧使用短链（hxxp://goo[.]gl/8Rd3yj、hxxp://goo[.]gl/naFqQk）隐藏真实落地地址。

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称 dynamic-dex-loader-concealment，但 ground_truth 实测 dex_count=1、so_files 为空、packer_hits 为空，无动态 DEX 加载实证。
- MD 标注 WebView-Bank-Phishing 攻击面，但 html_assets 为空且 flags 含 CRED_NO_OVERLAY，未实测到捆绑钓鱼页或覆盖层 UI；password/login/bank/webview 字符串亦可由宿主金融应用自身引入，不能证明存在真实 UI 密码框。
<!-- CLAUDE_AUDIT_END -->
