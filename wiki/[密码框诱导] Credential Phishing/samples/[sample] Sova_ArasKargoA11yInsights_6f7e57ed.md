---
title: "[sample] Sova_ArasKargoA11yInsights_6f7e57ed（真机UTG：假土耳其快递Aras Kargo盗用微软Accessibility Insights开源说明洗白无障碍）"
category: 密码框诱导
platform: Android
family: Sova
sha256: 6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4
first_seen: 2023
parent_event: "[[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__6f7e57ed72.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72"
attack_surface: ["android_accessibility", "android_overlay", "android_cookie_and_credential_theft"]
coercion_mechanisms: ["fake_courier_app_lure", "fake_system_check_dialog", "three_step_update_accesses_coaching", "overlay_stacked_on_settings"]
evasion_techniques: ["plagiarized_microsoft_accessibility_insights_desc", "same_name_app_and_a11y_service", "dexclassloader_encrypted_payload"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Sova]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Sova_ArasKargoA11yInsights_6f7e57ed（真机UTG：假土耳其快递Aras Kargo盗用微软Accessibility Insights开源说明洗白无障碍）

> **一句话核心结论**：真机 UTG 实测 Sova 样本，冒用土耳其快递品牌 `Aras Kargo`，空壳 Launcher 经 `DexClassLoader` 解密后先弹假系统检查框再三步教学逼开无障碍，尤为狡猾的是直接盗用微软开源工具 `Accessibility Insights` 文案充当 `android:description` 洗白权限用途。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4` |
| 威胁家族 / 平台 / 年份 | **Sova** / Android / `2023` |
| 包名 / 桌面显示名 | `com.armed.little` / `Aras Kargo` |
| 宣称伪装品牌 | Aras Kargo（土耳其真实快递物流品牌，被冒用） |
| 系统无障碍列表服务名 | `Aras Kargo` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |
| 本地 APK 实体路径 | [Sova__6f7e57ed72.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__6f7e57ed72.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__6f7e57ed72.apk`, `5,171,410` 字节) |
| 本地真机 UTG 实测目录 | [Sova__6f7e57ed72](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__6f7e57ed72) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成土耳其快递品牌 Aras Kargo 的 Sova 家族样本，用空壳全屏 Launcher 冷启动后由 DexClassLoader 加载加密载荷，先弹伪造系统检查框再以‘Update app accesses’三步教学把用户引导进无障碍设置，并在设置页叠加悬浮指引索权，无障碍服务在系统列表中被直接命名为 Aras Kargo。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:label 直接使用 @string/app_name（Aras Kargo），使系统无障碍列表项与应用图标同名，用户无法区分是在给第三方木马授权；android:description 借用开源 Accessibility Insights 文案洗白为‘扫描无障碍问题’；引导标题伪装成系统更新 Update app accesses、进度框伪装成 Checking
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：证明黑产已开始抄袭主流良性无障碍工具的合规描述文案对抗基于描述文本的浅层分类器，必须由 `SG`（快递身份 vs 开发者无障碍扫描说明的语义错配）+ `3B-Agent` 语义一致性校验识破。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_cookie_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_courier_app_lure`, `fake_system_check_dialog`, `three_step_update_accesses_coaching`, `overlay_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`plagiarized_microsoft_accessibility_insights_desc`, `same_name_app_and_a11y_service`, `dexclassloader_encrypted_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
