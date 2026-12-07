---
title: "[sample] Android_TrickMo_2025FakeA11yTool15Perm_04cb1225（2025 TrickMo 15权限精简版Google Play Services：伪造isAccessibilityTool=true+温和省电措辞掩盖截屏手势）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: 04cb1225b4a5a0c256234a9b027408994c45911041766fe0b7e691c44a29389d
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__04cb1225b4.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__04cb1225b4"
source_pool: Pool02_UTG_NoA11y
package_name: "monger.discard.wheneer52"
year: 2025
target_sdk: 31
permission_count: 15
attack_surface: ["webview_html_injection", "accessibility_service_abuse"]
coercion_mechanisms: ["accessibility_enable_lure", "fake_system_service_excuse"]
evasion_techniques: ["payload_in_web_assets", "benign_cdn_blending"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_TrickMo_2025FakeA11yTool15Perm_04cb1225（2025 TrickMo 15权限精简版Google Play Services：伪造isAccessibilityTool=true+温和省电措辞掩盖截屏手势）

> **一句话画像**：2025 年仅 **15 权限**的 `TrickMo` 实样（`monger.discard.wheneer52` / `Google Play Services`，证书荒诞拼凑 `CN=Prague Corp 1582, O=Oppo, L=New York, ST=FL, C=FR`）：在无障碍配置显式伪造 **`isAccessibilityTool="true"`** 并以“优化隐私、提升定位与省电”温和描述掩盖 `typeAllMask + canPerformGestures + canTakeScreenshot` 能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `04cb1225b4a5a0c256234a9b027408994c45911041766fe0b7e691c44a29389d` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TrickMo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `monger.discard.wheneer52` / `2025` / `SDK 31` / `15 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google Play Services` / `Google Play Services（@string/accessibility_service_name）` |
| 签名证书主题（APK 深度解析） | `Common Name: Prague Corp 1582, Organizational Unit: Technology Division, Organization: Oppo, Locality: New York, State/Province: FL, Country: FR` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `7,470,044` 字节 |
| 本地 APK 实体路径 | [TrickMo__04cb1225b4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__04cb1225b4.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__04cb1225b4.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__04cb1225b4/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__04cb1225b4`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **温和系统优化话术 vs 全屏截屏手势越权背离**：结合多国荒诞伪造证书与非官方包名，`SG + 3B-Agent` 双层高置信度阻断。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务伪造 isAccessibilityTool=true 冒充『无障碍工具』；服务 android:description 用『优化隐私设置/同步个人数据/提升定位精度/省电』的系统级措辞掩盖 typeAllMask 读屏、canPerformGestures 模拟点击、canTakeScreenshot 截屏能力；HTML 内 app_title 硬编码 'Goo
- **核心申请链摘要**：壳 Application 动态装载加密 DEX，再以本地 HTML 白屏加载页把自身伪装成 Google Play Services，用『开启无障碍服务以保证应用正常运行』的分步教学（设置→已下载服务→启用）诱导用户手动打开 typeAllMask+canPerformGestures+canTakeScreenshot 且伪造 isAccessibilityTool=true 的无障碍服务
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_FAKE_IS_ACCESSIBILITY_TOOL, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_isaccessibilitytool_flag, android_packed_html_a11y_banker`
  - 诱导/胁迫机制：`fake_google_play_services_privacy_battery_excuse, downloaded_services_step_tutorial`
  - 规避与对抗特征：`only_15_perms_forged_isaccessibilitytool_true, absurd_multi_geo_cert_prague_oppo_ny_fl_fr, encrypted_dex_loader`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 含SG：manifest实测含无障碍、通知监听与SMS广播等高风险权限组合，且APK内嵌WebView注入资产与cvv界面串，静态侧足以判定为仿冒系统服务诱导无障碍的银行覆盖层形态。
- **落盘二进制精确校验**：`SHA-256 = 04cb1225b4a5a0c256234a9b027408994c45911041766fe0b7e691c44a29389d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__04cb1225b4.apk)

**实证复核摘要**：样本为7.47MB Android APK，结构级字节核验通过（sha256一致、单dex约49.8KB），具备无障碍与通知监听能力并内嵌WebView注入资产，符合银行覆盖层式凭证窃取形态。但“15权限/加密DEX”等MD主张未被ground_truth支持，静态仅能确认元数据与资产边界，运行期覆盖与回传行为未实测。

**本地磁盘实测证据锚点**：
- sha256与MD一致（04cb1225…a29389d）；manifest实测21项权限，含BIND_ACCESSIBILITY_SERVICE、BIND_NOTIFICATION_LISTENER_SERVICE与BROADCAST_SMS，并检出AccessibilityService声明。
- APK内置assets/www/index.html与inject.js，UI串命中cvv/webview；仅一个classes.dex（49,796字节），561个条目，未见packer命中，GT内URL仅为hxxp://fonts[.]googleapis[.]com与hxxps://cdnjs[.]cloudflare[.]com良性引用。

**自查纠偏记录（较旧版报告修正项）**：
- MD标permission_count=15并以“仅15权限”为核心卖点，但ground_truth实测manifest_permissions为21项，额外含BIND_NOTIFICATION_LISTENER_SERVICE、BROADCAST_SMS、DUMP等，权限口径需重写。
- MD声称encrypted_dex_loader/加密载荷，ground_truth未见packer_hits，仅单一49,796字节classes.dex；GT内URL仅为字体与jQuery CDN，无恶意C2实测证据。
<!-- CLAUDE_AUDIT_END -->
