---
title: "[sample] Android_Solid_94PermSmartSecurityLeakDr_1e371993（Solid 94权限伪Google签名清理簇Smart Security：说明文穿帮自称Dr. Security+手指动画遮罩+500ms轮询）"
category: 高危权限诱导
platform: Android
family: Solid-CleanerCluster
sha256: 1e37199321e98f9d2efb30fd2a5f2b41ffa076b393a9a2a657fb764fc4a2d520
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\solid__1e37199321.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\solid__1e37199321"
source_pool: Pool02_UTG_NoA11y
package_name: "com.antivirus.booster.smart.security"
year: 2018
target_sdk: 22
permission_count: 94
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-29
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Solid_94PermSmartSecurityLeakDr_1e371993（Solid 94权限伪Google签名清理簇Smart Security：说明文穿帮自称Dr. Security+手指动画遮罩+500ms轮询）

> **一句话画像**：与 Wave 22 伪 `Google Inc.` 清理木马簇同源的 **94 权限**成员 `Smart Security`（`com.antivirus.booster.smart.security`，`targetSdk=22`）：无障碍配置描述穿帮残留同伙应用名 `Dr. Security` 且公然写明 `You can have the privacy warning ignored`，配合 1 秒延迟手指动画遮罩与 500ms 轮询逼开 `BatteryOptimizeService` 实施全局控制。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `1e37199321e98f9d2efb30fd2a5f2b41ffa076b393a9a2a657fb764fc4a2d520` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Solid-CleanerCluster` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.antivirus.booster.smart.security` / `2018` / `SDK 22` / `94 项` |
| 桌面显示名 / 无障碍列表服务名 | `Smart Security` / `Smart Security` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `9,908,263` 字节 |
| 本地 APK 实体路径 | [solid__1e37199321.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__1e37199321.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__1e37199321.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/solid__1e37199321/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\solid__1e37199321`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **伪 Google 签名清理家族四联矩阵实证**：进一步量化同源黑产换壳模板在真实在野权限诱导样本中的占比。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务类命名为 com.anti.security.service.BatteryOptimizeService（BatteryOptimize 与实际窗口内容读取/自动点击能力不符）；配置描述自称 Dr. Security 与显示名 Smart Security 不一致；描述中明写 You can have the privacy warning ignored 以弱
- **核心申请链摘要**：以安全等级/权限中心页面包装，用户点击无障碍项即直跳系统无障碍列表，1 秒后拉起全屏半透明遮罩加手指动画指导开启 Smart Security，并每 500ms 轮询服务状态、返回即重开权限页形成无跳过闭环
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_UTILITY_CLEANER_DISGUISE, LURE_DISMISS_SYSTEM_WARNING, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_NO_SKIP_NON_CANCELABLE, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_settings_finger_animation_overlay, android_a11y_description_warning_dismissal`
  - 诱导/胁迫机制：`security_center_1s_finger_overlay_plus_500ms_loop, explicit_ignore_privacy_warning_description`
  - 规避与对抗特征：`94_permissions_forged_google_inc_cert_sdk22, mismatched_dr_security_copy_paste_description`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验极简 3–4 权限动态加载壳、四重零宽不可见字符（`U+200B/C/D/2060`）、`app_name` 伪装为其他头部包名（`com.whatsapp`）、`isAccessibilityTool=true` 伪造、Manifest 节点污染、商业加固壳（AppSealing/爱加密/DPT/Tinker）及团伙证书指纹。
  - **HSDR（高敏行为识别）**：拦截反射替换 `ContextImpl`、Tinker/DexClassLoader 内存解密注入、0.5–15 秒高频跳转循环、MIUI/系统设置页叠加假开关及 Google Play 自动点击 5 星刷榜行为。
  - **page-tagger / 3B-Agent（语义研判）**：识别 HTML 假权限弹窗预演、OEM 机型定制化教学模板、“杀软会误报”反安全抹黑话术、祈使动词伪服务名（`Aktif Ediniz`）与利益诱惑名（`Get more money`），严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 11,460,020 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1e37199321e98f9d2efb30fd2a5f2b41ffa076b393a9a2a657fb764fc4a2d520` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__1e37199321.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 11,460,020 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 11,460,020 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
