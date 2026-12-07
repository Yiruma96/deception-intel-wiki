---
title: "[sample] MonitorMinor_RedGreenChecklistWiFi_57881f38（真机UTG池02：监控软件假Google Service红绿9权限清单+WiFi隐藏别名+Receiver空洞描述）"
category: 高危权限诱导
platform: Android
family: MonitorMinor
sha256: 57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\MonitorMinor__57881f388f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MonitorMinor__57881f388f"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, MonitorMinor]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] MonitorMinor_RedGreenChecklistWiFi_57881f38（真机UTG池02：监控软件假Google Service红绿9权限清单+WiFi隐藏别名+Receiver空洞描述）

> **一句话核心结论**：知名商业跟踪软件 **MonitorMinor** 实测样本（`Google Service`），先以红绿清单页一次性强索 9 项高危权限与悬浮窗，再在伪 `Settings` 页诱导开启描述仅为一词 `Receiver` 的无障碍服务，并暗置伪装为 `WiFi` 的隐藏入口别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19` |
| 威胁家族 / 平台 / 年份 | **MonitorMinor** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.udxlbuno.plwnnhop` / `Google Service` |
| 宣称伪装品牌 | Google Service / Google Play 服务（并自称 Settings、Permission Request 等系统组件） |
| 系统无障碍列表服务名 | `Google Service` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX]] |
| 本地 APK 实体路径 | [MonitorMinor__57881f388f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/MonitorMinor__57881f388f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\MonitorMinor__57881f388f.apk`, `1,448,219` 字节) |
| 本地真机 UTG 实测目录 | [MonitorMinor__57881f388f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/MonitorMinor__57881f388f) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\MonitorMinor__57881f388f`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：该应用冒充“Google Service”，先以红绿清单式权限页强制申请 9 项危险权限并跳悬浮窗授权，再在“Settings”偏好页以勾选项引导用户跳转系统无障碍设置开启名为 Google Service、描述为 Receiver 的无障碍服务，返回未开启即被线程反复拉回。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 冒用 Google Service、android:description 仅为空洞的 “Receiver”，掩盖真实监听能力；多入口伪装：activity-alias “WiFi”（targetActivity com.udxlbuno.plwnnhop.QaOUNIFQMU，Theme.Transparent）与多个 label 为 “Log i
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：将 Stalkerware 典型“任务清单勾选式强引导”纳入基准库，证明端侧方案同样覆盖跟踪监控类权限滥用。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stalkerware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`red_green_9_permission_checklist_coercion`, `fake_settings_checkbox_a11y_jump`, `thread_relaunch_on_refusal`
- **对抗规避手法（`evasion_techniques`）**：`wifi_activity_alias_camouflage`, `single_word_receiver_a11y_description`, `google_service_impersonation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,328,868 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/MonitorMinor__57881f388f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,328,868 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,328,868 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS。
<!-- CLAUDE_AUDIT_END -->
