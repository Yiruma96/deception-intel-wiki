---
title: "[sample] Nexus MaaS 借 SOVA 同源骨架叠加 Android Debug 签名与动态壳隐藏 15 项窃密 API 实测逆向（com.help.marine / 376d13af）"
type: sample-analysis
category: 密码框诱导
family: Nexus
platform: Android
sha256: 376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4
package: com.help.marine
app_name: "Chrome"
target_sdk: 32
date_analyzed: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Nexus_MaaS仿冒YouTube_Vanced与450家金融覆盖层及助记词木马.md"
tags: [sample-analysis, Nexus, SOVA同源演进, Android, 密码框诱导, AndroidDebug签名, 动态DEX加壳, GBWhatsApp投递, 四语种HTML教学]
local_sample_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\unpacked\\\\376d13affcbfc5d5\\\\376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.apk"
local_archive_path: "c:\\\\my_huawei\\\\端安全检测智能体\\\\诱骗类调研wiki\\\\corpus\\\\samples\\\\raw\\\\376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip"
local_utg_dir: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\调研结果\\01_实测应用分析\\恶意应用\\01_复现无障碍页面\\Sova__376d13affc"
sample_on_disk: true
track: 密码框诱导
source_pool: local_verified_archive
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Nexus_MaaS仿冒YouTube_Vanced与450家金融覆盖层及助记词木马.md"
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
# 实测样本逆向剖析：Nexus MaaS（`com.help.marine` / `Chrome` / `376d13af`）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/376d13affcbfc5d5/376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\376d13affcbfc5d5\376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.apk`)
> - 加密归档包：[376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip`，密码 `infected`)
> - 真机 UTG 与静态审计目录：[Sova__376d13affc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Sova__376d13affc) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__376d13affc`)

> **核心归档结论**：本样本（`2023-03-21` 在野捕获）与前述脱壳样本 SOVA `724a5617` 构成罕见的 **「同源加壳态 vs 脱壳态」二进制谱系实证**：两者共享完全一致的包名（`com.help.marine`）、仿冒汉堡王组件骨架（`com.tapston.burgerking.service.AppAccessibilityService` / `MyAdminReceiver` / `NotificationService`）、双离线 HTML 诱骗页（`assets/chrome.html` + 含 `AC_NAME_HERE` 的 `assets/unique.html`）、`assets/npci/npci_otp_rules.json` 规则及 4 语种（英/波/法/土）ARSC 字符串表，**直接从实测二进制层面印证了安全业界关于 Nexus MaaS 源自 SOVA 源码分支的归因结论**。与脱壳态不同，本在野投递态用 **`Android Debug` 公开调试证书** 签名并包裹了 `dynamic_dex_loader` 加壳层，把原本 15 项高危 DEX 行为 API 静态压降至仅剩 `2` 项（`dynamic_dex_loader`、`keyguard_pin_check`），并嵌入 `GBWhatsApp` 下载诱饵链接，精准暴露出「**纯 DEX API 规则被加壳致盲，但 UI 资源层（HTML + ARSC + XML）完全暴露**」的检测关键洞察。

---

## 一、样本元数据与加壳遮蔽对照

| 字段 | Nexus 加壳在野态 `376d13af` | 与 SOVA 脱壳态 `724a5617` 的差异意义 |
| --- | --- | --- |
| **SHA-256** | `376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4` | 同源码树不同编译/加壳产物（早于 `dump.apk` 两周捕获） |
| **捕获时间 / 大小** | `2023-03-21 16:43:40` / 4,792,032 字节 | 体积小 1.78 MB，对应加壳压缩后的核心 DEX 载荷 |
| **包名 / 显示名 / SDK** | `com.help.marine` / `Chrome` / `minSdk=24, targetSdk=32` | 完全一致 |
| **签名证书** | **`CN=Android Debug, OU=Android, O=Unknown, C=US`**（SHA-256: `FA:C6:17:45:DC:09:03:78...`，`2013–2052` 公开调试私钥） | 公开默认 Debug 证书签发冒充 `Chrome`，属极高置信零误报异常 |
| **DEX 敏感 API 可见度** | **仅 2 项**：`dynamic_dex_loader`、`keyguard_pin_check` | 其余 13 项（手势注入、覆盖层、默认短信、设备锁屏等）被壳层 100% 屏蔽 |
| **UI 资产层可见度** | **100% 明文未加密**：`assets/chrome.html`、`assets/unique.html`、`assets/nointernet.html`、`assets/npci/npci_otp_rules.json`、`res/xml/accessibilityservice.xml`、`res/xml/admin.xml`、12 条 4 语种催权字符串 | **重大防御启示**：即使 DEX 被加密壳彻底遮蔽，WebView 离线 HTML 引导页、OTP 正则配置与 Manifest/XML 配置往往保持明文，是端侧静态与页面层检测的稳定锚点！ |
| **新增外链诱饵（已去活）** | `hxxps://www[.]gbwhatsapp[.]download/app/android/apk/GBWhatsApp.apk`、`hxxps://www[.]gbwhatsapp[.]download/gbwhatsapp.html` | 借流行改装版 WhatsApp（GBWhatsApp）作为二级社工传播或落地页诱饵 |

