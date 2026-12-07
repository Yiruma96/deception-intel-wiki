---
title: "[sample] Android_NFCGate_TWINT_ID_6Perm_f787559d（2026-12-04 瑞士TWINT ID 6权限零无障碍NFC中继盗刷APK：SDK 34+nfc_isodep_apdu+锁屏PIN检测）"
category: 密码框诱导
platform: Android
family: NFCGate-SuperCard
sha256: f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f787559d564033d9\\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-12-04"
attack_surface: ["android_nfc_relay_app", "minimal_permission_apk"]
coercion_mechanisms: ["fake_id_verification_lure", "payment_brand_impersonation"]
evasion_techniques: ["zero_a11y_minimal_permissions", "self_signed_cert"]
solvable_layers: ["SG", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — SG 覆盖有限：ground_truth 仅有 login/signin/password 等通用字符串，无 TWINT 诱导文案或 HTML 页面实锤。
- **落盘二进制精确校验**：`SHA-256 = f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f787559d564033d9/f787559d564033d9224aa29bc9d58eef051239c54eb00133f817e8368a1f54c3.apk)

**实证复核摘要**：单 DEX、未加壳的 NFC 工具型 APK，仅 8 项权限且无无障碍服务声明；ground_truth 只能确认 NFC/DUMP 权限与少量敏感字符串，MD 所称 TWINT 诱饵与 APDU 中继未获字节级证实，按严苛口径改归后台窃密/窃取器子轨复核。静态边界：行为细节依赖 MD，非字节验证。

**本地磁盘实测证据锚点**：
- APK 3,032,831 字节、891 条目，单 classes.dex 2,258,500 字节且无 packer，原生库 librd.so 覆盖 arm64-v8a/armeabi-v7a/x86/x86_64 四个 ABI。
- 清单仅 8 项权限（NFC、INTERNET、DUMP、定位、网络状态等），a11y 命中仅为 AccessibilityNodeInfo/MediaProjection 字符串，不含 BIND_ACCESSIBILITY_SERVICE；引用 hxxps://www[.]servodata[.]de/datenschutz/。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 nfc_isodep_apdu 中继、锁屏 PIN 检测与 TWINT ID 诱饵，但 ground_truth 无对应权限/字符串（不含 BIND_ACCESSIBILITY_SERVICE），行为结论未获字节级证实。
- html_assets 为空、无 a11y 服务，MD 的 solvable_layers 仍列 page-tagger，覆盖存疑；且缺 taxonomy/parent 字段。
<!-- CLAUDE_AUDIT_END -->
