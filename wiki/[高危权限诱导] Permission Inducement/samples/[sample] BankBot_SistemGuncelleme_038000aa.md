---
title: "[sample] BankBot_SistemGuncelleme_038000aa（2024真机UTG：土耳其语系统更新同名无障碍+加密Repack载荷压栈引导）"
category: 高危权限诱导
platform: Android
family: BankBot
sha256: 038000aa704b98f988e032d47a151524d4bbf47a63a0129d3f984711d5497e0e
first_seen: 2024
parent_event: "[[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__038000aa70.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__038000aa70"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_turkish_system_update_lure", "cold_start_block_and_settings_overlay"]
evasion_techniques: ["same_name_app_and_a11y_service", "missing_a11y_description", "encrypted_repack_stage2", "residual_template_settings_activity"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, BankBot]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] BankBot_SistemGuncelleme_038000aa（2024真机UTG：土耳其语系统更新同名无障碍+加密Repack载荷压栈引导）

> **一句话核心结论**：2024 年真机 UTG 实测土耳其语 BankBot 样本，应用名与无障碍服务名双双冒充 `Sistem Güncelleştirmesi`（系统更新）且零 `description`，核心引导与设置页压栈遮罩全封存于加密 repack 二阶段，静态同样残留黑产 `com.example.root.myapplication` 模板痕迹。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `038000aa704b98f988e032d47a151524d4bbf47a63a0129d3f984711d5497e0e` |
| 威胁家族 / 平台 / 年份 | **BankBot** / Android / `2024` |
| 包名 / 桌面显示名 | `com.jiuloisetp.muvhbmbajhun` / `Sistem Güncelleştirmesi` |
| 宣称伪装品牌 | Android 系统更新（伪造的“系统更新”组件） |
| 系统无障碍列表服务名 | `Sistem Güncelleştirmesi` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |
| 本地 APK 实体路径 | [BankBot__038000aa70.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__038000aa70.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__038000aa70.apk`, `5,544,315` 字节) |
| 本地真机 UTG 实测目录 | [BankBot__038000aa70](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BankBot__038000aa70) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__038000aa70`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“Sistem Güncelleştirmesi（系统更新）”同时伪装应用名与无障碍服务名，真正把用户骗进无障碍设置的代码藏在加密 repack 载荷中，静态仅见同名伪装与零说明文字的 BIND_ACCESSIBILITY_SERVICE 声明。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：应用 label 与无障碍服务 label 完全同名“系统更新”，制造系统组件错觉；无障碍服务未配置 android:description（系统列表项无任何用途说明）；settingsActivity 指向本应用不存在的模板类 com.example.root.myapplication.MainActivity 以伪造配置完整；十余个 kmomlakuour.* 马甲 Activity 使
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：与同池 Anubis/Hqwar/Svpeng 共享完全一致的 `com.example.root.myapplication` 残留 `settingsActivity` 指纹，揭示跨家族暗网打包器复用规律。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_turkish_system_update_lure`, `cold_start_block_and_settings_overlay`
- **对抗规避手法（`evasion_techniques`）**：`same_name_app_and_a11y_service`, `missing_a11y_description`, `encrypted_repack_stage2`, `residual_template_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
