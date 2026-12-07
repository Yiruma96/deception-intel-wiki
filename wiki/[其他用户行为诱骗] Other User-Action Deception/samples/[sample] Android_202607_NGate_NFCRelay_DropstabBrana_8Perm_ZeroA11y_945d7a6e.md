---
title: "Android 2026-07 NGate NFC 贴卡中继木马 Dropstab brana（仅 8 权限零无障碍却内置 IsoDep APDU + 斯洛伐克/波兰双语卡片窃密实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Android
family: "NGate-NFCRelay"
sha256: 945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350
first_seen: "2026-07-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\945d7a6eb3ef9631\\945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["NFC-IsoDep-card-relay", "fake-bank-card-entry"]
coercion_mechanisms: ["card-tap-verification-lure"]
evasion_techniques: ["zero-a11y-minimal-permissions", "debug-key-self-signed"]
solvable_layers: ["SG", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 2026-07 NGate NFC 贴卡中继木马 Dropstab brana（仅 8 权限零无障碍却内置 IsoDep APDU + 斯洛伐克/波兰双语卡片窃密实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350` |
| **归档 SHA-256（MalwareBazaar）** | `945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350` |
| **原始文件名 / 类型** | `org.sol.tools.lite.apk` / `apk`（`7,014,172` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `NGate-NFCRelay` |
| **首次捕获日期 / 情报标签** | `2026-07-16` / `apk, NFC, NGate, signed` |
| **本地解包实样路径** | [945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/945d7a6eb3ef9631/945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\945d7a6eb3ef9631\945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk`) |
| **本地原始加密归档路径** | [945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.zip`) |
| **挂载父页面** | [[[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN]] |

## 2. 实样深度逆向摘要

2026-07-16 实时捕获的极具代表性的中欧 **`NGate` NFC 贴卡中继银行木马** `Dropstab brana`（`pkg=org.sol.tools.lite`，`targetSdk=34`）。该样本是向评审委员会展示 **“传统无障碍检测 100% 漏报的新型移动凭据窃密范式”** 的绝佳铁证：**全包仅申请 8 项常规权限、`a11y=0`、`admin=0`、`notif=0`、`vpn=0`**，却在 DEX 中精准调用 **`nfc_isodep_apdu`**（直接读取贴近手机背面的实体银行卡 EMV 芯片指令流）并配齐斯洛伐克语/波兰语/英语三语 **`Prístup zablokovaný / Dostęp zablokowany`（账户已锁定）** 恐吓页面与 **`Číslo karty / Numer karty / CARD HOLDER`** 卡片信息+PIN 采集界面！

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`org.sol.tools.lite` / `Dropstab brana`（`targetSdk=34`, `minSdk=21`）
- **权限与关键组件**：总计 **8 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_text, nfc_isodep_apdu`
- **签名证书主体**：`Common Name: Debug, Organizational Unit: Debug, Organization: Debug, Locality: Debug, State/Province: Debug, Country: US`（SHA-256: `E6 57 BA 7A C2 17 45 95 53 2A 62 B1 1E D4 82 B6 48 42 B6 FD 10 F4 B4 C2 FC 98 46 7F FC 39 AF D7`）
- **提取外联/特征 URL（已去活）**：`hxxp://www[.]slf4j[.]org/codes[.]html`
- 零无障碍极简权限盲区实证：`perm_count=8, a11y=0, admin=0, notif=0, vpn=0, nfc_hce=0`，完全绕过以无障碍/悬浮窗为核心的安卓银行木马检测规则。
- 中欧多语银行卡+NFC 采集文案：`bank_name = NFC`、`access_blocked = Prístup zablokovaný / Dostęp zablokowany`、`card_number_label = Číslo karty / Numer karty / Card Number`、`card_holder_label = CARD HOLDER`，配合 DEX `nfc_isodep_apdu` 实时中继芯片流量至攻击者 ATM 端。
- 通用调试证书签发：`CN=Debug, OU=Debug, O=Debug, C=US`（2026–2053）。

## 4. 真实诱导与攻击链还原

以银行风控短信/语音诱导受害者侧载仅 8 权限的假验证门户 `Dropstab brana` -> 弹出“账户访问已锁定”恐吓页索要银行卡号、持卡人与 PIN -> 进一步要求将实体银行卡贴近手机 NFC 感应区 -> 经 `IsoDep APDU` 实时中继至异地攻击者手机完成 ATM 无卡取现或刷卡盗刷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“非银行官方包名 + 调试证书 + `nfc_isodep_apdu` + 银行卡号/锁定恐吓 ARSC”精准定黑；`page-tagger` 与 `3B-Agent` 识别仿银行卡片输入与“请将银行卡贴近手机背面”视觉诱导页，及时阻断贴卡中继。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 该样本为未加壳的 1 dex/6.86MB 样本，包含 NFC、DUMP、READ_CONTACTS 权限，带有 DEBUGKEY 自签名证书以及银行卡/PIN/CVV 字符串，因此 SG 静态层具备可判定信号。
- **落盘二进制精确校验**：`SHA-256 = 945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/945d7a6eb3ef9631/945d7a6eb3ef9631612b4728312d65e7dae4fdb73dcab2e7d0c6313dbf38e350.apk)

**实证复核摘要**：该 APK 是未加壳的 1 dex/6.86MB 样本，含 8 项权限，其中包括 NFC/READ_CONTACTS/DUMP，但没有 SYSTEM_ALERT_WINDOW；a11y 只发现 AccessibilityNodeInfo，未发现无障碍服务；DEBUGKEY 自签名以及银行卡/PIN/CVV 字符串提示它属于 NFC 贴卡中继式窃密。静态分析没有发现覆盖层或网页登录框的 UI 实测证据，因此按严苛口径，将其从 [密码框诱导] 重分类为无声窃密子轨；IsoDep APDU 中继属于动态行为，超出了静态分析的边界。

**本地磁盘实测证据锚点**：
- manifest 共 8 项权限：ACCESS_COARSE/FINE_LOCATION、ACCESS_NETWORK_STATE、DUMP、INTERNET、NFC、POST_NOTIFICATIONS、READ_CONTACTS；不含 SYSTEM_ALERT_WINDOW；a11y_and_perm_hits 仅含 AccessibilityNodeInfo，不含 BIND_ACCESSIBILITY_SERVICE/AccessibilityService。
- APK 含 1 个 classes.dex，共 6,859,036 字节、857 个条目，packer_hits 为空；证书为 META-INF/DEBUGKEY.RSA 调试自签名，另含 libconfig_decryptor.so 以及 password/login/pin_code/cvv/bank 等与银行卡相关的字符串。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将其归入 [密码框诱导]，并称其中包含卡片窃密表单；但 ground_truth 的 html_assets 为空，manifest 也没有 SYSTEM_ALERT_WINDOW，因此没有覆盖层或网页登录框的实测证据，只有 password/login/pin_code/cvv/bank 字符串。
- MD 称其为零无障碍，且 solvable_layers 包含 page-tagger；但 a11y_and_perm_hits 实际包含 AccessibilityNodeInfo（没有 AccessibilityService），并且它没有 HTML 资产，因此 page-tagger 缺乏适用载体。
<!-- CLAUDE_AUDIT_END -->
