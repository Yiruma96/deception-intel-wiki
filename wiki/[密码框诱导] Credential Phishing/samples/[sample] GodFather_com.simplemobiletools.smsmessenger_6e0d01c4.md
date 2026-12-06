---
title: "[sample] GodFather (com.simplemobiletools.smsmessenger / 6e0d01c4) Obfuscapk签发+藏身RSUPPORT远程支持命名空间10项劫持API逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "GodFather"
platform: "Android"
sha256: "6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3"
package: "com.simplemobiletools.smsmessenger"
parent_event: "../[事件] GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e0d01c4c547d235\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip"
sample_on_disk: true
attack_surface: ["android_accessibility", "android_accessibility_overlay", "android_media_projection", "android_virtual_display", "android_package_install", "android_banking_overlay"]
coercion_mechanisms: ["legit_app_package_and_rsupport_namespace_spoof", "a11y_overlay_credential_capture", "session_installer_stage2"]
evasion_techniques: ["obfuscapk_automated_obfuscation_cert", "minimal_12_permissions_masking_10_apis", "hijacked_opensource_package_name"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# [sample] GodFather (`com.simplemobiletools.smsmessenger` / `6e0d01c4`) Obfuscapk 签发 + 藏身 RSUPPORT 远程支持命名空间 10 项劫持 API 逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **GodFather (2023-05-16)** → [GodfatherTech 教父科技 182 家银行覆盖层木马案](../[事件]%20GodfatherTech教父科技与飞鹰框架182家银行覆盖层.md) |
| 完整 SHA-256 | `6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3` |
| 包名 / SDK / 大小 | `com.simplemobiletools.smsmessenger`（劫持开源短信应用包名！）/ `minSdk=26 → targetSdk=31` / `4,577,162` 字节 |
| 桌面伪装名 / 服务类 | 桌面：`Mar Müzik`（土耳其音乐播放器诱饵，2 个 Launcher 入口）｜ 无障碍服务：**`com.rsupport.mvagent.Parrot`**（冒用合法远程支持厂商 RSUPPORT 类空间！） |
| 签名证书 | 自动化混淆工具默认证书：**`CN=Obfuscapk, OU=Obfuscapk, O=Obfuscapk, C=IT`** |
| 权限与 DEX 能力 | 仅 12 项精简权限（`BIND_ACCESSIBILITY_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），却内置 **10 项高危 DEX API**：`a11y_dispatch_gesture`, `a11y_find_by_id`, `a11y_find_by_text`, `a11y_global_action`, `a11y_window_content`, `keyguard_pin_check`, `mediaprojection_capture`, `package_installer_session`, `type_accessibility_overlay`, `virtual_display` |
| 本地落盘样本路径 | [6e0d01c4...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e0d01c4c547d235/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e0d01c4c547d235\6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.apk`) |
| 本地加密归档包 | [6e0d01c4...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6e0d01c4c547d235c247a6d0719f2aca2d4996ae78df4b671275914a9e3fd2d3.zip)（密码 `infected`） |

## 2. “开源知名包名 + 合法远控类名 + Obfuscapk 重打包”三重隐匿剖析

1. **三重身份裂变与白名单碰撞企图**：样本将包名设为知名开源项目 `com.simplemobiletools.smsmessenger`，桌面伪装为土耳其语音乐应用 `Mar Müzik`，无障碍服务却藏在商业远程客服软件命名空间 `com.rsupport.mvagent.Parrot` 下，企图利用部分安全策略对开源包名或 RSUPPORT 类前缀的宽松处理规避拦截；然而其签名证书直接暴露了开源混淆工具 `Obfuscapk` 默认测试密钥。
2. **极简 12 权限包裹完整隐蔽控屏链路**：放弃传统短信/通话权限声明，仅靠 `BIND_ACCESSIBILITY_SERVICE` 配合 `type_accessibility_overlay`（免 `SYSTEM_ALERT_WINDOW` 授权）、`virtual_display`、`mediaprojection_capture` 与 `keyguard_pin_check`，实现低噪音银行凭据窃取与远控接管。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + HSDR + 3B-Agent（可稳检 ✅）**：SG 一眼捕获“音乐应用 `Mar Müzik` 使用 `Obfuscapk` 默认测试证书签发 + 盗用 `SimpleMobileTools` 包名 + 内嵌 `rsupport` 无障碍手势/虚拟屏/录屏 10 项高危 API”的高置信异常，绝不被精简 12 项权限表象蒙蔽。
