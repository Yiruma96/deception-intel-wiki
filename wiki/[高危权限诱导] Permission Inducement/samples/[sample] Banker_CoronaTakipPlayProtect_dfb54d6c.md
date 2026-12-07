---
title: "[sample] Banker_CoronaTakipPlayProtect_dfb54d6c（真机UTG：疫情诱饵+无障碍冒称应用激活批准+4步教唆关闭Play Protect）"
category: 高危权限诱导
platform: Android
family: Banker
sha256: dfb54d6c468271c73865d45e54b9dd942a18e716d608cf9233f1122cf79bab8c
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Banker__dfb54d6c46.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__dfb54d6c46"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Banker]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Banker_CoronaTakipPlayProtect_dfb54d6c（真机UTG：疫情诱饵+无障碍冒称应用激活批准+4步教唆关闭Play Protect）

> **一句话核心结论**：真机 UTG 实测土耳其疫情主题木马 `CORONA TAKIP`，全部说辞托管于远端 WebView，由无界面 `ActivityAccessibility` 直跳系统无障碍页诱开伪称 `UYGULAMA AKTIFLESTIRME ONAYI`（应用激活批准）的服务，并内置专职 `ActivityPlayProtect` 分 4 步教唆关闭 Google Play 保护。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `dfb54d6c468271c73865d45e54b9dd942a18e716d608cf9233f1122cf79bab8c` |
| 威胁家族 / 平台 / 年份 | **Banker** / Android / `2020` |
| 包名 / 桌面显示名 | `com.turenak.ch` / `CORONA TAKIP` |
| 宣称伪装品牌 | 疫情追踪/防疫类应用（CORONA TAKIP，土耳其语「新冠追踪」），并在无障碍列表伪装为系统级「应用激活批准」项 |
| 系统无障碍列表服务名 | `UYGULAMA AKTIFLESTIRME ONAYI` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 假冒新冠追踪应用CORONA TAKIP以应用激活批准伪装无障碍并四步教唆关闭Play Protect]] |
| 本地 APK 实体路径 | [Banker__dfb54d6c46.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__dfb54d6c46.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__dfb54d6c46.apk`, `387,304` 字节) |
| 本地真机 UTG 实测目录 | [Banker__dfb54d6c46](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Banker__dfb54d6c46) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__dfb54d6c46`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以远端 WebView 页面承载全部说辞，随后由无界面的 ActivityAccessibility 一句话直接 startActivity(ACTION_ACCESSIBILITY_SETTINGS)，把用户丢到系统无障碍列表去手动勾选一个伪装成「UYGULAMA AKTIFLESTIRME ONAYI（应用激活批准）」且无用途说明的服务，并另设 ActivityPlayProtect 分 4 步诱导关闭 Google Play 保护。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：服务名使用系统审批式土耳其语文案且无 android:description，系统无障碍列表中无任何用途说明；serviceconfig.xml 的 settingsActivity 指向不存在的 com.example.android.Activity.MainActivity（跨包名伪造配置页）；MainActivity 启动后 setComponentEnabledSetting 自禁用
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_DISMISS_SYSTEM_WARNING`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：专门拆分“诱开无障碍”与“4 步拆盾关闭 Play Protect”双独立向导 Activity，清晰展示黑产如何系统化削弱端侧原生安全基线。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_remote_guide`, `android_play_protect_disable`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`covid_tracker_social_engineering_lure`, `system_approval_style_a11y_label`, `four_step_disable_play_protect_activity`
- **对抗规避手法（`evasion_techniques`）**：`remote_webview_lure_hosting`, `headless_direct_settings_jump`, `missing_a11y_description`, `fake_cross_package_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 369,920 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = dfb54d6c468271c73865d45e54b9dd942a18e716d608cf9233f1122cf79bab8c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Banker__dfb54d6c46.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 369,920 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 369,920 字节），packer_hits 为空，AndroidManifest 声明 26 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
