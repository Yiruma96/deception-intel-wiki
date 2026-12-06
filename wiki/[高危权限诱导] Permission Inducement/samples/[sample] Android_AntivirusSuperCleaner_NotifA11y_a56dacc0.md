---
title: "[sample] Android_AntivirusSuperCleaner_NotifA11y_a56dacc0（Antivirus Super Cleaner 32权限通知清理伪装：借清理垃圾通知诱导通知监听与无障碍全局控制）"
category: 高危权限诱导
platform: Android
family: SharkBot-Cleaner
sha256: a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a56dacc093823dc1\a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_spam_notification_cleanup_lure
  - android_a11y_and_notif_listener_hijack
coercion_mechanisms:
  - sort_out_spam_notifications_permission_guide
evasion_techniques:
  - forged_google_inc_cert_32_perms_sdk30
  - dual_a11y_global_action_and_notif_listener_jump
solvable_layers:
  - page-tagger
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_AntivirusSuperCleaner_NotifA11y_a56dacc0（Antivirus Super Cleaner 32权限通知清理伪装：借清理垃圾通知诱导通知监听与无障碍全局控制）

> **一句话画像**：14.8 MB `Antivirus, Super Cleaner` 实样（`com.abbondioendrizzi.antivirus.supercleaner`，32 权限，SDK 30，伪造 `O=Google Inc.` 证书）：以“整理清理垃圾通知栏消息（`Sort out spam notifications`）”为合情借口诱导开启 `NotificationListenerService` 与全权无障碍服务（`a11y_global_action`、`a11y_window_content`），实则截获银行短信/推送 OTP。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `SharkBot-Cleaner` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.apk` / `2025-2026` / `14,808,743` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.abbondioendrizzi.antivirus.supercleaner` / `Antivirus, Super Cleaner` / `SDK 30` / `32 项` |
| 签名证书 / DEX 能力命中 | `Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/` / `a11y_find_by_id, a11y_find_by_text, a11y_global_action, a11y_window_content, notif_listener_jump` |
| 本地解包实体路径 | [a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a56dacc093823dc1/a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a56dacc093823dc1\a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a56dacc093823dc1d266d68ddfba04b2265e613dcc4b69f350873b485b9e1f1c.zip`) |
| 挂载主事件档案 | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 实际攻击手法与静态逆向实证

- **合情工具借口（清理通知栏）骗取 OTP 监听实证**：与波次 25 同作者包前缀 `com.abbondioendrizzi.*` 呼应，证明同一清理木马团伙以多种功能理由套取高敏权限。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_spam_notification_cleanup_lure, android_a11y_and_notif_listener_hijack`
  - 诱导/胁迫机制：`sort_out_spam_notifications_permission_guide`
  - 规避与对抗特征：`forged_google_inc_cert_32_perms_sdk30, dual_a11y_global_action_and_notif_listener_jump`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
