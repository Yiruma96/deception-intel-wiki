---
title: "[sample] BingoMod_ScudoEmbeddedAPKs_a769c40c（2025真机UTG：伪装意大利安全盾牌+内嵌bnl/hibank钓鱼APK+伪造isAccessibilityTool）"
category: 密码框诱导
platform: Android
family: BingoMod
sha256: a769c40ce48a38eed8897447081fc002d567535943befc4b51d866d134953588
first_seen: 2025
parent_event: "[[[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BingoMod__a769c40ce4.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BingoMod__a769c40ce4"
attack_surface: ["android_accessibility", "android_webview_overlay_phish", "android_embedded_phish_apk_dropper"]
coercion_mechanisms: ["cold_start_fullscreen_webview_block", "fake_antifraud_shield_lure", "no_skip_prosegui_button"]
evasion_techniques: ["forged_is_accessibility_tool_true", "missing_a11y_label_and_description", "js_interface_direct_settings_jump", "embedded_bank_phish_apks"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, BingoMod]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] BingoMod_ScudoEmbeddedAPKs_a769c40c（2025真机UTG：伪装意大利安全盾牌+内嵌bnl/hibank钓鱼APK+伪造isAccessibilityTool）

> **一句话核心结论**：2025 年真机 UTG 实测 BingoMod 意大利银行木马（`Scudo App`），内嵌 `bnl.apk`/`hibank.apk` 两款仿冒银行钓鱼载荷，冷启动无跳过全屏本地 WebView 借 `JavascriptInterface` 强跳无障碍设置，并伪造 `isAccessibilityTool="true"` 且省略服务说明掩盖真实能力。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a769c40ce48a38eed8897447081fc002d567535943befc4b51d866d134953588` |
| 威胁家族 / 平台 / 年份 | **BingoMod** / Android / `2025` |
| 包名 / 桌面显示名 | `p1a1fa04c.pae25061e.p658c02c8` / `Scudo App` |
| 宣称伪装品牌 | 意大利语“盾牌”安全防护应用（安全验证/权限合规工具），实际为 BingoMod 系银行木马（内嵌 bnl.apk、hibank.apk 银行钓鱼载荷） |
| 系统无障碍列表服务名 | `无独立标签，系统无障碍列表中仅显示应用名 Scudo App（service 未声明 android:label 与 android:description）` |
| 静态可见性 / 来源池 | `partial_dynamic_or_remote` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] BingoMod伪装安全盾牌内嵌多款意大利银行钓鱼APK与假无障碍工具凭据劫持]] |
| 本地 APK 实体路径 | [BingoMod__a769c40ce4.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BingoMod__a769c40ce4.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BingoMod__a769c40ce4.apk`, `23,332,636` 字节) |
| 本地真机 UTG 实测目录 | [BingoMod__a769c40ce4](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BingoMod__a769c40ce4) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BingoMod__a769c40ce4`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即以全屏 WebView 加载 assets 本地意大利语盾牌诱导页，无跳过按钮强制点 Prosegui，经 JavascriptInterface 直接 startActivity 跳系统设置页，并靠 isAccessibilityTool=true 与缺失 label/description 掩盖无障碍服务真实能力
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置伪造 isAccessibilityTool="true" 以冒充合规无障碍工具；service 缺失 android:label 与 android:description，使列表项无功能说明、警示被挤出；HTML 标题拼写错误为 AnroidRAA 与桌面名 Scudo App 不一致；多个 AppTheme.Transparent 透明 Activity（p9d04afb5/p
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_UTILITY_CLEANER_DISGUISE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：HTML 标题遗留开发拼写错误 `AnroidRAA`，与桌面宣称的意大利语安全盾牌 `Scudo App` 强冲突；验证了“伪造 `isAccessibilityTool=true` + 缺失 `android:description`”是 2025 欧洲银行木马绕过系统感知的高频组合。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_webview_overlay_phish`, `android_embedded_phish_apk_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_fullscreen_webview_block`, `fake_antifraud_shield_lure`, `no_skip_prosegui_button`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `missing_a11y_label_and_description`, `js_interface_direct_settings_jump`, `embedded_bank_phish_apks`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
