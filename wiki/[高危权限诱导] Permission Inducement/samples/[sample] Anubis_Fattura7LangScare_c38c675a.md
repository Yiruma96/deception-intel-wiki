---
title: "[sample] Anubis_Fattura7LangScare_c38c675a（真机UTG：假发票Fattura冷启动自藏图标+1秒循环+7语系统故障与伪Play Protect弹窗）"
category: 高危权限诱导
platform: Android
family: Anubis
sha256: c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__c38c675a43.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__c38c675a43"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Anubis]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Anubis_Fattura7LangScare_c38c675a（真机UTG：假发票Fattura冷启动自藏图标+1秒循环+7语系统故障与伪Play Protect弹窗）

> **一句话核心结论**：真机 UTG 实测意大利发票主题 Anubis 样本（`Fattura`），无任何业务界面、冷启动即自藏图标并借后台 `IntentService` 以 1 秒死循环配合 7 国语言系统故障恐吓弹窗、假 `Google Play Protect` 通知与空白 `excludeFromRecents` 跳板强逼开启冒名为 `Android Security` 的无障碍服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70` |
| 威胁家族 / 平台 / 年份 | **Anubis** / Android / `2020` |
| 包名 / 桌面显示名 | `wocwvy.czyxoxmbauu.slsa` / `Fattura` |
| 宣称伪装品牌 | 冒充系统安全组件「Android Security」，并伪造「Google Play Protect」官方弹窗与「Google 更新 Google Play 服务」通知 |
| 系统无障碍列表服务名 | `Android Security` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层]] |
| 本地 APK 实体路径 | [Anubis__c38c675a43.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__c38c675a43.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__c38c675a43.apk`, `575,236` 字节) |
| 本地真机 UTG 实测目录 | [Anubis__c38c675a43](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__c38c675a43) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__c38c675a43`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用无任何业务界面，冷启动即禁用自身图标并启动后台 IntentService 以 1 秒周期无限循环拉起无界面 Activity 直跳系统无障碍设置页，配合伪造的「Android Security」服务名、7 语系统故障恐吓弹窗与伪 Google Play Protect 弹窗，全程不可取消地迫使开启可读取全部窗口内容的无障碍权限。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 为空（系统列表中不显示任何用途说明）；多个跳转 Activity 的 android:label 为空字符串且共用 @drawable/im 图标；fymeshs 声明 excludeFromRecents 且无布局，跳转瞬间不可追溯；启动入口 myvbo 首次运行后立即 setComponentEnabledSetting(...,2,1)
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：集“多语言系统故障恐吓 + 伪 Google Play Protect + 1 秒后台循环 + 自藏图标”于一体，是跨语种系统恐吓范式的标准基准样本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_remote_guide`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_hide_icon_1s_intentservice_loop`, `7_language_system_error_scare_dialog`, `fake_google_play_protect_and_play_services_notif`
- **对抗规避手法（`evasion_techniques`）**：`exclude_from_recents_headless_jump_activities`, `empty_activity_labels`, `android_security_a11y_impersonation`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 278,312 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = c38c675a4342052a18e969e839cce797fef842b9d53032882966a3731ced0a70` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__c38c675a43.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 278,312 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 278,312 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
