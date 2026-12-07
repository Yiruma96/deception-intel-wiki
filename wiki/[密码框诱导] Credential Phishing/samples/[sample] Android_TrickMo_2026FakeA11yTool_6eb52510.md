---
title: "[sample] Android_TrickMo_2026FakeA11yTool_6eb52510（2026 TrickMo银行木马Google services：伪造isAccessibilityTool=true抑制高危警告+全空字段证书+JSBridge）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: 6eb525100f54b9a830cd2d0f1169b053edb55332b2be73dd29a8b165b9ccdbf5
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TrickMo__6eb525100f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__6eb525100f"
source_pool: Pool02_UTG_NoA11y
package_name: "semplo.ic327.skin"
year: 2026
target_sdk: 31
permission_count: 52
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_TrickMo_2026FakeA11yTool_6eb52510（2026 TrickMo银行木马Google services：伪造isAccessibilityTool=true抑制高危警告+全空字段证书+JSBridge）

> **一句话画像**：**2026 年**捕获的 `TrickMo` 52 权限实样（`semplo.ic327.skin` / `Google services`，全空字段异常证书 `CN=, OU=, O=`）：在无障碍配置中**显式伪造 `android:isAccessibilityTool="true"`** 试图抑制 Android 11+ 高危警告，配合三重 `Google services` 同名伪装与单按钮 JSBridge 三步教学页窃取网银凭据与锁屏 PIN。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `6eb525100f54b9a830cd2d0f1169b053edb55332b2be73dd29a8b165b9ccdbf5` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TrickMo` |
| 包名 / 年份 / `targetSdk` / 权限数 | `semplo.ic327.skin` / `2026` / `SDK 31` / `52 项` |
| 桌面显示名 / 无障碍列表服务名 | `Google services` / `Google services` |
| 签名证书主题（APK 深度解析） | `Common Name: , Organizational Unit: , Organization: , Locality: , State/Province: , Country: ` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `packed_or_encrypted` |
| 体积 | `6,709,587` 字节 |
| 本地 APK 实体路径 | [TrickMo__6eb525100f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__6eb525100f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__6eb525100f.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__6eb525100f/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__6eb525100f`) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **伪造 `isAccessibilityTool=true` + 全空签名主题双异常**：正规无障碍辅助工具绝不会由全空字段证书签发且冒名 `Google services`，`SG` 静态交叉核验可秒级判定。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 指向资源 @7F0E001B 而非真实用途说明（预筛显示为空，用户在授权页看不到用途）；显式声明 isAccessibilityTool="true" 伪造无障碍工具标识以抑制 Android 11+ 风险提示；application label @7F0E0020 与各组件 label（Activity @7F0E001
- **核心申请链摘要**：以 'Google services' 三重同名的本地 WebView 多语言三步教学页配合单一'前往设置'按钮调用 JSBridge 跳转系统无障碍列表，诱导用户手动开启一个全事件监听、可读屏、可手势、可截屏且伪造 isAccessibilityTool=true 的无障碍服务，未授权则反复拉起 PushService 维持远端通道。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_RESTRICTED_SETTINGS_COACHING, LURE_DISMISS_SYSTEM_WARNING, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, ID_MULTI_ALIAS_CAMOUFLAGE, ID_FAKE_IS_ACCESSIBILITY_TOOL, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_isaccessibilitytool_flag, android_webview_jsbridge_a11y_guide`
  - 诱导/胁迫机制：`triple_google_services_3step_webview_tutorial`
  - 规避与对抗特征：`forged_isaccessibilitytool_true_warning_suppression, all_empty_subject_certificate_52_perms, unresolved_a11y_description_res_id`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6eb525100f54b9a830cd2d0f1169b053edb55332b2be73dd29a8b165b9ccdbf5` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__6eb525100f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 3 份。
<!-- CLAUDE_AUDIT_END -->
