---
title: "[sample] Android_BankBot_2026Mar_8Perms_ZeroA11y_TurkishFotograf_8166dfba（2026-03-24 土耳其BankBot免无障碍8权限投放器Fotoğraf：交付名Chrome.apk伪装相册+SDK 34+PackageInstaller会话装包）"
category: 密码框诱导
platform: Android
family: BankBot-Dropper-2026
sha256: 8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4
archive_sha256: 67e5bc65610b0f754b70c1d991a876b10634ac0d6663f7610bbfb423a39da333
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8166dfba7fd0b4ad\\8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_BankBot_2026Mar_8Perms_ZeroA11y_TurkishFotograf_8166dfba（2026-03-24 土耳其BankBot免无障碍8权限投放器Fotoğraf：交付名Chrome.apk伪装相册+SDK 34+PackageInstaller会话装包）

> **一句话画像**：**2026-03-24** 捕获的 **Android 14 (`SDK 34`) 仅 8 权限免无障碍银行木马投放器**（交付名 `Chrome.apk`，安装后改头换面为土耳其语 **`Fotoğraf`**“照片”，`com.android.s2rhhxh`）：Manifest 彻底**零无障碍、零设备管理**，仅申请 `REQUEST_INSTALL_PACKAGES` 与 `POST_NOTIFICATIONS` 等 8 项轻量权限，借助 **`PackageInstaller$Session`** 绕过 Android 14 受限设置投放二阶段银行覆盖木马，证书由自动化构建器按包名后缀动态签发（`CN=key_s2rhhxh`）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android/APK` / `BankBot-Dropper-2026` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Chrome.apk` / `2026-03-24` / `2,441,463` 字节 |
| 包名 / 显示名 / TargetSDK | `com.android.s2rhhxh` / `'Fotoğraf'` / `SDK 34` |
| 权限数 / 无障碍 / 设备管理 / VPN | `8` 项 / `a11y=0` / `admin=0` / `vpn=0` |
| 签名证书 Subject | `Common Name: key_s2rhhxh, Organizational Unit: Development, Organization: AndroidDev, Locality: City, State/Province: State, Country: US` |
| DEX 高危原语命中 | `a11y_find_by_text, package_installer_session` |
| 本地解包实体路径 | [8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8166dfba7fd0b4ad/8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8166dfba7fd0b4ad\8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk`) |
| 本地加密归档包（密码 `infected`） | [8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.zip`) |
| 挂载主事件档案 | [[[事件] 2026巴西Itaú企业银行与S.A.C优化页借未知来源Session与单按钮向导诱开无障碍窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **交付名 `Chrome.apk` vs 桌面名 `Fotoğraf` vs 伪系统包 `com.android.s2rhhxh` 三重身份分裂**：同时具备极简 8 权限与自动随机证书（`CN=key_<pkg_suffix>`），代表 2026 年主流“零无障碍 Session 投放器 -> 二阶段银行覆盖”两段式抗受限设置架构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_package_installer_session_dropper, android_zero_a11y_8perm_banker_loader`
  - 诱导/胁迫机制：`chrome_download_to_turkish_photo_fotograf_lure`
  - 规避与对抗特征：`minimal_8_permissions_android14_sdk34, zero_accessibility_manifest_declaration, auto_generated_cn_key_s2rhhxh_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出非系统签名的 `com.android.*` 随机包名 + `CN=key_*` 自动化证书 + 仅 8 权限却直指 `PackageInstaller$Session` 装包。
  - **HSDR（高敏行为识别）**：实时阻断“照片/Chrome”轻量应用通过 `PackageInstaller$Session` 释放含无障碍与银行覆盖层的二阶段 APK。
  - **3B-Agent**：在未知来源安装授权弹窗揭示外层下载名与真实安装名不符的欺骗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,207,204 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8166dfba7fd0b4ad/8166dfba7fd0b4ad44c8bc91cc0e98fa06b8912e3fca2093900eb58ba79d22d4.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,207,204 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, REQUEST_INSTALL_PACKAGES, SYSTEM_ALERT_WINDOW，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,207,204 字节），packer_hits 为空，AndroidManifest 声明 8 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, REQUEST_INSTALL_PACKAGES, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
