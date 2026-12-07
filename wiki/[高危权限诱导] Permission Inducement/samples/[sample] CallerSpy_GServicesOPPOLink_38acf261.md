---
title: "[sample] CallerSpy_GServicesOPPOLink_38acf261（真机UTG池02：冒充GSERVICES批量索权+定向跳转OPPO悬浮窗受限设置+裸项无障碍）"
category: 高危权限诱导
platform: Android
family: CallerSpy
sha256: 38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd
first_seen: 2019
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\CallerSpy__38acf26161.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\CallerSpy__38acf26161"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, CallerSpy]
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
# [sample] CallerSpy_GServicesOPPOLink_38acf261（真机UTG池02：冒充GSERVICES批量索权+定向跳转OPPO悬浮窗受限设置+裸项无障碍）

> **一句话核心结论**：Pool-02 实测 **CallerSpy** 间谍样本（`com.sas.gservices.accesibility`，`GSERVICES`），借大量假 Google Play Services 故障/更新弹窗冷启动批量索权，内置针对 OPPO 悬浮窗与应用详情页的定向跳转，同时在系统列表挂出零标签零说明的无障碍裸项。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd` |
| 威胁家族 / 平台 / 年份 | **CallerSpy** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.sas.gservices.accesibility` / `GSERVICES` |
| 宣称伪装品牌 | Google Play services（Google Play 服务） |
| 系统无障碍列表服务名 | `GSERVICES（服务未声明 android:label，回退为应用名；android:description 为空，无障碍列表中无任何用途说明）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX]] |
| 本地 APK 实体路径 | [CallerSpy__38acf26161.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/CallerSpy__38acf26161.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\CallerSpy__38acf26161.apk`, `3,751,505` 字节) |
| 本地真机 UTG 实测目录 | [CallerSpy__38acf26161](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/CallerSpy__38acf26161) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\CallerSpy__38acf26161`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：应用以 GSERVICES（冒用 Google Play 服务）身份冷启动即批量索权，并用原生弹窗与 APPLecation_DETAILS/OPPO 悬浮窗设置跳转把用户推向受限设置，而无障碍服务本身以无 label、无 description 的裸项出现在系统列表中，缺少任何应用内用途说明或专门引导页。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务不设 android:label 与 android:description，系统列表中只剩应用名、无解释；资源内植入大量 Google Play services 假故障/假更新话术冒充官方组件；accessibility_service_config 的 packageNames 仍为模板值 com.example.abdullah.accesibility_
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`LURE_RESTRICTED_SETTINGS_COACHING`
- **个案关键洞察**：直接呈现非银行类商业监控木马对国产 OPPO ROM 悬浮窗设置页的定向深链适配。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_oem_restricted_settings_jump`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_google_play_services_error_update_lure`, `oppo_overlay_settings_deep_link`
- **对抗规避手法（`evasion_techniques`）**：`missing_a11y_label_and_description`, `residual_template_package_names`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,276,396 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/CallerSpy__38acf26161.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,276,396 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,276,396 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS。
<!-- CLAUDE_AUDIT_END -->
