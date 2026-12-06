---
title: "[sample] Android_WiFiQRScanner_SDK33SessionDropper_c2d2a636（WiFi QrCode Password scanner 16权限SDK 33零无障碍Session投放器：伪Google Inc.证书）"
category: 高危权限诱导
platform: Android
family: SessionDropper-Anatsa
sha256: c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2d2a636a84eba96\c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_sdk33_package_installer_session_dropper
  - zero_accessibility_stage1_dropper
coercion_mechanisms:
  - fake_wifi_qrcode_password_scanner_utility
evasion_techniques:
  - only_16_perms_zero_a11y_targetsdk_33
  - forged_google_inc_cert_and_dynamic_dex
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_WiFiQRScanner_SDK33SessionDropper_c2d2a636（WiFi QrCode Password scanner 16权限SDK 33零无障碍Session投放器：伪Google Inc.证书）

> **一句话画像**：15.1 MB 面向 **Android 13（`targetSdk=33`）** 的 `WiFi QrCode Password scanner` 零无障碍投放器（`com.apputils.wifiqrcode`，仅 16 权限，伪造 `O=Google Inc.` 证书）：专门针对 Android 13 受限设置收紧，借 `package_installer_session` + `dynamic_dex_loader` + `webview_js_interface` 完成分阶段载荷投递。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SessionDropper-Anatsa` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk` / `2025-2026` / `15,164,681` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.apputils.wifiqrcode` / `WiFi QrCode Password scanner` / `SDK 33` / `16 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/` / `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地解包实体路径 | [c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c2d2a636a84eba96/c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2d2a636a84eba96\c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2d2a636a84eba961d7c31da2fd7a2d87868935b57833093e376dc5816b4d2e1.zip`) |
| 挂载主事件档案 | [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |

## 2. 实际攻击手法与静态逆向实证

- **Android 13 时代 16 权限无声投放范本**：静态无任何无障碍风险声明，却完整具备绕过受限设置的会话式安装与动态代码加载链。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_sdk33_package_installer_session_dropper, zero_accessibility_stage1_dropper`
  - 诱导/胁迫机制：`fake_wifi_qrcode_password_scanner_utility`
  - 规避与对抗特征：`only_16_perms_zero_a11y_targetsdk_33, forged_google_inc_cert_and_dynamic_dex`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
