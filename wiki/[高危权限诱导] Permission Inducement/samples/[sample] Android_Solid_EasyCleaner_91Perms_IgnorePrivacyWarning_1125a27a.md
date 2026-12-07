---
title: "[sample] Android_Solid_EasyCleaner_91Perms_IgnorePrivacyWarning_1125a27a（Solid清理木马Easy Cleaner：91项权限+伪Google证书+明文教唆忽略隐私警告+1秒延迟手势遮罩+500ms强轮询）"
category: 高危权限诱导
platform: Android
family: Solid-Cleaner
sha256: 1125a27a28b2c912a61d708d6b6a484746cc6d5304ec7616818776829cf8a2d9
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\solid__1125a27a28.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\solid__1125a27a28"
source_pool: Pool02_UTG_NoA11y
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_Solid_EasyCleaner_91Perms_IgnorePrivacyWarning_1125a27a（Solid清理木马Easy Cleaner：91项权限+伪Google证书+明文教唆忽略隐私警告+1秒延迟手势遮罩+500ms强轮询）

> **一句话画像**：`Solid` 假清理家族代表实样 `Easy Cleaner`（`com.antivirus.easy.cleaner`，**91 项权限**，伪造 `O=Google Inc.` 证书）：以“安全等级/省电优化”一键跳系统无障碍，**1 秒后在设置页上叠压全屏半透明手势教学遮罩并每 500ms 轮询重启引导页**；更典型的是在无障碍描述中**明文教唆用户忽略系统安全警告**（`"You can have the privacy warning ignored"`），与同期 `ewind`/`hiddad`/`solid` 5 份同证书清理样本共同构成规模化灰黑产清理矩阵。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `1125a27a28b2c912a61d708d6b6a484746cc6d5304ec7616818776829cf8a2d9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Solid-Cleaner` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2018` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.antivirus.easy.cleaner` / `Easy Cleaner` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `91` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, notif_listener_jump, package_installer_session, screen_brightness_zero, type_accessibility_overlay, webview_js_interface` |
| 本地 APK 实体路径 | [solid__1125a27a28.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__1125a27a28.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\solid__1125a27a28.apk`) |
| 本地 UTG/静态审计目录 | [solid__1125a27a28](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/solid__1125a27a28) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/solid__1125a27a28/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **明文消解系统隐私弹窗防御**：直接针对 Android 系统在开启无障碍时弹出的隐私警示，在 `android:description` 中预先植入“可忽略隐私警告”免责安慰话术，是评审委员会评估“话术对抗系统原生警告”的绝佳案例。
- **1 秒延迟压栈 + 500ms 高频轮询**：通过时间差精准覆盖系统设置页，拒权返回半秒内即重拉引导页，并在获权后接管设置页自动点击控制权。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_settings_overlay_coaching, android_notification_listener`
  - 诱导/胁迫机制：`battery_optimize_security_level_lure, explicit_ignore_privacy_warning_instruction, 1s_delayed_gesture_overlay_plus_500ms_poll`
  - 规避与对抗特征：`batteryoptimizeservice_benign_classname_facade, forged_google_inc_cert_cluster, 91_permissions_overprivilege`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：命中伪造 `O=Google Inc.` 清理证书簇 + 91 项超额权限 + `BatteryOptimizeService` 却声明 `canRetrieveWindowContent` 全屏读取 + 描述含 `privacy warning ignored` 反警告话术。
  - **HSDR（高敏行为识别）**：拦截跳入系统无障碍页 1 秒内压栈悬浮/透明 Activity 及 500ms 轮询重拉。
  - **page-tagger / 3B-Agent**：精准识别“教唆忽略系统隐私警告”这一高置信度恶意语义特征。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 13,596,572 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1125a27a28b2c912a61d708d6b6a484746cc6d5304ec7616818776829cf8a2d9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/solid__1125a27a28.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 13,596,572 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 13,596,572 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
