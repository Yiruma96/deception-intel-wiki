---
title: "[sample] Copybara_MyBNL3sNag_bf56b2f4（2025真机UTG池02：假意大利银行My BNL动态换标HTML+每3秒通知与Toast双轨催权）"
category: 密码框诱导
platform: Android
family: Copybara
sha256: bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b
first_seen: 2025
parent_event: "[[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__bf56b2f456.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bf56b2f456"
attack_surface: ["android_accessibility", "android_webview_local_guide", "android_banking_vnc_takeover"]
coercion_mechanisms: ["runtime_label_icon_html_injection", "3s_notification_and_toast_dual_nag"]
evasion_techniques: ["italian_fake_security_a11y_description", "chrome_update_placeholder_masking"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Copybara]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Copybara_MyBNL3sNag_bf56b2f4（2025真机UTG池02：假意大利银行My BNL动态换标HTML+每3秒通知与Toast双轨催权）

> **一句话核心结论**：2025 年意大利银行定向 **Copybara** 样本（`My BNL`），复用完全相同的 `_create_ui2` 动态名称/图标替换引擎，将意大利语无障碍描述伪造成银行安全防护，并在拒权后每 3 秒并发弹通知与 Toast 持续施压。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `bf56b2f45649c5aa8dc8195364af66277171398ba642330e44c67239c3fef52b` |
| 威胁家族 / 平台 / 年份 | **Copybara** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.sqhiibt.wdqknqa` / `My BNL` |
| 宣称伪装品牌 | Google Chrome 更新（Chrome Update） |
| 系统无障碍列表服务名 | `My BNL` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |
| 本地 APK 实体路径 | [Copybara__bf56b2f456.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__bf56b2f456.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__bf56b2f456.apk`, `12,162,952` 字节) |
| 本地真机 UTG 实测目录 | [Copybara__bf56b2f456](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__bf56b2f456) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__bf56b2f456`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即以本地 HTML 全屏覆盖主界面冒充「Chrome Update」，把应用图标与名称注入页面，分步教学用户进系统无障碍「已安装的服务」启用其服务，未启用时每 3 秒弹通知+Toast 持续催促。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：引导 HTML 中标题写死为「Chrome Update」「Google Chrome」，运行时由 _create_ui2 用 Common.Application.getLabelName() 整体替换为应用名、并以 Base64 注入本应用图标，使页面与图标看起来像同一应用；系统无障碍描述使用意大利语伪安全话术「查找并阻止病毒」，与桌面名及页面宣称均不一致；应用内 20
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：三份 2025 Copybara（`Widiba Token`、`BBVA Codigo`、`My BNL`）横跨意大利与西班牙三家银行，完整刻画其模板化 MaaS 换皮流水线。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_local_guide`, `android_banking_vnc_takeover`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`runtime_label_icon_html_injection`, `3s_notification_and_toast_dual_nag`
- **对抗规避手法（`evasion_techniques`）**：`italian_fake_security_a11y_description`, `chrome_update_placeholder_masking`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
