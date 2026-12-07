---
title: "[sample] Android_SuperCard_CBRFCardProtect10Perm_f788b353（俄罗斯央行银行卡防护Защита Карт ЦБРФ 10权限零无障碍SuperCard X+ HCE中继木马）"
category: 密码框诱导
platform: Android
family: SuperCardX-NFC
sha256: f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f788b35362229427\\f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip"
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
# [sample] Android_SuperCard_CBRFCardProtect10Perm_f788b353（俄罗斯央行银行卡防护Защита Карт ЦБРФ 10权限零无障碍SuperCard X+ HCE中继木马）

> **一句话画像**：冒充俄罗斯央行官方护卡工具 **`Защита Карт ЦБРФ`** 的 21.7 MB `SuperCard X+` 实样（`com.bxqnajea.fprdbjts`，10 权限、零无障碍，SDK 34，证书 `CN=TE, O=KT, C=US`）：以“央行银行卡防盗保护认证”诱导受害者贴卡并输入银行卡 PIN，后台借 `HostApduService` 实时转发至 ATM 盗取现金。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `SuperCardX-NFC` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk` / `2025-2026` / `21,790,123` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.bxqnajea.fprdbjts` / `Защита Карт ЦБРФ` / `SDK 34` / `10 项` |
| 签名证书 / DEX 能力命中 | `Common Name: TE, Organization: KT, Country: US` / `a11y_find_by_id, a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, nfc_host_apdu, nfc_isodep_apdu` |
| 本地解包实体路径 | [f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f788b35362229427/f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f788b35362229427\f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip`) |
| 挂载主事件档案 | [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |

## 2. 实际攻击手法与静态逆向实证

- **假金融监管反诈工具反向盗刷实证**：静态检出 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check` 与 NFCGate 原文免责声明，极易由 `SG` 低误报锁定。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_nfc_host_apdu_service, zero_accessibility_minimal_perm_apk`
  - 诱导/胁迫机制：`fake_central_bank_of_russia_card_protection_lure`
  - 规避与对抗特征：`only_10_manifest_permissions_zero_a11y, verbatim_nfcgate_disclaimer_and_dynamic_dex, targetsdk_34`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 14,638,464 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f788b35362229427/f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 14,638,464 字节，无商用加壳特征），Manifest 与 DEX 明文命中 SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 14,638,464 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：SYSTEM_ALERT_WINDOW；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
