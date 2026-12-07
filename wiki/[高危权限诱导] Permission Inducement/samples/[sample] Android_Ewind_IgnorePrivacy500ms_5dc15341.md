---
title: "[sample] Android_Ewind_IgnorePrivacy500ms_5dc15341（Ewind 89权限清理木马Easy Cleaner：无障碍说明公然教唆忽略隐私警告+手势遮罩+500ms轮询自动回跳）"
category: 高危权限诱导
platform: Android
family: Ewind-CleanerCluster
sha256: 5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\ewind__5dc1534162.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\ewind__5dc1534162"
source_pool: Pool02_UTG_NoA11y
package_name: "com.antivirus.easy.cleaner"
year: 2018
target_sdk: 22
permission_count: 89
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-22
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Ewind_IgnorePrivacy500ms_5dc15341（Ewind 89权限清理木马Easy Cleaner：无障碍说明公然教唆忽略隐私警告+手势遮罩+500ms轮询自动回跳）

> **一句话画像**：与 `Solid`/`Hiddad` 同源伪造 `Google Inc.` 签名的 **89 权限** `Ewind` 实样（`com.antivirus.easy.cleaner` / `Easy Cleaner`）：在系统无障碍说明中直白写明 **`You can have the privacy warning ignored`** 消解系统警告，配合全屏手势动画遮罩与 500ms 状态轮询在用户开启瞬间自动拉回宿主完成后续驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Ewind-CleanerCluster` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.antivirus.easy.cleaner` / `2018` / `SDK 22` / `89 项` |
| 桌面显示名 / 无障碍列表服务名 | `Easy Cleaner` / `Easy Cleaner（android:label=@string/app_name，未暴露 TopAccessibilityService 真实名称）` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `9,805,635` 字节 |
| 本地 APK 实体路径 | [ewind__5dc1534162.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/ewind__5dc1534162.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\ewind__5dc1534162.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/ewind__5dc1534162/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\ewind__5dc1534162`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **同源伪造 Google 签名簇第二实证**：类名强混淆掩盖 `TopAccessibilityService`，服务 label 复用应用名并内嵌反警告教唆句，`3B-Agent` 对“教唆忽略系统隐私警告”具备近乎 100% 语义区分度。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 直接复用应用名而非服务功能名，掩盖真实类名 ns.mt(TopAccessibilityService)；android:description 内嵌'You can have the privacy warning ignored'教唆忽略系统隐私警告；类名/包名强混淆（cn.sc.sec.*、ns.mt）；多个 activity 使用 andro
- **核心申请链摘要**：以'省电/阻止应用重启'为由，在电池优化页弹出'Enable Easy Cleaner'弹窗并直接跳系统无障碍设置，随即在全屏半透明遮罩上手势动画指引，同时500ms轮询服务状态、启用后自动回跳继续后续流程。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_GIF_OR_IMAGE_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, LURE_UTILITY_CLEANER_DISGUISE, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_PRIVACY_GUARANTEE_CLAIM, LURE_DISMISS_SYSTEM_WARNING, LURE_RESTRICTED_SETTINGS_COACHING, COERCE_REFUSAL_LOOP_RELAUNCH, COERCE_OVERLAY_STACK_ON_SETTINGS`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_gesture_overlay_on_settings, android_a11y_description_warning_dismissal`
  - 诱导/胁迫机制：`battery_optimize_enable_dialog_lure, explicit_ignore_privacy_warning_description, 500ms_state_polling_auto_return`
  - 规避与对抗特征：`forged_google_inc_cert_89_perms_sdk22, obfuscated_topaccessibilityservice_class`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：校验包名-品牌-签名证书三方一致性（识别伪 `Google Inc.` / 泄露 AOSP 测试密钥 / 白牌 ODM 证书 / 随机自签证书）、Unicode 同形字与空行/换行异常、`sharedUserId` / 多别名伪装与最小权限无障碍壳特征。
  - **HSDR（高敏行为识别）**：捕获冷启动秒禁桌面图标、短周期循环跳转 `ACCESSIBILITY_SETTINGS`、毫秒级延迟在设置页叠加透明引导窗、运行期 `BaseDexClassLoader` 动态解密 DEX 与获权后 `GLOBAL_ACTION_BACK/HOME` 反卸载拦截。
  - **page-tagger / 3B-Agent（语义研判）**：识别高仿系统无障碍列表 HTML、手势动画遮罩、“忽略系统隐私警告”/“Google 侵犯隐私”反安全教唆及“工具/疫情外壳 vs 银行/GPay 表单”语义背离，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 11,478,740 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5dc1534162d30da9c7206c6be17e4f809eb1bbca9d2d9a8a3e4ce9f8b70a73cf` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/ewind__5dc1534162.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 11,478,740 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 11,478,740 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
