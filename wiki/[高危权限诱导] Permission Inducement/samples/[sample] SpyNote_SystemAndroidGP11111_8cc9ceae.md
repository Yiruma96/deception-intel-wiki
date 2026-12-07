---
title: "[sample] SpyNote_SystemAndroidGP11111_8cc9ceae（真机UTG：纯透明无遮罩零文案直跳+冒充System Android系统组件）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 8cc9ceaefc3a9aac5b1e1a7e482e92ba67d3dfc37fea6709e2c176a87a9adc61
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__8cc9ceaefc.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__8cc9ceaefc"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, SpyNote]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SpyNote_SystemAndroidGP11111_8cc9ceae（真机UTG：纯透明无遮罩零文案直跳+冒充System Android系统组件）

> **一句话核心结论**：真机 UTG 实测 SpyNote 极简对抗对照样本（`cmf0.c3b5bm90zq.patch`，`System Android`）：无空白换行、无同形字、无多别名、无伪造遮罩，仅凭混淆类 `C1~C15` + 透明 Activity + 开关 `gp="11111"` 无限重跳系统设置页逼开冒名为 `System Android` 的无描述服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `8cc9ceaefc3a9aac5b1e1a7e482e92ba67d3dfc37fea6709e2c176a87a9adc61` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2020` |
| 包名 / 桌面显示名 | `cmf0.c3b5bm90zq.patch` / `System Android` |
| 宣称伪装品牌 | 冒充 Android 系统组件（System Android），实际为 SpyNote 系远程控制木马 |
| 系统无障碍列表服务名 | `System Android（C1 未声明 android:label，系统回落至 @string/app_name / @string/s 同为 System Android；无 android:description）` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__8cc9ceaefc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__8cc9ceaefc.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__8cc9ceaefc.apk`, `772,055` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__8cc9ceaefc](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__8cc9ceaefc) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__8cc9ceaefc`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：透明无 UI 的 Launcher Activity 依据本地字符串 gp="11111" 在冷启动时直接 startActivity 跳转系统无障碍设置页，并在 onResume 中无限重跳直至授权，全程无任何说明文字、无取消按钮、无引导遮罩
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无空白/换行挤出、无同形字、无多 activity-alias、无伪造 isAccessibilityTool；混淆手法为：①包名/类名全混淆（cmf0.c3b5bm90zq.patch.C1~C15）；②以系统级通用名称 "System Android" 同时作为应用名与服务名，冒充系统组件；③无障碍服务不声明 label/description，使系统设置页无法展示真实用途；④授权成功后调
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`LURE_DISMISS_SYSTEM_WARNING`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：极其重要的极简基线样本：去除所有花哨 UI 伪装后仍能借系统名 `System Android` + 无限重跳得手，直接验证 `HSDR` 周期重跳行为监测的不可替代性。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_translucent_onresume_relaunch_loop`, `fake_system_android_component_lure`
- **对抗规避手法（`evasion_techniques`）**：`hardcoded_gp_11111_control_flag`, `obfuscated_c1_c15_component_classes`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 586,436 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8cc9ceaefc3a9aac5b1e1a7e482e92ba67d3dfc37fea6709e2c176a87a9adc61` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__8cc9ceaefc.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 586,436 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 586,436 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
