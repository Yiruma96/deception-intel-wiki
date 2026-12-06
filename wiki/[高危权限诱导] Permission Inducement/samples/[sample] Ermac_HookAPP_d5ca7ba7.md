---
title: "[sample] Ermac_HookAPP_d5ca7ba7（真机UTG复现：伪造isAccessibilityTool+10品牌动态变脸+2秒死循环重拉）"
category: 高危权限诱导
platform: Android
family: Ermac
sha256: d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9
first_seen: 2024-05-01
parent_event: "[[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ca7ba75cfb8fd7\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d5ca7ba75c"
attack_surface: ["android_accessibility", "android_overlay", "android_device_admin", "android_notification_listener", "android_default_sms"]
coercion_mechanisms: ["cold_start_fullscreen_block", "fake_chrome_update_lure", "refusal_2s_loop_relaunch", "overlay_guide_stacked_on_settings", "turn_off_then_on_a11y_prompt"]
evasion_techniques: ["forged_is_accessibility_tool_true", "ten_brand_activity_aliases", "base64_encrypted_local_webview_html", "ussd_call_forwarding"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, Ermac]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Ermac_HookAPP_d5ca7ba7（真机UTG复现：伪造isAccessibilityTool+10品牌动态变脸+2秒死循环重拉）

> **一句话核心结论**：经本地真机 UTG 完整复现的 Ermac 样本（`HookAPP`，2024-05），冷启动即弹全屏 Base64 解密 WebView 冒充 `Chrome Update Service`，伪造 `isAccessibilityTool=true` 并以 2s/3s 死循环重拉无障碍设置页叠加底部遮罩引导，同时内建 10 个大厂图标动态变脸别名。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9` |
| 威胁家族 / 平台 | **Ermac** / Android |
| 捕获日期（MalwareBazaar） | `2024-05-01` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] ERMAC安卓银行木马伪装快递与浏览器更新借首屏阻塞弹窗骗取无障碍权限批量自授权案]] |
| 包名 / 应用名 | `com.camavoyaxiwokocu.huvusuwi` / `HookAPP` |
| SDK 范围 / 权限数 | `minSdk=27 -> targetSdk=29` / 共 `35` 项 |
| 签名证书 | `Common Name: mogo, Organization: zegu, Country: US` |
| 本地样本实体路径 | [d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d5ca7ba75cfb8fd7/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d5ca7ba75cfb8fd7\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.apk`) |
| 本地加密归档包（密码 `infected`） | [d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d5ca7ba75cfb8fd76929c1b8f6547780d8305a6654b6423124d380ff59b0d1c9.zip`) |
| 本地真机 UTG 实测目录 | [Ermac__d5ca7ba75c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__d5ca7ba75c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Ermac__d5ca7ba75c`) |

## 2. 实测逆向证据与攻击手法剖析

- **真机 UTG + 静态双重实证**：本地实测目录 `Ermac__d5ca7ba75c` 完整记录冷启动 0 步强阻断流程——以 `WindowManager` 全屏 WebView 渲染运行期 Base64 解密（`zebajima.G` / `mitivucobiza`）的“Chrome Update Service”引导页，跳转 `ACCESSIBILITY_SETTINGS` 后压栈底部悬浮指引层，拒权后由 2s/3s Handler 死循环反复重拉设置页直至授权。
- **伪造无障碍工具白名单标记与异常话术**：无障碍配置显式伪造 `android:isAccessibilityTool="true"` 试图冒充视障辅助工具；`android:description` 嵌入典型异常引导文案 `"If accessibility permission has been on, please turn off then turn on."`（诱导反复开关触发重新绑定）。
- **11 入口动态变脸与 15 项全能 DEX 载荷**：注册 11 个 Launcher 入口（含 10 个可动态切换的 Facebook、Google Play、Gmail、Contacts、WhatsApp、YouTube、Chrome、Instagram、TikTok、Telegram 伪装别名）；DEX 明文检出 15 类高敏 API，涵盖手势派发、USSD 呼叫转移、默认短信抢占（`role_sms_default`）、设备锁屏、录屏（`mediaprojection_capture`）、VPN 准备与 `WebView` JS 桥接注入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 11 品牌别名 + 15 类全能敏感 DEX API + 伪造 `isAccessibilityTool=true` + 异常开关引导描述 | **直接命中** |
| `HSDR` | 捕获冷启动即跳无障碍设置、设置页叠加底部悬浮指引窗及 2s/3s 拒权死循环重拉 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别运行期解密呈现的假 Chrome Update WebView 与强胁迫无跳过交互 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_device_admin`, `android_notification_listener`, `android_default_sms`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_fullscreen_block`, `fake_chrome_update_lure`, `refusal_2s_loop_relaunch`, `overlay_guide_stacked_on_settings`, `turn_off_then_on_a11y_prompt`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `ten_brand_activity_aliases`, `base64_encrypted_local_webview_html`, `ussd_call_forwarding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
