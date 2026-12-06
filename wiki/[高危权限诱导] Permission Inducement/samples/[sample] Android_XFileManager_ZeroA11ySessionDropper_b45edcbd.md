---
title: "[sample] Android_XFileManager_ZeroA11ySessionDropper_b45edcbd（X-File Manager 17权限零无障碍Session投放器：伪Google Inc.证书+多语种隐私保险箱诱饵）"
category: 高危权限诱导
platform: Android
family: SessionDropper-Anatsa
sha256: b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b45edcbdfe9ad1a1\b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_package_installer_session_dropper
  - zero_accessibility_stage1_dropper
coercion_mechanisms:
  - multilingual_file_manager_safe_folder_lure
evasion_techniques:
  - zero_a11y_17_perms_sdk32
  - forged_google_inc_cert_plus_package_session
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_XFileManager_ZeroA11ySessionDropper_b45edcbd（X-File Manager 17权限零无障碍Session投放器：伪Google Inc.证书+多语种隐私保险箱诱饵）

> **一句话画像**：11.8 MB 多语种文件管理器马甲 `X-File Manager`（`com.victorsoftice.llc`，17 权限，SDK 32，零无障碍，伪造 `O=Google Inc.` 证书）：提供完整日/越/韩/英多语种“安全文件夹”界面麻痹用户，底层通过 `package_installer_session` 与 `dynamic_dex_loader` 静默投放二阶段银行窃密体。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SessionDropper-Anatsa` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk` / `2025-2026` / `11,883,034` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.victorsoftice.llc` / `X-File Manager` / `SDK 32` / `17 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/` / `a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface` |
| 本地解包实体路径 | [b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b45edcbdfe9ad1a1/b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b45edcbdfe9ad1a1\b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b45edcbdfe9ad1a1990d723dca4405014a4fa1c578b75799219a4298b16175de.zip`) |
| 挂载主事件档案 | [[[事件] TeaBot与Anatsa官方商店多阶段Dropper绕过受限设置木马]] |

## 2. 实际攻击手法与静态逆向实证

- **多语种精良工具界面 + 伪 Google 签名**：印证 `SG` 对“非 Google 包名却持伪造 `O=Google Inc.` 签名 + `PackageInstaller.Session`”组合的极高拦截价值。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, zero_accessibility_stage1_dropper`
  - 诱导/胁迫机制：`multilingual_file_manager_safe_folder_lure`
  - 规避与对抗特征：`zero_a11y_17_perms_sdk32, forged_google_inc_cert_plus_package_session`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
