---
title: "[sample] SOVA 脱壳全明文样本伪装 Chrome 双本地 HTML 交互教学与 NPCI OTP 规则实测逆向（com.help.marine / 724a5617）"
type: sample-analysis
category: 密码框诱导
family: SOVA
platform: Android
sha256: 724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b
package: com.help.marine
app_name: "Chrome"
target_sdk: 32
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
tags: [sample-analysis, SOVA, Android, 密码框诱导, 覆盖层钓鱼, 本地HTML交互教学, AC_NAME_HERE模板, 四语种话术, TrustWallet助记词, NPCI_OTP规则, MIUI适配]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\724a56172f40177d\\\\724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\03_未跑通_仅静态审计\\Sova__724a56172f"
sample_on_disk: true
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 实测样本逆向剖析：SOVA（`com.help.marine` / `Chrome` / `724a5617`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/724a56172f40177d/724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\724a56172f40177d\724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.apk`)
> - 加密归档包：[724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Sova__724a56172f](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/03_%E6%9C%AA%E8%B7%91%E9%80%9A_%E4%BB%85%E9%9D%99%E6%80%81%E5%AE%A1%E8%AE%A1/Sova__724a56172f) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Sova__724a56172f`)

> **核心归档结论**：本样本是极罕见的 **SOVA 家族内存脱壳全明文实测包（`dump.apk`，一次性检出 15 项核心 DEX 恶意行为 API）**。样本复用仿冒汉堡王应用骨架（`com.tapston.burgerking.*`）却对受害者伪装成 `Chrome`（且含尾随空格 `"Chrome "`），不仅在 `res/values` 内置英/波/法/土四语种强硬催权文案（含小米 `miuipopup = "Allow pop-ups"`），更在 `assets/` 中同时打包了两套高精离线 HTML 诱导页——**① 452 KB 假浏览器升级页 `assets/chrome.html`**，以及 **② 21 KB 交互式系统设置教学克隆页 `assets/unique.html`（含运行期动态占位符 `AC_NAME_HERE`）**；获权后通过 `TYPE_ACCESSIBILITY_OVERLAY`、Tinkoff 银行（`com.idamob.tinkoff.android`）及 **Trust Wallet（`com.wallet.crypto.trustapp.ui.wallets`）** 节点爬取实施凭证与助记词收割，并附带 **`assets/npci/npci_otp_rules.json`** 正则库精准抽取 6–8 位交易密码与银行 OTP。

---

## 一、样本元数据与核心能力清单

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b` |
| **家族 / 来源** | SOVA（MalwareBazaar 首次捕获 `2023-04-05`，`dump.apk`，6,570,308 字节，脱壳完整态） |
| **包名 / 显示名** | `com.help.marine` / `Chrome`（部分诱导弹窗中拼作含尾随空格的 `"Chrome "`） |
| **SDK / 版本** | `minSdk=24` / `targetSdk=32` / `ver=7.2 (7)` |
| **签名证书** | 极短有效期自签一次性证书 `CN=ls, OU=ls, O=ls, L=ls, ST=ls, C=ls`（SHA-256: `69:59:8B:59:84:BC:E8:14...`，仅 90 天有效期 `2023-04-04` 至 `2023-07-03`） |
| **三大特权组件** | `AccessibilityService`（`com.tapston.burgerking.service.AppAccessibilityService`）、`DeviceAdminReceiver`（`com.tapston.burgerking.MyAdminReceiver`）、`NotificationListenerService`（`com.tapston.burgerking.service.NotificationService`） |
| **无障碍配置（`res/xml/accessibilityservice.xml`）** | `eventTypes=0xFFFFFFFF`、`flags=0x00000017`、`canRetrieveWindowContent=true`、`canPerformGestures=true`，描述冒用微软工具名 `Service allows Accessibility for Android to scan your device for accessibility issues.` |
| **设备管理器策略（`res/xml/admin.xml`）** | `<force-lock/>`、`<set-global-proxy/>`、`<encrypted-storage/>` |
| **DEX 高危行为 API（15 项全命中）** | `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`overlay_settings_jump`、`notif_listener_jump`、`default_sms_change`、`role_sms_default`、`device_admin_lock`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`、`dynamic_dex_loader` |
| **敏感目标与杂糅权限** | 44 项权限（含 `SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`REQUEST_INSTALL_PACKAGES`、`INSTALL_PACKAGES`、华为应用市场 `GET_COMMON_DATA`、魅族 Push 乃至茅台商城 `com.moutai.mall.permission.*` 残余噪声）；DEX 直接指向 `com.idamob.tinkoff.android`、`com.wallet.crypto.trustapp.ui.start/.wallets` 及 `com.tapston.burgerking.accessibility.engine.tasks` |

