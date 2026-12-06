---
title: "[sample] PixPirate (com.dam.ninth / 911fa473) 基于国产Auto.js Rhino引擎构建的巴西即时支付窃密木马与TYPE_ACCESSIBILITY_OVERLAY遮蔽逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "PixPirate"
platform: "Android"
sha256: "911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314"
package: "com.dam.ninth"
parent_event: "../[事件] ERMACV3与PixPirate银行覆盖层与即时支付劫持.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\911fa473f75d48e2\911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_accessibility_overlay", "android_media_projection", "android_virtual_display", "android_device_admin", "android_notification_listener"]
coercion_mechanisms: ["fullscreen_a11y_overlay_disguise", "autojs_wait_for_enabled_blocking", "fake_authenticator_impersonation", "package_installer_session_dropper"]
evasion_techniques: ["autojs_rhino_script_engine_weaponization", "no_launcher_icon_hidden_execution", "random_english_word_cert_and_pkg"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] PixPirate (`com.dam.ninth` / `911fa473`) 基于国产 Auto.js Rhino 引擎构建的巴西即时支付窃密木马与 `TYPE_ACCESSIBILITY_OVERLAY` 遮蔽逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **PixPirate (2023-02-08)** → [ERMAC v3 与 PixPirate 银行覆盖层及即时支付劫持案](../[事件]%20ERMACV3与PixPirate银行覆盖层与即时支付劫持.md) |
| 完整 SHA-256 | `911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314` |
| 包名 / SDK / 大小 | `com.dam.ninth` / `minSdk=21 → targetSdk=28` / `6,361,267` 字节 |
| 应用伪装名 | **`Revised Bonus Authenticator`**（无 `LAUNCHER` 桌面图标声明——隐藏二阶段载荷形态！） |
| 签名证书 | 随机英文词典生成：`CN=kiss, OU=philosophy, O=dairy, L=royal, ST=scarce, C=settlement` |
| 核心组件与权限（22 项） | 无障碍 `com.drunk.disk.chairman` + 设备管理 `com.drunk.disk.reality` + 通知监听；权限含 `INSTALL_PACKAGES`, `READ_INSTALL_SESSIONS`, `REQUEST_INSTALL_PACKAGES`, `SYSTEM_ALERT_WINDOW` |
| DEX 高危能力（12 项） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, `dynamic_dex_loader`, `keyguard_pin_check`, `mediaprojection_capture`, `package_installer_session`, **`type_accessibility_overlay`**, `virtual_display`, `webview_js_interface` |
| 关键框架资产（34 份 JS） | `assets/init.js`（含中文注释 `//重定向importClass使得其支持字符串参数`）、`assets/modules/__RootAutomator__.js`、`assets/modules/__automator__.js`、`assets/modules/__app__.js` — **实证为国产开源 Auto.js 脚本引擎武器化编译！** |
| 本地落盘样本路径 | [911fa473...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/911fa473f75d48e2/911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\911fa473f75d48e2\911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.apk`) |
| 本地加密归档包 | [911fa473...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/911fa473f75d48e28384023b4a008d6d0877ad0fa58f9ebf38da1b02a1481314.zip)（密码 `infected`） |

## 2. 跨洲黑产工具链实证：国产 Auto.js 武器化 + 无图标隐身 PIX 自动盗刷

1. **拉美黑产复用中文 Auto.js 自动化引擎**：静态深扫发现 `assets/init.js` 与 33 个 `assets/modules/__*.js` 完整移植自中文 Android 自动化脚本引擎 Auto.js（带原版中文注释与 Rhino JS 运行时），并复用 Android Terminal Emulator 控件字符串（`Transcript from Terminal Emulator for Android`），使攻击者无需重写底层无障碍代码即可热更新 JavaScript 银行自动化脚本。
2. **无桌面图标隐蔽架构 + `TYPE_ACCESSIBILITY_OVERLAY` 绕过悬浮窗授权**：样本 Manifest 彻底移除 `CATEGORY_LAUNCHER` 入口（由一阶段 Dropper 经 `PackageInstaller.Session` 静默唤起），同时使用无需单独申请 `SYSTEM_ALERT_WINDOW` 弹窗的无障碍专属叠层 `TYPE_ACCESSIBILITY_OVERLAY`，叠加 `VirtualDisplay` 与 `MediaProjection` 在受害者登录巴西网银输入交易密码后实施黑幕遮蔽下的自动 PIX 实时转账。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：SG 精准检出“无桌面图标 + Auto.js 脚本引擎资产 (`__RootAutomator__.js`/`__automator__.js`) + 三联特权服务 + 12 项手势/录屏/虚拟屏/无障碍叠层 API + 随机英文词典证书”，无需依赖具体银行脚本即可一网打尽同类 Auto.js 武器化变体（并与兄弟样本 `BrasDex 3b668051` 相互印证）。
