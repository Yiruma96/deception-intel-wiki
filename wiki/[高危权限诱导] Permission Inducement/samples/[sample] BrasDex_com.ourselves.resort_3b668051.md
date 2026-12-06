---
title: "[sample] BrasDex (com.ourselves.resort / 3b668051) Auto.js引擎冷启动全屏TYPE_ACCESSIBILITY_OVERLAY与waitForEnabled(-1)死循环逼授无障碍逆向剖析"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
family: "BrasDex"
platform: "Android"
sha256: "3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed"
package: "com.ourselves.resort"
parent_event: "../[事件] BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3b66805144a14cb0\3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BrasDex__3b66805144"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_accessibility_overlay", "android_media_projection", "android_virtual_display", "android_device_admin", "android_notification_listener"]
coercion_mechanisms: ["fullscreen_a11y_overlay_key_setup_disguise", "autojs_wait_for_enabled_infinite_blocking", "refusal_relaunch_a11y_settings", "minimal_certification_required_description"]
evasion_techniques: ["autojs_rhino_script_engine_weaponization", "flag_secure_bypass_check", "no_launcher_icon_hidden_execution", "random_english_word_cert_and_pkg"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] BrasDex (`com.ourselves.resort` / `3b668051`) Auto.js 引擎冷启动全屏 `TYPE_ACCESSIBILITY_OVERLAY` 与 `waitForEnabled(-1)` 死循环逼授无障碍逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **BrasDex (2023-01-20)** → [BrasDex 巴西纯无障碍 PIX 自动化转账木马案](../[事件]%20BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马.md) |
| 完整 SHA-256 | `3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed` |
| 包名 / SDK / 大小 | `com.ourselves.resort` / `minSdk=21 → targetSdk=28` / `6,460,837` 字节 |
| 伪装名 / 核心服务 | `Revised Bonus Authenticator`（无桌面入口）｜ 无障碍：`com.price.sixty.cure`（`Bonus Authenticator Helper`，描述仅 `'Certification required'`）+ 设备管理 `com.price.sixty.lieutenant` + 通知监听 `chairman` |
| 签名证书 | 随机英文词典生成：`CN=exclusively, OU=exit, O=war, L=inner, ST=outline, C=cube` |
| DEX 高危能力（**13 项**） | `a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, `dynamic_dex_loader`, **`flag_secure_check`**, `keyguard_pin_check`, `mediaprojection_capture`, `package_installer_session`, `type_accessibility_overlay`, `virtual_display`, `webview_js_interface` |
| 关键脚本资产（34 份 JS） | `assets/init.js`（中文注释 `//重定向importClass使得其支持字符串参数`）、`assets/modules/__RootAutomator__.js`、`__automator__.js`（Auto.js 引擎） |
| 本地落盘样本路径 | [3b668051...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3b66805144a14cb0/3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3b66805144a14cb0\3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.apk`) |
| 本地加密归档包 | [3b668051...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip)（密码 `infected`） |
| 本地静态审计与 UTG 目录 | [BrasDex__3b66805144](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/BrasDex__3b66805144) |

## 2. Auto.js `waitForEnabled(-1)` 无限阻塞与 `FLAG_SECURE` 探测机制

1. **与 PixPirate (`911fa473`) 共享同一拉美 Auto.js 构建工厂**：两者同伪装 `Revised Bonus Authenticator`、同含 34 份国产 Auto.js Rhino 运行时脚本、同用随机英文词典自签名，仅由自动化构建器随机化包名与类名（`com.ourselves.resort` / `com.price.sixty.*` vs `com.dam.ninth` / `com.drunk.disk.*`），实证拉美 PIX 盗刷黑产已实现模块化共享。
2. **冷启动全屏无障碍遮罩 + `waitForEnabled(-1)` 死循环**：结合本地静态审计实证，本样本冷启动先铺 `TYPE_ACCESSIBILITY_OVERLAY` 全屏遮罩伪装“密钥配置中”，随即跳系统无障碍设置并调用 Auto.js 原语 `waitForEnabled(-1)` 无限阻塞——只要用户拒绝返回便持续重跳，逼迫开启仅标注 `'Certification required'` 的 `Bonus Authenticator Helper` 服务；另通过 `flag_secure_check` 探测银行界面防截屏标志以动态切换录屏或无障碍控件读取路线。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（四层高置信检出 ✅）**：SG 对无桌面图标 + Auto.js 框架资产 + 13 项手势/录屏/`FLAG_SECURE` 检测 API + 随机词典证书实现 100% 静态检出；HSDR 捕获 `waitForEnabled(-1)` 驱动的拒权无限重跳与全屏遮罩行为。
