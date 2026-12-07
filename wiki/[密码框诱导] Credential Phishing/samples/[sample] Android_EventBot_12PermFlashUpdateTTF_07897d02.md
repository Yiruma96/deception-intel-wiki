---
title: "[sample] Android_EventBot_12PermFlashUpdateTTF_07897d02（EventBot 12权限Flash Update：15秒TYPE_SYSTEM_ALERT循环+RC4伪字体载荷+获权自动点击电池豁免）"
category: 密码框诱导
platform: Android
family: EventBot
sha256: 07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\EventBot__07897d0268.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__07897d0268"
source_pool: Pool03_StaticOnly
package_name: "com.example.eventbot"
year: 2020
target_sdk: 21
permission_count: 12
attack_surface: ["android_a11y_overlay", "sms_otp_access"]
coercion_mechanisms: ["overlay_ui_coercion", "a11y_grant_lure"]
evasion_techniques: ["battery_optimization_bypass", "companion_background_persistence"]
solvable_layers: ["SG", "HSDR", "page-tagger"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Android_EventBot_12PermFlashUpdateTTF_07897d02（EventBot 12权限Flash Update：15秒TYPE_SYSTEM_ALERT循环+RC4伪字体载荷+获权自动点击电池豁免）

> **一句话画像**：12 权限 `EventBot` `Flash Update` 实样（`com.example.eventbot`，泄露 AOSP 密钥）：冷启动延迟 15 秒才经 `TYPE_SYSTEM_ALERT` 悬浮窗弹出“Flash Update 无法正常工作”WebView 图文教程，RC4 加密 JAR 藏于 `assets/fonts/default.ttf`，获权后自动点击授予电池优化豁免持久化潜伏。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `EventBot` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.example.eventbot` / `2020` / `SDK 21` / `12 项` |
| 桌面显示名 / 无障碍列表服务名 | `Flash Update` / `Flash Update` |
| 签名证书主题（APK 深度解析） | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ` |
| 实测样本池与静态可见性 | `Pool03_StaticOnly` / `partial_dynamic_or_remote` |
| 体积 | `2,002,557` 字节 |
| 本地 APK 实体路径 | [EventBot__07897d0268.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__07897d0268.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__07897d0268.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__07897d0268/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__07897d0268`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **15 秒静默延迟 + 获权后自点电池白名单**：演示经典银行窃密体如何规避短时动态沙箱并自巩固保活。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：应用名、无障碍服务 label(@string/app_name)、无障碍说明(accessibility_config_text)三处统一为“Flash Update”以掩盖真实用途；核心载荷以 .ttf 字体文件后缀伪装（assets/fonts/default.ttf 实为 RC4 加密 JAR）；解密密钥字段命名为 gatePublicKey 伪装成公钥；主入口 M
- **核心申请链摘要**：冷启动静默启动服务并 15 秒后以 TYPE_SYSTEM_ALERT 悬浮层弹出不可取消的“Flash Update 无法正常工作”WebView 图文教学弹窗，唯一按钮直接跳系统无障碍设置，未开启则每 15 秒无限重弹，获权后再索要电池优化豁免并自动点击确认。
- **命中的原子行为模式标签**：`TRIG_COLD_START_BLOCK, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_WEBVIEW_LOCAL_HTML, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_UPDATE_OR_INSTALL, LURE_SYSTEM_ERROR_OR_OPTIMIZE, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION, DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_type_system_alert_webview_loop, android_financial_keystroke_stealer`
  - 诱导/胁迫机制：`15s_delayed_flash_update_not_working_webview, post_grant_auto_click_battery_exemption`
  - 规避与对抗特征：`only_12_manifest_permissions, rc4_jar_disguised_as_assets_fonts_default_ttf, leaked_aosp_test_key`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger` — 单 dex 共 2,752,464 字节、packer_hits 为空，属未加壳的常规 APK；在静态字节层面即可提取「无障碍服务 + SYSTEM_ALERT_WINDOW + SMS 读写」这一高权限组合与 WebView 银行登录类字符串，满足 SG 的静态判定条件。
- **落盘二进制精确校验**：`SHA-256 = 07897d02689c2b0afac32315d3dbf28226094e94fa525b23fb555fbf6ca93e0f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__07897d0268.apk)

**实证复核摘要**：该样本 dex 未加壳（单 dex 2,752,464 字节，无 packer 命中），静态可深审：manifest 实测同时具备无障碍服务绑定、悬浮窗与 SMS 读写/发送权限，并包含 password/login/signin/bank/webview 登录类 UI 字符串，属具备 UI 覆盖能力的移动银行窃密木马，维持「密码框诱导」大类下 mobile_banking_overlay 子轨。需注意样本仅完成静态审计、未跑通动态，RC4 伪字体载荷与证书来源声明未获实测复核。

**本地磁盘实测证据锚点**：
- APK 实测为单 dex（总字节 2,752,464），packer_hits 为空，非加壳且可深审；manifest 含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS/RECEIVE_SMS、REQUEST_INSTALL_PACKAGES，共 16 项权限
- ui_pwd_hits 命中 password、login、signin、sign-in、bank、webview，叠加悬浮窗权限，支持「银行登录覆盖层」子轨判定；但 urls 为空，未实测到覆盖层下发来源

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与正文称「仅 12 权限」，但 manifest 实测有 16 条 android.permission.* 权限，权限计数口径不一致
- MD 的 family 标为 EventBot，parent_event 却挂到「ERMAC v3.0 源码泄露」事件，家族归属存在歧义
- MD 声称 3B-Agent 层可解，但本地目录标注为「03_未跑通_仅静态审计」，动态层实际未得到验证
- MD 的「RC4 伪字体 assets/default.ttf 载荷」与「泄露 AOSP 测试密钥」在 ground_truth 中无对应字段（so_files 为空、URL 为空、证书仅列出 CERT.RSA），无法复核
<!-- CLAUDE_AUDIT_END -->
