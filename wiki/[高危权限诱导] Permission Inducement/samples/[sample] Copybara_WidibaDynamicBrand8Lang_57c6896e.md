---
title: "[sample] Copybara_WidibaDynamicBrand8Lang_57c6896e（2025真机UTG池02：假意大利Widiba银行令牌运行期动态替换HTML品牌名+8语模板+反模拟器）"
category: 高危权限诱导
platform: Android
family: Copybara
sha256: 57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb
first_seen: 2025
parent_event: "[[[事件] Copybara假冒银行令牌App弹出Token与Sicuro提示诱授无障碍VNC盗刷]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__57c6896ef3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__57c6896ef3"
attack_surface: ["android_accessibility", "android_webview_local_guide", "android_banking_vnc_takeover"]
coercion_mechanisms: ["fake_chrome_update_html_runtime_brand_swap", "8_european_language_templates", "delayed_notif_activate_permission_relaunch"]
evasion_techniques: ["runtime_getlabelname_html_injection", "emulator_detection_anti_sandbox", "background_delayed_relaunch"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, Copybara]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Copybara_WidibaDynamicBrand8Lang_57c6896e（2025真机UTG池02：假意大利Widiba银行令牌运行期动态替换HTML品牌名+8语模板+反模拟器）

> **一句话核心结论**：2025 年 Pool-02 实测 **Copybara** 银行木马（`Widiba Token`），内置 8 国欧洲语言本地 HTML 模板并在 `_create_ui2` 运行期用 `Application.getLabelName()` 动态把 `Chrome Update` 替换成自身包名与图标，因含模拟器检测绕过了动态 UTG 自动触发，并靠延迟通知 `Important/Activate Permission` 持续回拉。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `57c6896ef32e6e1989b69abc7c8cf179173b8b3a061f363b3b7a6421e87778eb` |
| 威胁家族 / 平台 / 年份 | **Copybara** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.frmsena.mwhsgxz` / `Widiba Token` |
| 宣称伪装品牌 | Google Chrome（页面标题“Chrome Update”，要求开启“Google Chrome”无障碍服务）；桌面图标/名称同时伪装为意大利 Widiba 银行令牌应用 |
| 系统无障碍列表服务名 | `Widiba Token（Manifest 中 service android:label 与 application label 相同，故系统无障碍列表显示 Widiba Token，而非页面宣称的 Google Chrome）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Copybara假冒银行令牌App弹出Token与Sicuro提示诱授无障碍VNC盗刷]] |
| 本地 APK 实体路径 | [Copybara__57c6896ef3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__57c6896ef3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Copybara__57c6896ef3.apk`, `12,126,088` 字节) |
| 本地真机 UTG 实测目录 | [Copybara__57c6896ef3](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__57c6896ef3) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Copybara__57c6896ef3`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即用本地多语HTML伪造“Chrome更新”页并把品牌名运行期替换为自身标签，单按钮分三步教用户进无障碍列表开启伪装的“Google Chrome”服务，未开启则靠后台服务延迟重跳加“Important/Activate Permission”通知持续回拉。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：HTML 内字面量 'Chrome Update'/'Google Chrome' 在 _create_ui2 中被 Application.getLabelName() 运行期替换，并注入应用图标，使页面品牌随包名标签漂移；按系统语言切换 pg-en/it/de/es/fl/gr/pt/se 八套模板；模拟器环境直接退出规避沙箱；无障碍服务描述伪称防病毒，实际申请 typ
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：极具价值的反沙箱 + 动态品牌漂移样本：静态 HTML 里写的是 Chrome，运行期却动态变成任意目标银行令牌品牌，需由 `page-tagger` 运行态抓取 + `SG` 静态检测动态占位替换逻辑双层覆盖。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_local_guide`, `android_banking_vnc_takeover`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_update_html_runtime_brand_swap`, `8_european_language_templates`, `delayed_notif_activate_permission_relaunch`
- **对抗规避手法（`evasion_techniques`）**：`runtime_getlabelname_html_injection`, `emulator_detection_anti_sandbox`, `background_delayed_relaunch`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
