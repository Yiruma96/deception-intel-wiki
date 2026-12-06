---
title: "[sample] TeaBot_PDFAISixBlankActivities_2211e5b7（真机UTG池02：假PDF AI文字识别器6个业务Activity与无障碍服务全置空标签+反射注入DEX）"
category: 高危权限诱导
platform: Android
family: TeaBot
sha256: 2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25
first_seen: 2022
parent_event: "[[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__2211e5b751.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TeaBot__2211e5b751"
attack_surface: ["android_accessibility", "android_stage1_dropper"]
coercion_mechanisms: ["fake_pdf_ai_ocr_utility_lure"]
evasion_techniques: ["six_empty_label_activities_and_blank_a11y_service", "missing_a11y_description", "encrypted_stage2_dex_reflection"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, TeaBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] TeaBot_PDFAISixBlankActivities_2211e5b7（真机UTG池02：假PDF AI文字识别器6个业务Activity与无障碍服务全置空标签+反射注入DEX）

> **一句话核心结论**：Pool-02 实测 **TeaBot** 商店工具壳样本（`PDF AI: TEXT RECOGNISER`），将无障碍服务及全部 6 个业务 Activity 的 `android:label` 统统置为空字符串且省略 `android:description`，启动即经 `com.hboso.flixxi` 壳类反射注入加密二阶段 DEX。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `2211e5b751634ef3681bff599b25d57f47f1593bc27aeb83273ee63a64d62e25` |
| 威胁家族 / 平台 / 年份 | **TeaBot** / Android / `2022` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.sdfabfnf.efpkfohw` / `PDF AI: TEXT RECOGNISER` |
| 宣称伪装品牌 | PDF AI 文字识别工具（真实性质为 TeaBot 家族短信/无障碍远控木马） |
| 系统无障碍列表服务名 | `无（服务未声明 android:label，系统无障碍列表显示为空或包名 com.sdfabfnf.efpkfohw）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |
| 本地 APK 实体路径 | [TeaBot__2211e5b751.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TeaBot__2211e5b751.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TeaBot__2211e5b751.apk`, `4,791,775` 字节) |
| 本地真机 UTG 实测目录 | [TeaBot__2211e5b751](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TeaBot__2211e5b751) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TeaBot__2211e5b751`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以“PDF AI: TEXT RECOGNISER”为外壳、启动即反射注入加密二阶段 DEX 的 TeaBot 加载器，无障碍服务声明存在但实现全藏于载荷内，系统列表中以无标签无说明的空名称服务静默呈现。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：服务与全部 6 个业务 Activity 的 android:label 均为空字符串，与桌面名 PDF AI: TEXT RECOGNISER 割裂；无障碍配置 XML 无 android:description，用户无法在授权页看到用途说明；二阶段 DEX 加密隐藏 + 壳类 com.hboso.flixxi.b#a 单字节异或混淆字符串；无 activity-alia
- **命中自动化行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：“全套业务 Activity 与无障碍服务批量空标签”是 TeaBot/Anatsa 家族高度稳定的静态结构指纹。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_pdf_ai_ocr_utility_lure`
- **对抗规避手法（`evasion_techniques`）**：`six_empty_label_activities_and_blank_a11y_service`, `missing_a11y_description`, `encrypted_stage2_dex_reflection`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
