---
title: "[sample] SpyNote_BlockchainFakeSettings_118f0bba（2026真机UTG：假Blockchain 1秒轮询+全屏通知强拉高仿无障碍设置页+省略号描述）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 118f0bba26f3fd4f1c535ba9117ec80eda9945e6a7fe8af7511178ac60a77170
first_seen: 2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\SpyNote__118f0bba26.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__118f0bba26"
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
# [sample] SpyNote_BlockchainFakeSettings_118f0bba（2026真机UTG：假Blockchain 1秒轮询+全屏通知强拉高仿无障碍设置页+省略号描述）

> **一句话核心结论**：2026 年真机 UTG 实测 SpyNote/Craxs 样本（`Blockchain`），后台 1 秒轮询 + 全屏通知死循环拉起高仿系统无障碍设置页（配伪开关与伪返回箭头），将多数 Activity 标签置为单空格、无障碍描述仅填 `'...'`，页面内任意点击均直跳目标无障碍组件开关。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `118f0bba26f3fd4f1c535ba9117ec80eda9945e6a7fe8af7511178ac60a77170` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2026` |
| 包名 / 桌面显示名 | `com.corporate.finished` / `Blockchain` |
| 宣称伪装品牌 | Blockchain（加密货币/Binance 品牌，文案为 Binance 原文批量替换所得） |
| 系统无障碍列表服务名 | `Blockchain（复用 @string/trademarks59，与桌面名一致，无独立无障碍语义标签）` |
| 静态可见性 / 来源池 | `clear` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__118f0bba26.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__118f0bba26.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__118f0bba26.apk`, `4,640,213` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__118f0bba26](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__118f0bba26) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__118f0bba26`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：SpyNote/Craxs 系远控伪装成 'Blockchain' 应用，用后台 1 秒轮询 + 全屏通知死循环拉起一个高仿系统无障碍设置页（空白 label、description 仅 '...'），以'解锁高级功能'话术三步教学并配伪开关/伪返回箭头，无取消路径，任意控件点击均跳转 ACTION_ACCESSIBILITY_SETTINGS 并带上目标组件名。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 引导 Activity 与多数辅助 Activity 的 android:label 设为单个空格，Recent/标题栏无名称；2) 无障碍服务 android:description=@string/Descrip 实际值仅为 '...'，刻意使系统无障碍列表无法呈现真实用途；3) 布局中 @id/asdasd 的 TextView 文本为 16 个连续空格，用空白挤出/挤压真实警告与
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_FAKE_SETTINGS_SCREEN`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：文案明显由 Binance 模板批量替换生成，配合 1 秒高频全屏通知强抢前台，属于极强胁迫型 2026 在野远控标准样本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_fake_settings_screen`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`1s_background_and_fullscreen_notif_relaunch`, `fake_accessibility_settings_with_dummy_switch`, `unlock_premium_feature_lure`, `any_click_jumps_to_target_a11y_component`
- **对抗规避手法（`evasion_techniques`）**：`single_space_activity_labels`, `ellipsis_only_a11y_description`, `binance_bulk_replaced_blockchain_strings`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,362,532 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 118f0bba26f3fd4f1c535ba9117ec80eda9945e6a7fe8af7511178ac60a77170` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__118f0bba26.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,362,532 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,362,532 字节），packer_hits 为空，AndroidManifest 声明 32 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, READ_CONTACTS, READ_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
