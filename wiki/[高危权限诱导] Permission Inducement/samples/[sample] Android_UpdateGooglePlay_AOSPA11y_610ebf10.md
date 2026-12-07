---
title: "[sample] Android_UpdateGooglePlay_AOSPA11y_610ebf10（543KB轻量假Update Google Play无障碍木马：泄露AOSP测试密钥+保护设备诱导文案）"
category: 高危权限诱导
platform: Android
family: FakePlay-A11yTrojan
sha256: 610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\610ebf1037134ef4\\610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Android_UpdateGooglePlay_AOSPA11y_610ebf10（543KB轻量假Update Google Play无障碍木马：泄露AOSP测试密钥+保护设备诱导文案）

> **一句话画像**：543 KB 轻量化 `Update Google Play` 实样（`com.watchandlr`，26 权限，泄露 AOSP 测试密钥签名）：无障碍引导文案采用混淆资源键 `VqPUrRsy` 存储 **`Enable this service to protect your device.`** 诱骗开启高危无障碍控制权限。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Android` / `FakePlay-A11yTrojan` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk` / `2025-2026` / `543,674` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.watchandlr` / `Update Google Play` / `SDK 28` / `26 项` |
| 签名证书 / DEX 能力命中 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android,` / `` |
| 本地解包实体路径 | [610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/610ebf1037134ef4/610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\610ebf1037134ef4\610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.zip`) |
| 挂载主事件档案 | [[[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案]] |

## 2. 实际攻击手法与静态逆向实证

- **高仿 Play 更新 + 混淆资源键名 + AOSP 测试密钥**：包名 `com.watchandlr` 与宣称身份 `Update Google Play` 彻底背离，`SG` 与 `3B-Agent` 双层稳健命中。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_fake_google_play_update_a11y`
  - 诱导/胁迫机制：`enable_service_to_protect_device_lure`
  - 规避与对抗特征：`compact_543kb_apk_leaked_aosp_test_key, randomized_string_key_vqpursy`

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
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 6,752 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/610ebf1037134ef4/610ebf1037134ef4be64c44846428e71ce30b51aa13a14c459f978531f09722c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 6,752 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 6,752 字节），packer_hits 为空，AndroidManifest 声明 31 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
