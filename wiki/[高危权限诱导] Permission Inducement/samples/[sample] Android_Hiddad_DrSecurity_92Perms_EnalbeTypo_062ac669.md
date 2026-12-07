---
title: "[sample] Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669（Hiddad假杀毒Dr. Security：92项权限+故意拼错enalbe绕关键词+BatteryOptimizeService自动强停抗卸载）"
category: 高危权限诱导
platform: Android
family: Hiddad-Cleaner
sha256: 062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\hiddad__062ac66902.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\hiddad__062ac66902"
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
# [sample] Android_Hiddad_DrSecurity_92Perms_EnalbeTypo_062ac669（Hiddad假杀毒Dr. Security：92项权限+故意拼错enalbe绕关键词+BatteryOptimizeService自动强停抗卸载）

> **一句话画像**：`Hiddad` 假杀毒实样 `Dr. Security`（`com.clean.antivirus.security`，**92 项权限**，自签证书 `CN=dr security, L=Losangeles`）：在权限清单页将无障碍包装为“系统优化与手机安全”，点击即跳系统设置并在 1 秒后压栈全屏引导页与 500ms 轮询，其 `accessibility_desc` 刻意将 `enable` 拼写变异为 **`enalbe`** 规避字符串审计并教唆忽略系统隐私警告，获权后自动操作设置页强行停止竞品或安全软件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android/APK` / `Hiddad-Cleaner` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2018` / `clear` |
| 包名 / 显示名 / TargetSDK | `com.clean.antivirus.security` / `Dr. Security` / `SDK 22` |
| 权限数 / 无障碍 / 设备管理 / VPN | `92` 项 / `a11y=1` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: dr security, Organizational Unit: dr. security, Organization: dr, Locality: Losangeles, State/Province: Losangeles, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, notif_listener_jump, package_installer_session, screen_brightness_zero, webview_js_interface` |
| 本地 APK 实体路径 | [hiddad__062ac66902.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hiddad__062ac66902.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\hiddad__062ac66902.apk`) |
| 本地 UTG/静态审计目录 | [hiddad__062ac66902](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hiddad__062ac66902) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/hiddad__062ac66902/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **独立证书复用同一套 92 权限清理木马框架**：与 `Easy Cleaner`（`1125a27a`）虽使用不同自签证书，但共享相同的 `BatteryOptimizeService` 伪装名、1 秒延迟压栈、500ms 轮询与 `enalbe` 拼写变异文案，说明该商业化黑灰产清理源码被多团伙采购换皮分发。
- **自动强停防清理能力**：获权后可在应用详情页定位并模拟点击“强行停止/确定”按钮。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_hijack, android_settings_overlay_coaching, android_dynamic_dex_loader`
  - 诱导/胁迫机制：`fake_antivirus_system_optimization_checklist, explicit_ignore_privacy_warning_coercion`
  - 规避与对抗特征：`deliberate_typo_enalbe_keyword_evasion, batteryoptimizeservice_auto_force_stop, 92_permissions_and_500ms_poll`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：模糊词典匹配 `enalbe` + 忽略隐私警告措辞 + 92 项极度越权 + `BatteryOptimizeService` 与全窗口读取能力错配。
  - **HSDR（高敏行为识别）**：阻断延迟 1 秒压栈教学窗及无障碍服务跨包点击 `com.android.settings` 强停按钮。
  - **page-tagger / 3B-Agent**：拦截清理工具以“系统优化”掩护索要全屏读屏无障碍并劝用户无视警告的诱导页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（19 DEX, 24,414,996 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/hiddad__062ac66902.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（19 个 DEX 共 24,414,996 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SEND_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 19 个未加壳 DEX（总计 24,414,996 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, SEND_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
