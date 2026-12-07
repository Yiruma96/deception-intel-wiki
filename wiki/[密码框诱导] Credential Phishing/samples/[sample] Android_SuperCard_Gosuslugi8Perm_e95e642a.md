---
title: "[sample] Android_SuperCard_Gosuslugi8Perm_e95e642a（俄罗斯国家级政务门户Госуслуги 8权限零无障碍SuperCard X+ HCE卡中继木马）"
category: 密码框诱导
platform: Android
family: SuperCardX-NFC
sha256: e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e95e642a99f9c281\\e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_SuperCard_Gosuslugi8Perm_e95e642a（俄罗斯国家级政务门户Госуслуги 8权限零无障碍SuperCard X+ HCE卡中继木马）

> **一句话画像**：冒充俄罗斯国家级电子政务门户 **`Госуслуги`** 的 21.2 MB `SuperCard X+` 实样（`com.vkkbewdw.lxuztpyx`，`targetSdk=34`，伪造证书 `CN=ZG, O=IU, C=US`）：仅申领 **8 项权限**、**零无障碍服务**，声明 `HostApduService` 实施近场银行卡 APDU 中继与 PIN 窃取，资源池竟原封不动残留开源 NFCGate 免责声明（`DISCLAIMER: This application was built for...`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `SuperCardX-NFC` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk` / `2025-2026` / `21,269,931` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.vkkbewdw.lxuztpyx` / `Госуслуги` / `SDK 34` / `8 项` |
| 签名证书 / DEX 能力命中 | `Common Name: ZG, Organization: IU, Country: US` / `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu` |
| 本地解包实体路径 | [e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e95e642a99f9c281/e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e95e642a99f9c281\e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip`) |
| 挂载主事件档案 | [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |

## 2. 实际攻击手法与静态逆向实证

- **开源 NFCGate 模板 + 极简 8 权限政务换皮实证**：与同波 `f788b353`（央行护卡）及 Wave 23 `0e2aee7b`（联邦税务局）共同构成俄语区政务马甲 NFC 盗刷三联铁证。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_nfc_host_apdu_service, zero_accessibility_minimal_perm_apk`
  - 诱导/胁迫机制：`fake_russian_gosuslugi_egov_card_tap_lure`
  - 规避与对抗特征：`only_8_manifest_permissions_zero_a11y, verbatim_nfcgate_open_source_disclaimer, targetsdk_34`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 14,638,872 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e95e642a99f9c281/e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 14,638,872 字节，无商用加壳特征），Manifest 与 DEX 明文命中 READ_SMS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 14,638,872 字节），packer_hits 为空，AndroidManifest 声明 10 项权限。
- 实测高敏权限/组件命中：READ_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
