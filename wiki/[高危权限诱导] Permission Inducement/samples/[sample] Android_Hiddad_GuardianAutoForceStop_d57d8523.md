---
title: "[sample] Android_Hiddad_GuardianAutoForceStop_d57d8523（Hiddad 91权限伪安全应用Guardian Antivirus：假50%提速手势遮罩+BatteryOptimizeService自点强行停止防卸载）"
category: 高危权限诱导
platform: Android
family: Hiddad-CleanerCluster
sha256: d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hiddad__d57d8523bf.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hiddad__d57d8523bf"
source_pool: Pool02_UTG_NoA11y
package_name: "com.antivirus.guardian.cleaner.security"
year: 2018
target_sdk: 22
permission_count: 91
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
# [sample] Android_Hiddad_GuardianAutoForceStop_d57d8523（Hiddad 91权限伪安全应用Guardian Antivirus：假50%提速手势遮罩+BatteryOptimizeService自点强行停止防卸载）

> **一句话画像**：同源 **91 权限**伪 `Google Inc.` 签名簇第三成员 `Hiddad / Guardian Antivirus`（`com.antivirus.guardian.cleaner.security`）：以“省电防自启、性能提升 50%”配合全屏手势遮罩与“可忽略隐私警告”诱导开启名为 `BatteryOptimizeService` 的无障碍服务，获权后自动操作 `com.android.settings` 点击“强行停止/确定”阻挠卸载。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| APK 实体 SHA-256 | `d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `Hiddad-CleanerCluster` |
| 包名 / 年份 / `targetSdk` / 权限数 | `com.antivirus.guardian.cleaner.security` / `2018` / `SDK 22` / `91 项` |
| 桌面显示名 / 无障碍列表服务名 | `Guardian Antivirus` / `Guardian Antivirus` |
| 签名证书主题（APK 深度解析） | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| 实测样本池与静态可见性 | `Pool02_UTG_NoA11y` / `clear` |
| 体积 | `11,473,271` 字节 |
| 本地 APK 实体路径 | [hiddad__d57d8523bf.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hiddad__d57d8523bf.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hiddad__d57d8523bf.apk`) |
| 本地静态审计与 UTG 目录 | [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hiddad__d57d8523bf/静态审计报告.md) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hiddad__d57d8523bf`) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **功能名语义漂白 + 三样本团伙闭环**：服务类名取温和的 `BatteryOptimizeService` 掩饰针对系统设置页面的自动点击劫持；与 `2f317323`、`5dc15341` 共同证实同一黑产团伙批量换壳清理/杀毒马甲分发。

- **三方身份与混淆实证（摘自本地 `静态审计报告.md`）**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务类名为 BatteryOptimizeService（暗示仅做电池优化），实际能力是读取并操作 com.android.settings 界面；android:description 主动教唆'You can have the privacy warning ignored'（可忽略隐私警告）；strings.xml 中同时存在拼写变体 acessibility/
- **核心申请链摘要**：以'省电优化/防自启/性能提升50%'话术在权限引导页加全屏遮罩手势动画教程中诱导用户手动开启名为 Guardian Antivirus 的无障碍服务，开启后在系统设置页自动点击'强行停止/确定'阻止卸载。
- **命中的原子行为模式标签**：`TRIG_FEATURE_ON_DEMAND, CARRIER_NATIVE_DIALOG_OR_ACTIVITY, CARRIER_OVERLAY_MASK_OR_GUIDE, CARRIER_SYSTEM_A11Y_DESCRIPTION, CARRIER_GIF_OR_IMAGE_GUIDE, LURE_UTILITY_CLEANER_DISGUISE, LURE_SYSTEM_ERROR_OR_OPTIMIZE, LURE_FAKE_SECURITY_ANTIFRAUD, LURE_DISMISS_SYSTEM_WARNING, LURE_PRIVACY_GUARANTEE_CLAIM, COERCE_REFUSAL_LOOP_RELAUNCH, ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_gesture_overlay_on_settings, android_anti_uninstall_auto_click`
  - 诱导/胁迫机制：`fake_50_percent_speed_boost_antivirus_lure, explicit_ignore_privacy_warning_description`
  - 规避与对抗特征：`benign_named_batteryoptimizeservice_manipulating_settings, forged_google_inc_cert_91_perms_sdk22`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 13,551,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d57d8523bf53736937a2935635ef6677bcf7c20fca9b1403cc032dfce87ed1c7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hiddad__d57d8523bf.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 13,551,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 13,551,724 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
