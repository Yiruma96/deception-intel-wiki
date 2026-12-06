---
title: "[sample] SpyNote_SecurityCheckerEventAll_56514c25（真机UTG：假安全工具Security Checker零说明死循环+eventTypes=-1全量窃屏）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: 56514c259079e72b2e86d81bec3a73be404f480f8cc679c5cf4624c1dfab01e8
first_seen: 2020
parent_event: "[[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__56514c2590.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__56514c2590"
attack_surface: ["android_accessibility", "android_full_device_rat"]
coercion_mechanisms: ["fake_security_checker_lure", "zero_ui_translucent_onresume_relaunch_loop"]
evasion_techniques: ["single_word_security_a11y_label", "missing_a11y_description", "exclude_from_recents_translucent_launcher", "runtime_eventtypes_minus_1"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, SpyNote]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] SpyNote_SecurityCheckerEventAll_56514c25（真机UTG：假安全工具Security Checker零说明死循环+eventTypes=-1全量窃屏）

> **一句话核心结论**：真机 UTG 实测 SpyNote 样本（`cmf0.c3b5bm90zq.patch`，桌面 `Security Checker`，服务名仅一词 `Security`），无任何引导说明即借透明无界面入口在 `onResume` 死循环强拉无障碍设置页，获权后动态设置 `eventTypes=-1` 全量监听并窃取所有前台屏幕内容。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `56514c259079e72b2e86d81bec3a73be404f480f8cc679c5cf4624c1dfab01e8` |
| 威胁家族 / 平台 / 年份 | **SpyNote** / Android / `2020` |
| 包名 / 桌面显示名 | `cmf0.c3b5bm90zq.patch` / `Security Checker` |
| 宣称伪装品牌 | 伪装为通用安全检测/安全检查工具（Security Checker），实际为 SpyNote 家族远控木马 |
| 系统无障碍列表服务名 | `Security` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 本地 APK 实体路径 | [SpyNote__56514c2590.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__56514c2590.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyNote__56514c2590.apk`, `821,918` 字节) |
| 本地真机 UTG 实测目录 | [SpyNote__56514c2590](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/SpyNote__56514c2590) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\SpyNote__56514c2590`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成“Security Checker”安全工具的样本在冷启动时不做任何说明，直接跳转系统无障碍设置页，并借助 onResume 无限重跳逼用户授权，获权后以 eventTypes=-1 监听全部事件窃取前台应用界面内容。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未配置 android:description，系统无障碍列表中零功能说明；服务标签仅为一个词 Security，与包名 cmf0.c3b5bm90zq.patch 无任何关联；LAUNCHER Activity 设置 excludeFromRecents=true 且使用 Theme.Translucent.NoTitleBar，尽量不留下可见痕迹；功能开关以硬编码字符串 gp="
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：服务名高度浓缩为单个泛系统词 `Security` 且零描述，诱导普通用户在无障碍列表中误认为系统自带安全模块。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_security_checker_lure`, `zero_ui_translucent_onresume_relaunch_loop`
- **对抗规避手法（`evasion_techniques`）**：`single_word_security_a11y_label`, `missing_a11y_description`, `exclude_from_recents_translucent_launcher`, `runtime_eventtypes_minus_1`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
