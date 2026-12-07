---
title: "[sample] Banker_WhatsWhereAntiUninstall_1349c3c6（真机UTG：三名错配假WhatsApp定位器+自点开关自授权+连按BACK拦截卸载）"
category: 高危权限诱导
platform: Android
family: Banker
sha256: 1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7
first_seen: 2018
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Banker__1349c3c612.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__1349c3c612"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Banker]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Banker_WhatsWhereAntiUninstall_1349c3c6（真机UTG：三名错配假WhatsApp定位器+自点开关自授权+连按BACK拦截卸载）

> **一句话核心结论**：真机 UTG 实测巴西银行木马（`service.webview.webkisz`），以“实时追踪任意 WhatsApp 号码”为社工诱饵且对外错配三个不同名称（`WhatsWhere`/`WhatsRastreio`/`WhatsLocaliza`），冷启动弹双 Toast 直跳无障碍页，获权后自动连按最近任务关闭设置、自点悬浮窗开关，并遇卸载器连按 BACK 强阻撤权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7` |
| 威胁家族 / 平台 / 年份 | **Banker** / Android / `2018` |
| 包名 / 桌面显示名 | `service.webview.webkisz` / `WhatsWhere - Ache Já!` |
| 宣称伪装品牌 | WhatsApp 实时号码定位追踪器（Toast 中自称 WhatsRastreio / WhatsLocaliza，与桌面名 WhatsWhere 不一致） |
| 系统无障碍列表服务名 | `Serviço WhatsWhere - Ache Já!` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵]] |
| 本地 APK 实体路径 | [Banker__1349c3c612.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__1349c3c612.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__1349c3c612.apk`, `1,414,652` 字节) |
| 本地真机 UTG 实测目录 | [Banker__1349c3c612](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Banker__1349c3c612) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__1349c3c612`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：该应用在冷启动 onCreate 中检测无障碍未启用后仅弹两个 Toast 就立刻跳系统无障碍设置页，无说明页、无取消，服务开启后自动连按最近任务关掉设置页、在悬浮窗/设置页自点开关自授权，并对卸载器与卸载提示连按 BACK 阻止撤权，同时用『追踪任意 WhatsApp 号码』的虚假定位器人设掩盖银行木马行为。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：同一应用对外使用三个不同产品名（app_name=WhatsWhere - Ache Já!、Toast=WhatsRastreio、Toast=WhatsLocaliza），并声明 PACKAGE_USAGE_STATS/CAN_REQUEST_TOUCH_EXPLORATION_MODE/CAN_REQUEST_ENHANCED_WEB_ACCESSIBILITY 等非常规权限；无障碍说明
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`LURE_UTILITY_CLEANER_DISGUISE`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：完整演示“获权后立即利用无障碍反向自授权与锁死卸载入口”的链式失控风险，凸显必须在首次无障碍授权前完成前置阻断。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_anti_uninstall`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_whatsapp_number_tracker_lure`, `double_toast_silent_settings_jump`, `auto_recents_close_and_self_grant_switches`, `back_key_spam_anti_uninstall`
- **对抗规避手法（`evasion_techniques`）**：`triple_mismatched_product_names`, `touch_exploration_and_usage_stats_stacking`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,088,724 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__1349c3c612.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,088,724 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,088,724 字节），packer_hits 为空，AndroidManifest 声明 16 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, RECEIVE_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
