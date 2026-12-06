---
title: "[sample] Ermac_HookAPP_AutoClickGrant_d2b5dd74（2024真机UTG：远端Base64 HTML压栈+3秒死循环+授权瞬间自点开关+伪造isAccessibilityTool）"
category: 高危权限诱导
platform: Android
family: Ermac
sha256: d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e
first_seen: 2024
parent_event: "[[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__d2b5dd74b5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d2b5dd74b5"
attack_surface: ["android_accessibility", "android_overlay", "android_webview_remote_guide"]
coercion_mechanisms: ["cold_start_direct_settings_launch", "remote_base64_html_overlay_on_settings", "3s_refusal_relaunch_loop", "auto_click_switch_on_grant"]
evasion_techniques: ["forged_is_accessibility_tool_true", "ten_brand_dynamic_icon_aliases", "misleading_turn_off_then_on_description"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Ermac]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Ermac_HookAPP_AutoClickGrant_d2b5dd74（2024真机UTG：远端Base64 HTML压栈+3秒死循环+授权瞬间自点开关+伪造isAccessibilityTool）

> **一句话核心结论**：2024 年真机 UTG 实测 Ermac 变体（`HookAPP`，`Chrome Update Service`），冷启动无界面直跳系统无障碍页并叠加远端 Base64 HTML 遮罩，每 3 秒死循环重拉、伪造 `isAccessibilityTool=true` 且据已装应用动态变脸成 10 款主流社交图标，更在授权瞬间借无障碍自点确认开关。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `d2b5dd74b5950953028cabf5d62c40366b14a2e803fb091500c6b6826f03f95e` |
| 威胁家族 / 平台 / 年份 | **Ermac** / Android / `2024` |
| 包名 / 桌面显示名 | `com.zejapizehiyuki.yijoro` / `HookAPP` |
| 宣称伪装品牌 | Chrome Update Service（引导页与设置页内文本均以此名义出现）；桌面图标按已安装应用动态伪装成 Telegram / Facebook / TikTok / Instagram / Chrome / YouTube / Google Play / Gmail / WhatsApp / Contacts |
| 系统无障碍列表服务名 | `HookAPPService` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]] |
| 本地 APK 实体路径 | [Ermac__d2b5dd74b5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__d2b5dd74b5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ermac__d2b5dd74b5.apk`, `1,498,395` 字节) |
| 本地真机 UTG 实测目录 | [Ermac__d2b5dd74b5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__d2b5dd74b5) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d2b5dd74b5`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动无界面即拉起系统无障碍设置页，并在其上叠加远端 Base64 HTML 引导遮罩（伪称 Chrome 更新服务），用户返回后每 3 秒重跳形成死循环，授权瞬间由无障碍服务自己点击开关完成开启。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍配置 android:isAccessibilityTool="true" 伪造系统辅助功能工具属性，规避 Android 13+ 受限设置拦截；2) android:description 为误导性话术 "If accessibility permission has been on, please turn off then turn on."，不含任何真实用途说明；3) 10
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`
- **个案关键洞察**：与 `d5ca7ba7` 共同构成 Ermac 2024 在野演进对照，验证远端下发 Base64 引导 HTML 已成为逃避离线资源扫描的主流趋势。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_remote_guide`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_direct_settings_launch`, `remote_base64_html_overlay_on_settings`, `3s_refusal_relaunch_loop`, `auto_click_switch_on_grant`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `ten_brand_dynamic_icon_aliases`, `misleading_turn_off_then_on_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
