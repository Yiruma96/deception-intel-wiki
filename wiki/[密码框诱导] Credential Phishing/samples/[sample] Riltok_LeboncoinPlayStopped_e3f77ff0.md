---
title: "[sample] Riltok_LeboncoinPlayStopped_e3f77ff0（真机UTG池02：假法国二手平台Leboncoin借StDlgSrs循环崩溃弹窗逼开Google Services自防撤权）"
category: 密码框诱导
platform: Android
family: Riltok
sha256: e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049
first_seen: 2019
parent_event: "[[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__e3f77ff093.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__e3f77ff093"
attack_surface: ["android_accessibility", "android_banking_overlay_phish", "android_anti_uninstall"]
coercion_mechanisms: ["stdlgsrs_timer_play_services_stopped_loop", "post_grant_success_toast_and_home_kick", "auto_click_settings_anti_revoke"]
evasion_techniques: ["brand_mismatch_leboncoin_vs_google_services", "missing_a11y_description", "spoofed_google_component_processes"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Riltok]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Riltok_LeboncoinPlayStopped_e3f77ff0（真机UTG池02：假法国二手平台Leboncoin借StDlgSrs循环崩溃弹窗逼开Google Services自防撤权）

> **一句话核心结论**：面向法国用户的 **Riltok** 变体（`com.pandar`，`Leboncoin` 二手交易外壳），由常驻服务 `StDlgSrs` 反复弹出假 Google Play Services 崩溃框，获权即回馈“Google Services 已成功启用”把用户踢回桌面并自动代点防撤权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049` |
| 威胁家族 / 平台 / 年份 | **Riltok** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `com.pandar` / `Leboncoin` |
| 宣称伪装品牌 | Google Play Services / Google Services（系统服务身份），并使用 Leboncoin 品牌作为桌面外壳 |
| 系统无障碍列表服务名 | `Google Services` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |
| 本地 APK 实体路径 | [Riltok__e3f77ff093.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Riltok__e3f77ff093.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__e3f77ff093.apk`, `407,430` 字节) |
| 本地真机 UTG 实测目录 | [Riltok__e3f77ff093](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Riltok__e3f77ff093) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__e3f77ff093`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：由常驻服务 StDlgSrs 定时器在无障碍未开启时反复拉起不可取消的“Google Play Services 已停止”恐吓弹窗，单按钮 OK 一步直跳系统无障碍设置，获权后用“Google Services 已成功启用”提示并把用户踢回桌面，服务端再自动点击设置页条目完成自启与防撤权。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务声明 res/xml/service_conf.xml 完全省略 android:description，系统列表无任何用途说明与警告，仅显示“Google Services”标签；应用名 Leboncoin 与服务名 Google Services 分属两个互不相关的品牌；多个组件进程/名称伪造成 com.googleplay.activities.AdminR
- **命中自动化行为模式标签**：`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：与俄语 `Aviasales` 样本共同实证 Riltok 在俄欧跨语种二手/出行分类平台的标准化银行盗卡打法。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_banking_overlay_phish`, `android_anti_uninstall`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`stdlgsrs_timer_play_services_stopped_loop`, `post_grant_success_toast_and_home_kick`, `auto_click_settings_anti_revoke`
- **对抗规避手法（`evasion_techniques`）**：`brand_mismatch_leboncoin_vs_google_services`, `missing_a11y_description`, `spoofed_google_component_processes`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
