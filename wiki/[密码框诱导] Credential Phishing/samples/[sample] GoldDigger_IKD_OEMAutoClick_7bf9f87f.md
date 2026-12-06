---
title: "[sample] GoldDigger_IKD_OEMAutoClick_7bf9f87f（2025真机UTG池02：印尼电子身份证IKD三段激活链+硬编码OEM设置页控件ID自动点确）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: 7bf9f87f01106f544b17c60d9356746917aeb69387a3c03e2bed55a9c485cd4d
first_seen: 2025
parent_event: "[[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__7bf9f87f01.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__7bf9f87f01"
attack_surface: ["android_accessibility", "android_overlay", "android_fake_settings_screen", "android_banking_overlay_phish"]
coercion_mechanisms: ["fake_indonesia_digital_id_ikd_lure", "three_stage_activation_check_wait_chain", "oem_widget_id_auto_click_confirm"]
evasion_techniques: ["32char_hex_obfuscated_class_packages", "multi_alias_camouflage", "encrypted_stage2_shell", "anti_sandbox_no_utg_trigger"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] GoldDigger_IKD_OEMAutoClick_7bf9f87f（2025真机UTG池02：印尼电子身份证IKD三段激活链+硬编码OEM设置页控件ID自动点确）

> **一句话核心结论**：2025 年 GoldDigger 印尼政务电子身份证样本（`Identitas Kependudukan Digital`，引导文案又称 `ssoconnect 安全系统`），通过 `ActivationActivity → CheckPermissionActivity → WaitCheckActivity` 三段链条步步紧逼开启 `FocusService`，并内置多厂商系统设置页控件 ID 实现自动点击确认。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `7bf9f87f01106f544b17c60d9356746917aeb69387a3c03e2bed55a9c485cd4d` |
| 威胁家族 / 平台 / 年份 | **GoldDigger** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.yqpmd.duxkj.kezuz.pxq` / `Identitas Kependudukan Digital` |
| 宣称伪装品牌 | 印尼政府官方电子身份证应用 Identitas Kependudukan Digital（另在引导文案中自称“ssoconnect 安全系统”） |
| 系统无障碍列表服务名 | `Identitas Kependudukan Digital` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 本地 APK 实体路径 | [GoldDigger__7bf9f87f01.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__7bf9f87f01.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__7bf9f87f01.apk`, `16,531,153` 字节) |
| 本地真机 UTG 实测目录 | [GoldDigger__7bf9f87f01](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__7bf9f87f01) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__7bf9f87f01`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以印尼电子身份证应用「Identitas Kependudukan Digital」为名、实际为 com.yqpmd.duxkj.kezuz.pxq 的加密壳样本，通过 ActivationActivity→CheckPermissionActivity→WaitCheckActivity 激活校验链引导用户跳转系统无障碍设置开启 FocusService，并内置 OEM 设置页控件 ID 用于自动点击确认。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.yqpmd.duxkj.kezuz.pxq 与显示名无关；真实业务类名与包名整体为 32 位十六进制随机串（cc77874c9e1d94b9e8e054c66ff383450.c55d9ec01b8784b91a95a7ca1a8cff4d5.c903d816578cf439da6f32d7171aa2271）；多个 activity-alias（AliasA
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_FAKE_SETTINGS_SCREEN`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：业务类名与包名全量替换为 32 位十六进制哈希串，配合定制 ROM 控件 ID 自动点击列表，印证黑产对国产与海外主流手机设置页布局的深度适配。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_fake_settings_screen`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_indonesia_digital_id_ikd_lure`, `three_stage_activation_check_wait_chain`, `oem_widget_id_auto_click_confirm`
- **对抗规避手法（`evasion_techniques`）**：`32char_hex_obfuscated_class_packages`, `multi_alias_camouflage`, `encrypted_stage2_shell`, `anti_sandbox_no_utg_trigger`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
