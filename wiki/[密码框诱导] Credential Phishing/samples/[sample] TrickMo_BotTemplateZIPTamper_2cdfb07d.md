---
title: "[sample] TrickMo_BotTemplateZIPTamper_2cdfb07d（2025真机UTG池02：HTML注释自曝bot template title+%APP_TITLE%占位+ZIP伪加密混淆）"
category: 密码框诱导
platform: Android
family: TrickMo
sha256: 2cdfb07d6cad4b2dcbbdb2713a99ae70dcdd2c049d2e3b356de4609a905e500a
first_seen: 2025
parent_event: "[[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__2cdfb07d6c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__2cdfb07d6c"
attack_surface: ["android_accessibility", "android_webview_local_guide", "android_lockscreen_pin_capture"]
coercion_mechanisms: ["fake_google_play_services_3step_html", "single_button_no_cancel_settings_jump"]
evasion_techniques: ["zip_pseudo_encryption_badpack_tampering", "html_bot_template_placeholder_leak", "missing_a11y_description"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, TrickMo]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] TrickMo_BotTemplateZIPTamper_2cdfb07d（2025真机UTG池02：HTML注释自曝bot template title+%APP_TITLE%占位+ZIP伪加密混淆）

> **一句话核心结论**：2025 年 Pool-02 实测 **TrickMo** 样本（`breatham.li373.pai`，`Google services`），采用 ZIP 条目伪加密对抗传统解包分析，而本地 HTML 竟未清理地残留开发注释 `'bot template title (Android Update)'` 与 `%APP_TITLE%` 占位符，获权后同样连向 `smartclickhub[.]eu`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `2cdfb07d6cad4b2dcbbdb2713a99ae70dcdd2c049d2e3b356de4609a905e500a` |
| 威胁家族 / 平台 / 年份 | **TrickMo** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `breatham.li373.pai` / `Google services` |
| 宣称伪装品牌 | Google Play services / Google Inc.（页面与标题均使用 Google services、Google Play services 品牌） |
| 系统无障碍列表服务名 | `Google services` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |
| 本地 APK 实体路径 | [TrickMo__2cdfb07d6c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__2cdfb07d6c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__2cdfb07d6c.apk`, `6,700,324` 字节) |
| 本地真机 UTG 实测目录 | [TrickMo__2cdfb07d6c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__2cdfb07d6c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__2cdfb07d6c`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以「Google services」冒充身份，用本地多语言 HTML 页面做「进设置—打开已下载服务—为 Google Play services 开启」三步图文教学，单按钮直接拉起系统无障碍设置页，无取消路径，获权后跳转 smartclickhub.eu 并批量索取短信与电话权限。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:description 为空，系统列表仅显示「Google services」而不展示权限用途说明；HTML 模板注释自曝为 'bot template title (Android Update)'，标题可被外部替换（%APP_TITLE% 占位）；ZIP 结构混淆（条目伪加密 + 资源挂到 classes.dex/、resources.ars
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：与 `17fc5d1c` 共同锁定 `smartclickhub[.]eu` 2025 TrickMo 集群，且“ZIP 伪加密 + bot template 注释”成为极高置信度的构建器签名。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_local_guide`, `android_lockscreen_pin_capture`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_google_play_services_3step_html`, `single_button_no_cancel_settings_jump`
- **对抗规避手法（`evasion_techniques`）**：`zip_pseudo_encryption_badpack_tampering`, `html_bot_template_placeholder_leak`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
