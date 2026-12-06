---
title: "[sample] Ermac (com.rekezapayojekubu.kebi / ae502f67) 2024-05 15项全栈DEX劫持API+伪造isAccessibilityTool与11入口HookAPP变体逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Ermac"
platform: "Android"
sha256: "ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1"
package: "com.rekezapayojekubu.kebi"
parent_event: "../[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ae502f67782e9cc2\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__ae502f6778"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_overlay", "android_default_sms", "android_ussd_call_forwarding", "android_vpn_service", "android_media_projection", "android_banking_overlay"]
coercion_mechanisms: ["fullscreen_fake_chrome_update_webview", "onresume_relaunch_loop", "turn_off_then_on_description_lure", "fake_is_accessibility_tool_bypass"]
evasion_techniques: ["eleven_launcher_brand_camouflage", "forged_is_accessibility_tool_flag", "random_syllable_cert_and_pkg", "device_admin_lock_anti_uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] Ermac (`com.rekezapayojekubu.kebi` / `ae502f67`) 2024-05 15 项全栈 DEX 劫持 API + 伪造 `isAccessibilityTool` 与 11 入口 `HookAPP` 变体逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Ermac / Hook (2024-05-01)** → [ERMAC v3.0 源码泄露与 700+ 银行覆盖木马案](../[事件]%20ERMAC%20v3.0%20源码泄露与700+银行加密应用覆盖木马.md) |
| 完整 SHA-256 | `ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1` |
| 包名 / SDK / 大小 | `com.rekezapayojekubu.kebi` / `minSdk=27 → targetSdk=29` / `1,500,103` 字节 |
| 桌面名 / 服务名 / 入口数 | `HookAPP`（**11 个 `launcher_activities`** 品牌变形矩阵）｜ 无障碍：`HookAPPService` ｜ 设备管理：`HookAPPAdmin` |
| 签名证书 | 随机音节混淆自签名：`CN=kolifiroyomu, O=kazezovulorace, C=US` |
| DEX 全栈劫持能力（**15 项**） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, **`call_forwarding_ussd`**, `default_sms_change`, `role_sms_default`, `device_admin_lock`, `keyguard_pin_check`, `mediaprojection_capture`, `notif_listener_jump`, `virtual_display`, `vpn_service_prepare`, `webview_js_interface` |
| 本地 UTG 实测验证 | 已实机复现（`GRACEFUL_STAY_OR_DEGRADE`）：系统无障碍列表与详情页以 `HookAPPService` + `If accessibility permission has been on, please turn off then turn on.` + 常驻“启用 Chrome 更新服务”通知诱导 |
| 本地落盘样本路径 | [ae502f67...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ae502f67782e9cc2/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ae502f67782e9cc2\ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.apk`) |
| 本地加密归档包 | [ae502f67...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ae502f67782e9cc2a6e33b868f14467f3dabf126e868a8e10a68aa2ddd4092e1.zip)（密码 `infected`） |
| 真机 UTG 与静态审计目录 | [Ermac__ae502f6778](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__ae502f6778) |

## 2. 15 项全栈银行劫持能力与 USSD 呼叫转移 + VPN 代理联合作战

1. **单样本囊括 15 项端侧最高危 API**：除全套无障碍手势/控件读取外，本 2024-05 变体同时集成 `call_forwarding_ussd`（借 USSD 码静默劫持银行外呼核身电话）、`RoleManager` 默认短信接管、`device_admin_lock` 远端锁屏、`vpn_service_prepare` 流量代理与 `virtual_display` + `mediaprojection_capture` 后台控屏。
2. **伪造 `isAccessibilityTool` + 三方身份错配**：面向 CIS 语区投放，通过全屏悬浮 WebView 与常驻通知栏伪装成“Chrome 更新服务”，却将系统无障碍服务名设为 `HookAPPService` 并伪造无障碍合规标志，在 `android:description` 中以 `"If accessibility permission has been on, please turn off then turn on."` 迷惑用户重复拨动开关。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层满置信全覆盖（✅）**：SG 检出 15 项全栈劫持 API + 11 个品牌 Launcher 入口 + 随机音节证书 + 伪造 `isAccessibilityTool`；`page-tagger` + `HSDR` + `3B-Agent` 在全屏假 Chrome 更新悬浮层及三方身份错配处直接拦截。
