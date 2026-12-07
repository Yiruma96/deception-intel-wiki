---
title: "[sample] SpyNote_OfficeSuiteHeadless_468ad8a7（真机UTG：冒充OfficeSuite办公套件+无meta-data透明无界面无限重跳+自藏图标）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 468ad8a78ff8a97d47e3bb9a9cbf5adc10ceb3d1715684b2533ac82e550cb5bf
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__468ad8a78f.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__468ad8a78f"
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
# [sample] SpyNote_OfficeSuiteHeadless_468ad8a7（真机UTG：冒充OfficeSuite办公套件+无meta-data透明无界面无限重跳+自藏图标）

> **一句话核心结论**：真机 UTG 实测 SpyNote 样本（`com.android.tester`），冒充知名办公套件 `OfficeSuite`，以 `Theme.Translucent.NoTitleBar + excludeFromRecents` 实现“点开无界面”直接把用户丢进系统无障碍页并死循环重跳，连 `accessibilityservice` meta-data 与描述都刻意省略，获权后自藏图标投放二阶段。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `468ad8a78ff8a97d47e3bb9a9cbf5adc10ceb3d1715684b2533ac82e550cb5bf` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2020` |
| 包名 / 桌面显示名 | `com.android.tester` / `OfficeSuite` |
| 宣称伪装品牌 | OfficeSuite（伪冒办公文档套件品牌，实际为 SpyNote 系远控） |
| 系统无障碍列表服务名 | `OfficeSuite（C1 未声明 android:label，回落为应用名 @string/s）` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__468ad8a78f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__468ad8a78f.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__468ad8a78f.apk`, `790,696` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__468ad8a78f](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__468ad8a78f) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__468ad8a78f`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：该样本用半透明无界面 Launcher Activity 在冷启动与每次 onResume 时静默直跳系统无障碍设置页，无任何说明文字与取消入口，未开启即无限重跳，开启后自禁用桌面图标并继续投放二阶段载荷
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务无 android:description、无 accessibilityservice meta-data，系统列表只剩品牌名而不显示监控能力；入口 Activity 使用 Theme.Translucent.NoTitleBar + excludeFromRecents 实现'点开无界面'；获权后 setComponentEnabledSetting(C7, DISABLED) 
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：说明无障碍服务即便缺失 XML meta-data，也可在运行期通过 `setServiceInfo()` 动态拉满监听能力，静态不能因缺少 XML 配置而漏判。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`zero_ui_translucent_onresume_relaunch_loop`, `post_grant_self_hide_icon`
- **对抗规避手法（`evasion_techniques`）**：`fake_officesuite_brand_impersonation`, `missing_a11y_metadata_and_description`, `exclude_from_recents_translucent_launcher`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 586,252 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 468ad8a78ff8a97d47e3bb9a9cbf5adc10ceb3d1715684b2533ac82e550cb5bf` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__468ad8a78f.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 586,252 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 586,252 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
