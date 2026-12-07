---
title: "[sample] Android_EventBot_ItalianPEC2003Overlay_64b9f199（EventBot意大利法定邮箱PEC马甲：TYPE_SYSTEM_ALERT 2003悬浮HTML教程+获权即半透明全屏覆盖）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: 64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\EventBot__64b9f19911.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__64b9f19911"
source_pool: Pool03_StaticOnly
package_name: "com.example.eventbot"
year: 2020
target_sdk: 21
permission_count: 12
attack_surface: ["system_alert_overlay", "financial_keystroke_stealer"]
coercion_mechanisms: ["fake_italian_pec_lure", "single_button_non_cancelable_webview"]
evasion_techniques: ["post_grant_translucent_mask", "webview_based_lure"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-25
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_EventBot_ItalianPEC2003Overlay_64b9f199（EventBot意大利法定邮箱PEC马甲：TYPE_SYSTEM_ALERT 2003悬浮HTML教程+获权即半透明全屏覆盖）

> **一句话画像**：12 权限意大利政企法定电子邮箱 **`Posta Elettronica Certificata (PEC)`** 伪装实样（`com.example.eventbot`）：以 `TYPE_SYSTEM_ALERT (2003)` 系统悬浮窗内嵌本地 HTML 图文教程单按钮推入无障碍列表，获权即刻弹出全屏半透明 WebView 遮罩掩护后台窃取逾 200 款欧系银行/钱包输入与锁屏 PIN。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `EventBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.eventbot` / `2020` / `SDK 21` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Posta Elettronica Certificata` / `Posta Elettronica Certificata` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `2,033,654` 字节 |
| 本地 APK 实体路径 | [EventBot__64b9f19911.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__64b9f19911.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__64b9f19911.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__64b9f19911/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__64b9f19911`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **欧盟法定政务邮箱马甲实证**：应用名、无障碍标签与描述三处统一为 `Posta Elettronica Certificata`，借高信任度政企通讯入口降低警惕。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务实现类为 com.example.eventbot.events、包名为 com.example.eventbot，与宣称的 PEC 品牌完全无关；服务 label 与 android:description 复用 @string/app_name 伪装；无空白/换行挤出、无同形字、无多 activity-alias；targetSdk 21 未使用 isAcce
- **核心申请链摘要**：以意大利法定电子邮箱 PEC 为伪装，用不可取消的 2003 型系统悬浮 AlertDialog 内嵌本地 HTML 图文教程，单按钮把用户直接甩进系统无障碍列表页，获权后立刻用全屏半透明 WebView 遮罩盖住界面。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_SYSTEM_ERROR_OR_OPTIMIZE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED, STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_type_2003_system_overlay_guide, android_financial_keystroke_stealer`
  - 诱导/胁迫机制：`fake_italian_certified_email_pec_lure, single_button_non_cancelable_2003_webview`
  - 规避与对抗特征：`only_12_manifest_permissions, post_grant_fullscreen_translucent_webview_mask, leaked_aosp_test_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验品牌-包名-官方签名强绑定、泄露 AOSP/Debug/全空字段/团伙模板证书（`CR1/CR2`、`CN=Th`、NP 南京）、伪造 `isAccessibilityTool=true`、Manifest 属性名污染、伪字体/伪 JSON 加密载荷、QS Tile 非标准入口及多系统图标别名异常。
  - **HSDR（高敏行为识别）**：拦截 700ms–15s 高频拒权循环跳转、越锁屏透明 Activity、运行期 `DexClassLoader`/`Application.attach` 反射解密、`EXTRA_COMPONENT_NAME` 直达无障碍开关及 Xposed 系统设置篡改。
  - **page-tagger / 3B-Agent（语义研判）**：识别动态换标 HTML、按语种变脸伪装、俄语故意错拼避检、“绕过受限设置”显式教唆按钮及“一词替换型”假系统保护名称，严守良性软件误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 系统悬浮窗内嵌本地 HTML 教程与银行登录/密码文案并存，SG 可在文本层捕获假登录框与诱导语义。
- **落盘二进制精确校验**：`SHA-256 = 64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__64b9f19911.apk)

**实证复核摘要**：EventBot 系 Android 银行覆盖木马实样：静态确认系统悬浮窗、无障碍与媒体投影能力，且含银行登录/密码语义串，具备移动银行覆盖层诱导条件。已字节级校验，未见加壳，静态边界内证据充分。

**本地磁盘实测证据锚点**：
- 实测 manifest_permissions 含 SYSTEM_ALERT_WINDOW 与 BIND_ACCESSIBILITY_SERVICE，a11y_and_perm_hits 另含 MediaProjection
- ui_pwd_hits 命中 password/login/bank/webview；dex_count=1、total_dex_bytes=2,752,440，非零非壳

**自查纠偏记录（较旧版报告修正项）**：
- MD 记 permission_count=12，实测 manifest_permissions 为 16 项
- 包名 com.example.eventbot 为占位式，疑经重打包/样本改编
<!-- CLAUDE_AUDIT_END -->
