---
title: "[sample] Android_Unattr2026_ShadowPlanet_SDK36_OEMWebView_BlankA11y_e5fa297d（2026 Android 16 SDK 36 银行木马uplift.shadow.planet：同CN=editor证书+加密应用名+空白无障碍+伪造isAccessibilityTool+分品牌WebView教学+黑屏录屏窃PIN）"
category: 密码框诱导
platform: Android/APK
family: EditorCert-Banker-2026
sha256: e5fa297d6ad6db8d44ecf767ce77ffc91147400c14f7c944699666f0157c653c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__e5fa297d6a.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__e5fa297d6a"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_overlay_phishing
  - android_mediaprojection_capture
  - android_lockscreen_pin_harvest
coercion_mechanisms:
  - oem_brand_specific_webview_a11y_tutorial
  - blank_label_isaccessibilitytool_warning_suppression
evasion_techniques:
  - android16_sdk36_15_permissions_compact
  - encrypted_app_name_and_unicodchar_alias
  - screen_brightness_zero_covert_operation
  - shared_cn_editor_2026_packer_cert
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_Unattr2026_ShadowPlanet_SDK36_OEMWebView_BlankA11y_e5fa297d（2026 Android 16 SDK 36 银行木马uplift.shadow.planet：同CN=editor证书+加密应用名+空白无障碍+伪造isAccessibilityTool+分品牌WebView教学+黑屏录屏窃PIN）

> **一句话画像**：**2026 年 Android 16 (`SDK 36`) 仅 15 权限新一代银行木马实样**（`uplift.shadow.planet`，与 `TikTok18+` `a1416a25` 共享同源 `CN=editor` 证书）：冷启动以加密串门控后借本地 WebView **按手机品牌投放定制化无障碍开启教程**，其无障碍服务刻意不设 `label/description` 并伪造 `isAccessibilityTool="true"` 隐藏“可读取屏幕内容”警告，别名 `A2` 使用不可见字符 `@string/unicodchar` 隐匿，获权后集齐 `KeyguardManager` 窃 PIN、`MediaProjection` 录屏、`screenBrightness=0` 黑屏掩护与 `performGlobalAction` 防撤权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e5fa297d6ad6db8d44ecf767ce77ffc91147400c14f7c944699666f0157c653c` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `EditorCert-Banker-2026` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2026` / `partial_dynamic_or_remote` |
| 包名 / 显示名 / TargetSDK | `uplift.shadow.planet` / `@string/my_app_name（加密字符串，预筛显示名 C6BANK）` / `SDK 36` |
| 权限数 / 无障碍 / 设备管理 / VPN | `15` 项 / `a11y=1` / `admin=1` / `vpn=0` |
| 签名证书 Subject | `Common Name: editor` |
| DEX 高危原语命中 | `a11y_dispatch_gesture, a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, keyguard_pin_check, mediaprojection_capture, screen_brightness_zero, virtual_display, webview_js_interface` |
| 本地 APK 实体路径 | [Unattributed__e5fa297d6a.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__e5fa297d6a.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__e5fa297d6a.apk`) |
| 本地 UTG/静态审计目录 | [Unattributed__e5fa297d6a](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__e5fa297d6a) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__e5fa297d6a/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] TrickMo全屏仿冒系统锁屏窃PIN与TON网络远控银行木马]] |

## 2. 实际攻击手法与静态逆向实证

- **仅 15 项权限却实现全链条 Android 16 银行接管**：全套命中 `a11y_dispatch_gesture`、`a11y_find_by_id/text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check`、`mediaprojection_capture` 与 `screen_brightness_zero`，充分证明最新 2026 银行木马在权限数量上极度克制。
- **透明主题双别名 + 不可见字符标签**：`A1/A2` 别名共用透明主题并引用 `@string/unicodchar`，最大限度降低用户与桌面清理工具的可见度。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_mediaprojection_capture, android_lockscreen_pin_harvest`
  - 诱导/胁迫机制：`oem_brand_specific_webview_a11y_tutorial, blank_label_isaccessibilitytool_warning_suppression`
  - 规避与对抗特征：`android16_sdk36_15_permissions_compact, encrypted_app_name_and_unicodchar_alias, screen_brightness_zero_covert_operation, shared_cn_editor_2026_packer_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中「`isAccessibilityTool="true"` 却无 `label/description`」+「`unicodchar` 透明别名」+「`CN=editor` 2026 黑产证书」+「黑屏/录屏/锁屏窃密 DEX 原语」组合。
  - **HSDR（高敏行为识别）**：拦截获权后调零屏幕亮度、窃取锁屏 PIN 及 `performGlobalAction` 对抗撤销。
  - **page-tagger / 3B-Agent**：在本地 WebView 渲染的按机型无障碍分步教学页即刻识别诱导意图并截断。