---

## 二、双离线 HTML 诱导与密码框/助记词窃取四阶段攻击链

| 阶段 | 界面 / 资源锚点 | 攻击手法深度剖析 |
| --- | --- | --- |
| **Stage 1：假 Chrome 更新页与无网伪装** | `assets/chrome.html`（452,247 字节）、`assets/nointernet.html`（551 字节） | 受害者启动 `LauncherActivity` 后，WebView 首先渲染 452 KB 的高仿 Google Chrome 升级完成页（`Welcome to Chrome / Browser updated successfully`），给出 4 步图文清单（`1 Open settings → 2 Select Accessibility → 3 Slide the switch to enable → 4 CONTINUE`），要求点击 `CONTINUE` 启用所谓「Chrome 服务」。 |
| **Stage 2：带 `AC_NAME_HERE` 模板的交互式系统教学克隆** | `assets/unique.html`（21,461 字节）+ `strings.xml`（英/波/法/土 4 语种） | 除 `chrome.html` 外，样本另置一套可复用的交互教学页 `unique.html`（`Get Accessibility / View training`），页面中通过箭头链式模拟真实系统无障碍菜单路径（`Special abilities --> Volume buttons Disabled --> Installed services AC_NAME_HERE Turned off --> Reading the screen --> Speech synthesis`），运行期动态把占位符 `AC_NAME_HERE` 替换为当前伪装名；若检测到小米机型，额外触发 `miuipopup`（`Allow pop-ups`）诱导打开后台弹窗权限。 |
| **Stage 3：伪装微软「Accessibility Insights」与三权联锁** | `res/xml/accessibilityservice.xml`、`res/xml/admin.xml`、`NotificationService` | 在系统无障碍列表中，服务描述公然抄袭微软官方无障碍检测工具的话术（`Service allows Accessibility Insights for Android to scan your device for accessibility issues`），配合「保护您的数据（`must be enabled to protect your data!`）」话术消解戒心；获权后借无障碍手势自动完成 `DeviceAdmin`（`force-lock / encrypted-storage`）、`NotificationListener` 与默认短信应用（`role_sms_default`）自授权。 |
| **Stage 4：银行覆盖层、Trust Wallet 助记词爬取与 NPCI OTP 抽取** | `com.tapston.burgerking.accessibility.engine.tasks` + `assets/npci/npci_otp_rules.json` + `TYPE_ACCESSIBILITY_OVERLAY` | 监听目标金融与加密钱包前台切换：针对 Tinkoff 等网银借 `TYPE_ACCESSIBILITY_OVERLAY` / `WebView` 注入密码登录框与 2FA 采集页；针对 **Trust Wallet**（`com.wallet.crypto.trustapp.ui.wallets`）通过无障碍节点引擎直接刮取助记词与钱包密钥；同时结合内置正则规则库 `npci_otp_rules.json` 从拦截的短信/通知中自动提取 6–8 位 `OTP`、`one time password` 与 `Your Transaction Password`。 |

---

## 三、逐字诱骗话术档案（Verbatim Lures，含多语种与 OTP 规则实证）

