---
title: "[sample] APT_Bahamut_SecureVPN_FlagSecure_a7129007（Bahamut APT 30.4MB假SECURE VPN：AOSP测试密钥+无障碍+VPN+FLAG_SECURE探测+设置页文字引导）"
category: APT攻击
platform: Android
family: Bahamut-APT
sha256: a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a71290070f826292\a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - apt_trojanized_vpn_espionage
  - android_accessibility_and_vpn_dual_abuse
coercion_mechanisms:
  - free_secure_vpn_step_by_step_settings_text_guide
evasion_techniques:
  - 30_4mb_vpn_repack_leaked_aosp_test_key
  - flag_secure_check_plus_dynamic_dex_loader
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] APT_Bahamut_SecureVPN_FlagSecure_a7129007（Bahamut APT 30.4MB假SECURE VPN：AOSP测试密钥+无障碍+VPN+FLAG_SECURE探测+设置页文字引导）

> **一句话画像**：30.4 MB **Bahamut APT** `SECURE VPN` 间谍实样（`com.secure.vpn`，19 权限，SDK 29，泄露 AOSP 测试密钥签名）：内置分步设置指引文案（`In most Android devices, open Android's Setting...`），并发申请 `VpnService` 与 `AccessibilityService`，静态同时命中 `flag_secure_check`、`keyguard_pin_check`、`dynamic_dex_loader` 与 `a11y_window_content` 定向窃听加密聊天。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Android` / `Bahamut-APT` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk` / `2025-2026` / `30,473,643` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.secure.vpn` / `SECURE VPN` / `SDK 29` / `19 项` |
| 签名证书 / DEX 能力命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `a11y_find_by_id, a11y_find_by_text, a11y_window_content, dynamic_dex_loader, flag_secure_check, keyguard_pin_check` |
| 本地解包实体路径 | [a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a71290070f826292/a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a71290070f826292\a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a71290070f826292c0ce907f21280e46cb4b800163ca3b81301c75710387ff1b.zip`) |
| 挂载主事件档案 | [[[APT] Bahamut组织重打包OpenVPN与AnchorFree植入MasterAccessibilityService安卓间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **19 权限极简 APT VPN + `FLAG_SECURE` 检测实证**：针对受防截屏保护的通讯与金融界面主动探测 `FLAG_SECURE` 状态并结合无障碍节点树绕过截屏限制。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_trojanized_vpn_espionage, android_accessibility_and_vpn_dual_abuse`
  - 诱导/胁迫机制：`free_secure_vpn_step_by_step_settings_text_guide`
  - 规避与对抗特征：`30_4mb_vpn_repack_leaked_aosp_test_key, flag_secure_check_plus_dynamic_dex_loader`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
