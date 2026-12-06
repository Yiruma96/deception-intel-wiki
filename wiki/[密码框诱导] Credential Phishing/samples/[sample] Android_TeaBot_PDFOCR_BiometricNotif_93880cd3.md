---
title: "[sample] Android_TeaBot_PDFOCR_BiometricNotif_93880cd3（TeaBot/Anatsa假PDF文字识别插件：南京NP证书+生物识别+锁屏PIN+通知监听+无障碍五维窃密）"
category: 密码框诱导
platform: Android
family: TeaBot-Anatsa
sha256: 93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\93880cd38abffa10\93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - android_pdf_addon_banking_trojan
  - android_biometric_and_notif_a11y_theft
coercion_mechanisms:
  - fake_pdf_text_recognition_addon_lure
evasion_techniques:
  - nanjing_np_manager_cert_17_perms
  - combined_biometric_pin_notif_session_a11y
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] Android_TeaBot_PDFOCR_BiometricNotif_93880cd3（TeaBot/Anatsa假PDF文字识别插件：南京NP证书+生物识别+锁屏PIN+通知监听+无障碍五维窃密）

> **一句话画像**：伪装为 **`PDF Text Recognition: Add-On`** 的 `TeaBot / Anatsa` 17 权限实样（`com.obckaliva.ebnxvikzi`，NP 南京默认证书）：以极低权限轮廓同步集成 `a11y_window_content`、`biometric_prompt`、`keyguard_pin_check`、`notif_listener_jump` 与 `package_installer_session` 五维金融凭证收割与反受限设置能力。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `TeaBot-Anatsa` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.apk` / `2025-2026` / `3,875,576` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.obckaliva.ebnxvikzi` / `PDF Text Recognition: Add-On` / `SDK 28` / `17 项` |
| 签名证书 / DEX 能力命中 | `Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国` / `a11y_find_by_text, a11y_window_content, biometric_prompt, keyguard_pin_check, notif_listener_jump, package_installer_session` |
| 本地解包实体路径 | [93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/93880cd38abffa10/93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\93880cd38abffa10\93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\93880cd38abffa10e753c17ae7c14f0833356cba601bd1a3d3998859f47c900f.zip`) |
| 挂载主事件档案 | [[[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马]] |

## 2. 实际攻击手法与静态逆向实证

- **17 权限五维金融劫持实证**：与同库 `QR Code Scanner: Add-On` 印证 Anatsa/TeaBot 高频采用“办公效率 Add-On”低敏感马甲通过商店初审。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_pdf_addon_banking_trojan, android_biometric_and_notif_a11y_theft`
  - 诱导/胁迫机制：`fake_pdf_text_recognition_addon_lure`
  - 规避与对抗特征：`nanjing_np_manager_cert_17_perms, combined_biometric_pin_notif_session_a11y`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