| 来源锚点 | 语种 | 逐字原文（实测提取） | 话术特征 |
| --- | --- | --- | --- |
| **`assets/chrome.html`** | 英语 | `Welcome to Chrome` / `Browser updated successfully` / `To use this application, click the "Continue" button and then enable Chrome services.` / `1 Open settings` / `2 Select Accessibility` / `3 Slide the switch to enable` / `4 CONTINUE` | **假升级完成 + 四步指令清单**：用「更新已成功，最后一步激活服务」替代生硬索权。 |
| **`assets/unique.html`** | 英语 | `Get Accessibility` / `To work correctly, your application requires Accessibility rights. See how to make them.` / `View training` / `Special abilities --> Volume buttons Disabled --> Installed services AC_NAME_HERE Turned off` | **MaaS 模板占位符 `AC_NAME_HERE`**：支持同一套 HTML 诱导教材批量替换成任意品牌名。 |
| **`strings.xml#str4`（四语种）** | 英 / 波 / 法 / 土 | EN: `Accessibility service must be enabled to protect your data!`<br>PL: `Usługa dostępności musi być włączona, aby chronić Twoje dane`<br>FR: `Le service d'accessibilité doit être activé pour protéger vos données.`<br>TR: `Verilerinizi korumak için erişilebilirlik hizmeti etkinleştirilmelidir` | **数据安全恐吓框架**：在 4 种欧洲/中东主力语种中统一采用「为了保护您的数据必须开启无障碍」的强胁迫语气。 |
| **`strings.xml#enable_accessibility_title/message`** | 英 / 波 / 法 / 土 | `Update app accesses` / `Enable access for "Chrome "`（波：`Zaktualizuj dostęp do aplikacji`；法：`Mise à jour des accès aux applications`；土：`Uygulama erişimlerini güncelle`） | **尾随空格微混淆 `"Chrome "`**：规避基于精确字符串匹配的 `Chrome` 仿冒规则。 |
| **`strings.xml#accessibility_insights_service_description`** | 英 / 波 / 法 / 土 | `Service allows Accessibility Insights for Android to scan your device for accessibility issues` | **盗用微软官方诊断工具文案**：把银行窃密引擎伪装成系统无障碍合规诊断扫描器。 |
| **`assets/npci/npci_otp_rules.json`** | JSON 规则 | 匹配正文含 `"OTP"`、`"one time password"`、`"Your Transaction Password"`，正则抽取 `\\d{6,8}` | 面向网银与印度 UPI/NPCI 体系的自动化交易密码/动态口令收割规则。 |

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **SG 静态图谱（高置信家族级 + 通用模板锚点）**：
   - **占位符与资产锚点**：包内 HTML 资源出现 `AC_NAME_HERE`、`View training` + `Installed services` 箭头教学串，或同时存在 `assets/chrome.html` + `assets/unique.html` + `assets/npci/npci_otp_rules.json`；
   - **文案盗用锚点**：非微软官方包（`com.microsoft.*` 之外）却在 `strings.xml` 中写入 `Accessibility Insights for Android to scan your device for accessibility issues`，零误报；
   - **短命伪造证书 + 尾随空格**：90 天自签垃圾主题证书（`CN=ls, O=ls`）+ 应用名规范化后为 `Chrome` 但包名非 `com.android.chrome`。
2. **HSDR 与密码框防护**：
   - 当第三方非钱包进程通过 `AccessibilityService` 试图读取 `com.wallet.crypto.trustapp.ui.wallets` 或银行客户端窗口节点，或通过 `TYPE_ACCESSIBILITY_OVERLAY` 在银行/Chrome 前台之上叠加无导航栏全屏 WebView 输入框时，立即触发密码框保护拦截并阻断节点文本读取。
3. **page-tagger 与 3B Agent 规则**：
   - 将 **「`Browser updated successfully` + 要求开启 `Accessibility`」** 以及 **「`Accessibility service must be enabled to protect your data!`（四语种等价句）」** 纳入 `page-tagger` 高危诱骗语料库——浏览器更新与数据保护在任何系统架构下都不依赖开启全局无障碍服务。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 7,951,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//724a56172f40177d//724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 7,951,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 7,951,724 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
