---
title: "[sample] Android_NFCGate_TWINT_ID_6Perm_f787559d（2026-12-04 瑞士TWINT ID 6权限零无障碍NFC中继盗刷APK：SDK 34+nfc_isodep_apdu+锁屏PIN检测）"
category: 密码框诱导
platform: Android
family: NFCGate-SuperCard
sha256: f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f787559d564033d9\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-04"
attack_surface:
  - android_nfc_hce_relay_pin_theft
  - zero_accessibility_minimal_perm_apk
coercion_mechanisms:
  - fake_swiss_twint_id_card_verification_lure
evasion_techniques:
  - only_6_manifest_permissions_zero_a11y
  - targetsdk_34_nfc_isodep_apdu_relay
  - german_kartenservice_self_signed_cert
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] Android_NFCGate_TWINT_ID_6Perm_f787559d（2026-12-04 瑞士TWINT ID 6权限零无障碍NFC中继盗刷APK：SDK 34+nfc_isodep_apdu+锁屏PIN检测）

> **一句话画像**：**2026-12-04** 最新在野捕获的瑞士移动支付仿冒样本 **`TWINT ID`**（`com.feldmann.tasche.b8a5fc`，`targetSdk=34`，仅 **6 项权限**、**零 `AccessibilityService`**）：以德语文案 `TWINT ID wird von TWINT AG bereitgestellt` 诱骗将实体银行卡贴近手机背部并输入 PIN，底层调用 `nfc_isodep_apdu` 与 `keyguard_pin_check` 中继刷卡，证书伪造为 `CN=Kartenpruefung, O=Kartenservice, C=DE`。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Android` / `NFCGate-SuperCard` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `twint-id.apk` / `2026-12-04` / `3,032,831` 字节 |
| 包名 / 显示名 / SDK / 权限数 | `com.feldmann.tasche.b8a5fc` / `TWINT ID` / `SDK 34` / `6 项` |
| 签名证书 / BadPack / DEX 命中 | `Common Name: Kartenpruefung, Organization: Kartenservice, Country: DE` / `badpack=False` / `a11y_find_by_text, keyguard_pin_check, nfc_isodep_apdu` |
| 本地解包实体路径 | [f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f787559d564033d9/f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f787559d564033d9\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip`) |
| 挂载主事件档案 | [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |

## 2. 实际攻击手法与静态逆向实证

- **6 权限零无障碍 NFC 中继最新实证（2026-12-04）**：完全不申请无障碍权限、不触碰受限设置拦截，仅靠 6 项常规/NFC 权限即可完成物理卡片 APDU 中继与 PIN 窃取，强验证 `page-tagger`（假银行卡核验/贴卡引导 UI）+ `SG`（非官方签名 + NFC APDU 协议特征）协同必要性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`android_nfc_hce_relay_pin_theft, zero_accessibility_minimal_perm_apk`
  - 诱导/胁迫机制：`fake_swiss_twint_id_card_verification_lure`
  - 规避与对抗特征：`only_6_manifest_permissions_zero_a11y, targetsdk_34_nfc_isodep_apdu_relay, german_kartenservice_self_signed_cert`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
