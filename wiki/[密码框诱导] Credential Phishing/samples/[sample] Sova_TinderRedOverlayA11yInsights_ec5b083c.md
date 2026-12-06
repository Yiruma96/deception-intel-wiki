---
title: "[sample] Sova_TinderRedOverlayA11yInsights_ec5b083c（真机UTG：Tinder外壳+整屏红色悬浮遮罩+盗用微软Accessibility Insights文案）"
category: 密码框诱导
platform: Android
family: Sova
sha256: ec5b083c017570f846f6925b7c79d9e5886525a9b7ba7e514dabad0325c0af5e
first_seen: 2023
parent_event: "[[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__ec5b083c01.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__ec5b083c01"
attack_surface: ["android_accessibility", "android_overlay", "android_cookie_and_credential_theft"]
coercion_mechanisms: ["fake_tinder_platinum_lure", "fake_chrome_update_local_html", "fullscreen_red_overlay_mask_on_settings"]
evasion_techniques: ["plagiarized_microsoft_accessibility_insights_desc", "packed_encrypted_payload", "brand_mismatch_tinder_vs_chrome_vs_a11y"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Sova]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Sova_TinderRedOverlayA11yInsights_ec5b083c（真机UTG：Tinder外壳+整屏红色悬浮遮罩+盗用微软Accessibility Insights文案）

> **一句话核心结论**：真机 UTG 实测 Sova 样本，外壳冒充交友会员 `Tinder Platinum`，本地 HTML 却弹出“Chrome 浏览器更新”教学并叠加**整屏红色悬浮遮罩**，无障碍描述再次盗用微软开源 `Accessibility Insights` 合规文案洗白权限诉求。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `ec5b083c017570f846f6925b7c79d9e5886525a9b7ba7e514dabad0325c0af5e` |
| 威胁家族 / 平台 / 年份 | **Sova** / Android / `2023` |
| 包名 / 桌面显示名 | `com.royal.bottom` / `Tinder Platinum` |
| 宣称伪装品牌 | Tinder Platinum（同时伪装 Google Chrome 浏览器更新与 Accessibility Insights 无障碍检测工具） |
| 系统无障碍列表服务名 | `Tinder Platinum` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |
| 本地 APK 实体路径 | [Sova__ec5b083c01.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__ec5b083c01.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__ec5b083c01.apk`, `4,729,164` 字节) |
| 本地真机 UTG 实测目录 | [Sova__ec5b083c01](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__ec5b083c01) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__ec5b083c01`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用以 Tinder Platinum 为外壳、以伪装成 Chrome 更新的本地 HTML 分步教学 + 整屏红色悬浮遮罩 + 谎称无障碍检测工具的受限设置页，诱导用户手动开启一个可读窗口内容并模拟手势的无障碍服务。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.royal.bottom 与显示名/服务名 Tinder Platinum 完全无关；无障碍服务 description 直接冒用官方工具话术 'Service allows Accessibility for Android to scan your device for accessibility issues.'（另有 accessibility_insights_serv
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：外壳（Tinder）、引导文案（Chrome 更新）、服务描述（无障碍扫描工具）三者风马牛不相及，形成极强的跨层语义割裂特征供 `3B-Agent` 零误报定罪。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_cookie_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_tinder_platinum_lure`, `fake_chrome_update_local_html`, `fullscreen_red_overlay_mask_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`plagiarized_microsoft_accessibility_insights_desc`, `packed_encrypted_payload`, `brand_mismatch_tinder_vs_chrome_vs_a11y`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
