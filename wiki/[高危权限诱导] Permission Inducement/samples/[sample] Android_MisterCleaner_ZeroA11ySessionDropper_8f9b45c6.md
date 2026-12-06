---
title: "[sample] Android_MisterCleaner_ZeroA11ySessionDropper_8f9b45c6（Mister Phone Cleaner 21权限零无障碍Session投放器：PackageInstaller绕受限设置+动态DEX）"
category: 高危权限诱导
platform: Android
family: SessionDropper-Anatsa
sha256: 8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f9b45c674d016ac\8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_package_installer_session_dropper
  - zero_accessibility_stage1_dropper
coercion_mechanisms:
  - fake_phone_cleaner_utility_disguise
evasion_techniques:
  - zero_a11y_21_perms_sdk30
  - package_installer_session_plus_dynamic_dex_loader
  - country_xx_self_signed_cert
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_MisterCleaner_ZeroA11ySessionDropper_8f9b45c6（Mister Phone Cleaner 21权限零无障碍Session投放器：PackageInstaller绕受限设置+动态DEX）

> **一句话画像**：伪装清理工具 `Mister Phone Cleaner`（`com.mbkristine8.cleanmaster`，21 权限，SDK 30，证书 `CN=Kristine Soft, C=XX`）的零无障碍一阶段投放器：Manifest 不申请无障碍权限以躲过商店审核，内嵌 `package_installer_session`、`dynamic_dex_loader` 与 `webview_js_interface` 绕过 Android 13+ 受限设置投放二阶段银行木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SessionDropper-Anatsa` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk` / `2025-2026` / `3,719,441` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.mbkristine8.cleanmaster` / `Mister Phone Cleaner` / `SDK 30` / `21 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Kristine Soft, Country: XX` / `dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地解包实体路径 | [8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f9b45c674d016ac/8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f9b45c674d016ac\8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8f9b45c674d016ac6d7d48556408206c8e20a292d555ad64143718504ad55e13.zip`) |
| 挂载主事件档案 | [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |

## 2. 实际攻击手法与静态逆向实证

- **零无障碍清理马甲 Session 投放器实证**：与同波 `b45edcbd`（文件管理）、`c2d2a636`（WiFi 扫码）组成典型三类高频工具壳投放器对照。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, zero_accessibility_stage1_dropper`
  - 诱导/胁迫机制：`fake_phone_cleaner_utility_disguise`
  - 规避与对抗特征：`zero_a11y_21_perms_sdk30, package_installer_session_plus_dynamic_dex_loader, country_xx_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
