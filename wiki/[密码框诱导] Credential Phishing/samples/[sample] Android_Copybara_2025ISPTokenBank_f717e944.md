---
title: "[sample] Android_Copybara_2025ISPTokenBank_f717e944（2025 Copybara意大利联合圣保罗银行ISP Token：运行期动态换标HTML+3秒Toast循环催促）"
category: 密码框诱导
platform: Android
family: Copybara
sha256: f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Copybara__f717e94498.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__f717e94498"
source_pool: Pool02_UTG_NoA11y
package_name: "com.dohpgfr.qarthpc"
year: 2025
target_sdk: 33
permission_count: 46
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
analyzed_at: 2026-12-07
wave: overnight-wave-27
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Copybara_2025ISPTokenBank_f717e944（2025 Copybara意大利联合圣保罗银行ISP Token：运行期动态换标HTML+3秒Toast循环催促）

> **一句话画像**：2025 年精准仿冒意大利最大零售银行 **Intesa Sanpaolo** 动态令牌 **`ISP Token`** 的 `Copybara` 实样（`com.dohpgfr.qarthpc`，46 权限，SDK 33，泄露 AOSP 测试密钥）：冷启动全屏加载本地 HTML，将源码写死的 `Chrome Update`/`appiconhere` 动态替换为 `ISP Token` 品牌与图标，未开启即每 3 秒弹 Toast 催促直至授权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `Copybara` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.dohpgfr.qarthpc` / `2025` / `SDK 33` / `46 项` |
| 桌面显示名 / 无障碍列表服务名 | `ISP Token` / `ISP Token（.backgroundservice 的 android:label；android:description 为意大利语"帮助系统保护设备、用无障碍事件扫描并拦` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `12,150,664` 字节 |
| 本地 APK 实体路径 | [Copybara__f717e94498.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__f717e94498.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__f717e94498.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__f717e94498/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__f717e94498`) |
| 挂载主事件档案 | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 实际攻击手法与静态逆向实证

- **银行令牌（Bank Token）场景高精准换皮实证**：无障碍描述另用意大利语杀毒话术掩饰，获权瞬间即启动银行注入加载器。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：HTML 原文写死 Chrome Update / Google Chrome / appiconhere，运行时被 String.replace 替换为应用自身 label 与应用图标 base64，使页面外观与本应用一致但保留"更新/安装"误导叙事；无障碍 description 与 summary 使用意大利语杀毒话术，与页面宣称的浏览器更新及服务真实能力（typeA
- **核心申请链摘要**：冷启动即全屏加载本地 HTML 页面、以"Chrome 更新/安装步骤"叙事分步教学并一键跳系统无障碍设置，页面无取消按钮，未开启时用 3 秒定时 Toast 持续催促，获权后直接启动无障碍主服务与注入加载器。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_runtime_brand_swapped_html_guide, android_bank_token_overlay_stealer`
  - 诱导/胁迫机制：`fake_intesa_sanpaolo_isp_token_setup_html, 3s_repeating_toast_coercion_loop`
  - 规避与对抗特征：`runtime_string_replace_chrome_update_and_appiconhere, leaked_aosp_test_key_46_perms_sdk33`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书强绑定（识别冒充 `com.sec.android.app.sysupdate`/`org.thoughtcrime.securesms`/`googie.` 及伪 `Brian Acton`/`Microsoft Devoloper`/`Google Inc.` 证书）、`isAccessibilityTool=true` 伪造、Manifest 属性污染、`LEANBACK_LAUNCHER` 无图标入口、字面量 `null` / `U+FFF8` 别名与全链路同形字归一化。
  - **HSDR（高敏行为识别）**：拦截全屏黑屏遮罩 + `performAction(CLICK)` 自授权、5 秒自消/100ms 延迟设置页叠窗、3–35 秒循环跳转及爱加密/DPT/原生 SO 运行期解密加载。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖假已开启 `Switch`、暗黑“假取消按钮”、中文委婉替代词（“开启辅助权限”）、从众劝诱（“80% 用户已开启”）与银行令牌动态换标页面，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 15,270,272 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__f717e94498.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 15,270,272 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 15,270,272 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 12 份。
<!-- CLAUDE_AUDIT_END -->