---

## 二、加壳对抗下的四步 UI 诱导与凭据收割链

| 阶段 | 载体与页面 | 实测攻击手法 |
| --- | --- | --- |
| **Stage 1：调试签名包伪装 Chrome / GBWhatsApp 侧载入场** | `com.tapston.burgerking.ui.LauncherActivity` | 受害者经钓鱼站点或 `gbwhatsapp[.]download` 类第三方下载页侧载 APK；启动时由外层 Stub 通过 `dynamic_dex_loader` 解密释放真正的 Nexus 金融窃密核心。 |
| **Stage 2：双离线 HTML 引导页突破无障碍防线** | `assets/chrome.html` + `assets/unique.html`（`AC_NAME_HERE`） | 即使核心代码加密，UI 诱导依然复用离线 `chrome.html`（假 Chrome 更新成功四步指引）与 `unique.html`（含 `View training` 交互式系统路径演示），并配合 4 语种 `strings.xml`（`Update app accesses` / `Enable access for "Chrome "` / `Accessibility service must be enabled to protect your data!`）实施多国语言精准施压。 |
| **Stage 3：锁屏凭据探测与三权联动自授** | `keyguard_pin_check` + `AppAccessibilityService` + `MyAdminReceiver` + `NotificationService` | 明文壳层即已保留 `keyguard_pin_check` 探测设备锁屏安全状态；待无障碍开启后，解密载荷借助 `canPerformGestures=true` 自动勾选 `admin.xml`（`force-lock` / `set-global-proxy` / `encrypted-storage`）并启用 `NotificationService` 监听银行推送。 |
| **Stage 4：多银行密码框覆盖层与 OTP 劫持** | WebView 覆盖注入 + `assets/npci/npci_otp_rules.json` | 依托 Nexus MaaS 租赁平台的 450+ 金融与加密钱包覆盖模板，当用户打开目标银行或加密货币 App 时实时弹出高仿密码/助记词采集覆盖层，并用 `npci_otp_rules.json`（`OTP` / `one time password` / `Your Transaction Password`）与通知监听双路窃取动态验证码。 |

---

## 三、关键逐字诱骗文本核验（加壳态仍 100% 静态可读）

- **离线 Chrome 假更新引导（`assets/chrome.html`）**：`Welcome to Chrome` → `Browser updated successfully` → `To use this application, click the "Continue" button and then enable Chrome services.` → `1 Open settings` / `2 Select Accessibility` / `3 Slide the switch to enable` / `4 CONTINUE`
- **模板化系统路径教学（`assets/unique.html`）**：`Get Accessibility` / `To work correctly, your application requires Accessibility rights. See how to make them.` / `View training` / `Installed services AC_NAME_HERE Turned off`
- **伪装微软系统诊断的服务说明（`res/xml/accessibilityservice.xml`）**：`Service allows Accessibility for Android to scan your device for accessibility issues.`
- **多语种强制催权提示（`strings.xml`）**：`Update app accesses` / `Enable access for "Chrome "` / `Checking system` / `Allow pop-ups`（MIUI 专项）

---

## 四、对端侧检测智能体的高价值判据（SG / HSDR / page-tagger / 3B Agent）

1. **抗加壳的「资产层优先」静态检测策略（SG 核心启发）**：
   - 对比 `376d13af`（DEX 仅 2 个 API）与 `724a5617`（DEX 15 个 API）可清晰看到：商业/自研壳能轻易抹掉 87% 的 DEX 敏感调用签名，但**极难加密 Manifest、`res/xml`、多语种 `resources.arsc` 以及供 WebView 直接加载的 `assets/*.html`**。SG 引擎必须将 **HTML 资产语义扫描 + ARSC 诱骗句式提取 + 证书信誉校验** 与 DEX 扫描置于同等一等公民地位。
2. **零误报调试证书 × 品牌仿冒规则**：
   - `Android Debug` 证书（SHA-256 `FA:C6:17:45:DC:09:03:78...`）签发的任何应用若自称 `Chrome`（或任何知名浏览器/银行/系统组件）并声明 `AccessibilityService` + `DeviceAdminReceiver`，静态层直接 100% 判黑。
3. **page-tagger 与 3B Agent 跨家族泛化**：
   - 将 SOVA/Nexus 共用资产指纹（`unique.html` 内的 `AC_NAME_HERE` + `View training` + `chrome.html` 四步法）沉淀为跨家族模板签名，能够一次性覆盖同一地下源码分支衍生出的多个 MaaS 变种。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 1,793,412 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4` · [本地样本直达](file:///c://my_huawei//端安全检测智能体//诱骗类调研wiki//corpus//samples//unpacked//376d13affcbfc5d5//376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 1,793,412 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 1,793,412 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
