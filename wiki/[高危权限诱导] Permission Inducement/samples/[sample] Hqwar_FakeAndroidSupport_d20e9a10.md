---
title: "[sample] Hqwar_FakeAndroidSupport_d20e9a10（真机UTG：伪装土耳其系统服务更新+藏身仿冒android.support命名空间反射装配）"
category: 高危权限诱导
platform: Android
family: Hqwar
sha256: d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03
first_seen: 2019
parent_event: "[[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hqwar__d20e9a10e3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__d20e9a10e3"
attack_surface: ["android_accessibility", "android_overlay", "android_sms_interception", "android_usage_stats"]
coercion_mechanisms: ["fake_turkish_service_update_lure", "cold_start_block_and_settings_overlay"]
evasion_techniques: ["fake_android_support_namespace_hiding", "missing_a11y_description", "reflection_dynamic_assembly", "residual_template_settings_activity"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Hqwar]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Hqwar_FakeAndroidSupport_d20e9a10（真机UTG：伪装土耳其系统服务更新+藏身仿冒android.support命名空间反射装配）

> **一句话核心结论**：真机 UTG 实测 Hqwar 样本，桌面与无障碍同名伪装土耳其语 `Servis Güncellemesi`（系统服务更新）且省略描述，将真实反射引导代码隐藏于仿冒官方支持库的 `android.support` 命名空间，叠加短信拦截、悬浮窗与用量统计权限。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03` |
| 威胁家族 / 平台 / 年份 | **Hqwar** / Android / `2019` |
| 包名 / 桌面显示名 | `com.wdgrlnjoufx.qdlijknlopte` / `Servis Güncellemesi` |
| 宣称伪装品牌 | 伪装为土耳其语『系统服务更新』（Servis Güncellemesi），无真实品牌归属 |
| 系统无障碍列表服务名 | `Servis Güncellemesi` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]] |
| 本地 APK 实体路径 | [Hqwar__d20e9a10e3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__d20e9a10e3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hqwar__d20e9a10e3.apk`, `611,691` 字节) |
| 本地真机 UTG 实测目录 | [Hqwar__d20e9a10e3](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__d20e9a10e3) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__d20e9a10e3`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以与桌面同名的土耳其语『Servis Güncellemesi』注册无任何 description 的窗口内容读取无障碍服务，真实引导逻辑藏于仿冒 android.support 命名空间的混淆类并经反射装配，配合短信拦截、悬浮窗与用量统计权限形成木马能力面。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 与桌面 label 完全同名同图标，用户在系统无障碍列表无法区分；无障碍配置无 android:description/ android:summary，隐藏能力说明；settingsActivity 残留外部示例模板类 com.example.root.myapplication.MainActivity；无障碍配置的 accessibilityFlags 显式开启 
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：揭露黑产把恶意引导类藏入 `android.support.*` 白名单命名空间以逃避静态包前缀过滤的典型规避技巧。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_sms_interception`, `android_usage_stats`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_turkish_service_update_lure`, `cold_start_block_and_settings_overlay`
- **对抗规避手法（`evasion_techniques`）**：`fake_android_support_namespace_hiding`, `missing_a11y_description`, `reflection_dynamic_assembly`, `residual_template_settings_activity`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
