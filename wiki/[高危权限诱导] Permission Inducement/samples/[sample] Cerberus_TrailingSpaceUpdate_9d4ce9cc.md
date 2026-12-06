---
title: "[sample] Cerberus_TrailingSpaceUpdate_9d4ce9cc（真机UTG：桌面名末尾隐藏空格Android System Update +意大利语系统更新无障碍）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: 9d4ce9cce72ec64761014aecbf1076041a8d790771fa8f8899bd3e2b2758281d
first_seen: 2020
parent_event: "[[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__9d4ce9cce7.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__9d4ce9cce7"
attack_surface: ["android_accessibility", "android_overlay", "android_stage1_dropper"]
coercion_mechanisms: ["fake_android_system_update_lure", "no_skip_cold_start_block"]
evasion_techniques: ["trailing_space_app_label", "missing_a11y_description", "dictionary_word_resource_obfuscation", "encrypted_dynamic_payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Cerberus]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Cerberus_TrailingSpaceUpdate_9d4ce9cc（真机UTG：桌面名末尾隐藏空格Android System Update +意大利语系统更新无障碍）

> **一句话核心结论**：真机 UTG 实测 Cerberus 样本（`tail.curious.matrix`），桌面名采用末尾带尾随空格的 `'Android System Update '`、无障碍服务名用本地化意大利语 `Aggiornamento del sistema` 且零描述，并全部改用无关英文词（`label_meat`/`label_dress`）混淆资源键名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9d4ce9cce72ec64761014aecbf1076041a8d790771fa8f8899bd3e2b2758281d` |
| 威胁家族 / 平台 / 年份 | **Cerberus** / Android / `2020` |
| 包名 / 桌面显示名 | `tail.curious.matrix` / `Android System Update` |
| 宣称伪装品牌 | Android 系统更新 / Aggiornamento del sistema（伪造系统更新组件） |
| 系统无障碍列表服务名 | `Aggiornamento del sistema` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]] |
| 本地 APK 实体路径 | [Cerberus__9d4ce9cce7.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__9d4ce9cce7.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__9d4ce9cce7.apk`, `1,028,507` 字节) |
| 本地真机 UTG 实测目录 | [Cerberus__9d4ce9cce7](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Cerberus__9d4ce9cce7) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Cerberus__9d4ce9cce7`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“Android System Update ”（尾随空格）为桌面名、意大利语“Aggiornamento del sistema”为无障碍服务标签，静默声明可读取全屏窗口内容且无任何用途说明的无障碍服务，实际引导页面与文案藏于加密载荷动态加载阶段，静态不可见。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：桌面名与无障碍服务标签均冒充系统更新，且桌面名末尾带尾随空格以在启动器/列表中挤出或错位显示；无障碍服务未设置 android:description（系统无障碍列表内零说明）；全部组件类名 venue.join.prepare.* 与资源键名 label_meat/label_dress/label_guide/label_success 等为无意义随机串，配合 dexlib 2.x 重打包
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：双语错配伪装（英文桌面名 + 意大利语无障碍名）叠加尾随空白字符，直接对抗精确字符串匹配规则。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_android_system_update_lure`, `no_skip_cold_start_block`
- **对抗规避手法（`evasion_techniques`）**：`trailing_space_app_label`, `missing_a11y_description`, `dictionary_word_resource_obfuscation`, `encrypted_dynamic_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
