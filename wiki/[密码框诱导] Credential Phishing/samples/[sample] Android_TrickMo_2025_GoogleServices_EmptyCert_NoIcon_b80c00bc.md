---
title: "[sample] Android_TrickMo_2025_GoogleServices_EmptyCert_NoIcon_b80c00bc（2025 TrickMo银行木马Google services：全空字段X.509证书+抄袭Google Play服务官方说明+伪造isAccessibilityTool+无桌面图标+黑屏窃PIN）"
category: 密码框诱导
platform: Android/APK
family: TrickMo
sha256: b80c00bc987ea9acacec57eeaf299421da8e083f611084816bf0c015c7088ded
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__b80c00bc98.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\TrickMo__b80c00bc98"
source_pool: Pool02_UTG_NoA11y
attack_surface:
  - android_accessibility_overlay_phishing
  - android_lockscreen_pin_harvest
  - android_device_admin_lock
coercion_mechanisms:
  - google_services_official_text_plagiarism
  - forged_isaccessibilitytool_true_trust_spoof
evasion_techniques:
  - all_empty_fields_x509_certificate
  - zero_launcher_icon_exclude_from_recents
  - encrypted_assets_payload_runtime_release
  - screen_brightness_zero_cloak
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码.md"
analyzed_at: 2026-12-07
wave: overnight-wave-31
---

# [sample] Android_TrickMo_2025_GoogleServices_EmptyCert_NoIcon_b80c00bc（2025 TrickMo银行木马Google services：全空字段X.509证书+抄袭Google Play服务官方说明+伪造isAccessibilityTool+无桌面图标+黑屏窃PIN）

> **一句话画像**：**2025 年 `TrickMo` 锁屏窃密与银行覆盖实样**（`orkei.ti981.pay`，`SDK 31`，44 项权限）：签名证书全部 6 个 DN 字段（`CN/OU/O/L/ST/C`）**完全留空**，却冒充 `Google services` 并直接抄袭正版 Google Play 服务官方无障碍描述与声明 `isAccessibilityTool="true"`；桌面彻底无图标且全部 Activity 开启 `excludeFromRecents/noHistory`，核心引导页与工作类藏于加密 `assets` 运行期释放，配套 `KeyguardManager`、`screenBrightness=0` 与 `WebView JSInterface` 盗取锁屏 PIN 与网银凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b80c00bc987ea9acacec57eeaf299421da8e083f611084816bf0c015c7088ded` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `TrickMo` |
| 样本来源池 / 年份 / 静态可见性 | `Pool02_UTG_NoA11y` / `2025` / `packed_or_encrypted` |
| 包名 / 显示名 / TargetSDK | `orkei.ti981.pay` / `Google services` / `SDK 31` |
| 权限数 / 无障碍 / 设备管理 / VPN | `44` 项 / `a11y=1` / `admin=1` / `vpn=1` |
| 签名证书 Subject | `Common Name: , Organizational Unit: , Organization: , Locality: , State/Province: , Country: ` |
| DEX 高危原语命中 | `keyguard_pin_check, screen_brightness_zero, webview_js_interface` |
| 本地 APK 实体路径 | [TrickMo__b80c00bc98.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__b80c00bc98.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TrickMo__b80c00bc98.apk`) |
| 本地 UTG/静态审计目录 | [TrickMo__b80c00bc98](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__b80c00bc98) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__b80c00bc98/静态审计报告.md) |
| 挂载主事件档案 | [[[事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码]] |

## 2. 实际攻击手法与静态逆向实证

- **全空字段证书 + 官方文案抄袭的双重异常**：正版 Google Play 服务由 Google 官方公钥签发且包名固定为 `com.google.android.gms`，本样本以全空 X.509 Subject + 随机支付风格包名 `orkei.ti981.pay` 完整复刻官方文案，形成极高置信度的静态错配铁证。
- **无图标全隐身加密运行架构**：静态阶段隐藏具体引导页面，需靠 `SG` 清单与运行期 `page-tagger`/`HSDR` 共同完成防线闭环。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_accessibility_overlay_phishing, android_lockscreen_pin_harvest, android_device_admin_lock`
  - 诱导/胁迫机制：`google_services_official_text_plagiarism, forged_isaccessibilitytool_true_trust_spoof`
  - 规避与对抗特征：`all_empty_fields_x509_certificate, zero_launcher_icon_exclude_from_recents, encrypted_assets_payload_runtime_release, screen_brightness_zero_cloak`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断「全空 DN 证书 + `Google services` 名称/官方文案抄袭 + 伪造 `isAccessibilityTool="true"` + 桌面无图标」四重异常组合。
  - **HSDR（高敏行为识别）**：拦截加密 `assets` 释放后弹出仿系统锁屏 PIN 窃取页或调暗屏幕掩盖转账。
  - **page-tagger / 3B-Agent**：针对仿锁屏解锁界面与 WebView 银行覆盖层实施语义识别与拦截。
