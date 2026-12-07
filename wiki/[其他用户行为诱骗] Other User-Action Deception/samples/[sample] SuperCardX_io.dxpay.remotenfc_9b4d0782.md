---
title: "[sample] SuperCard X+ (com.rheyhrbhxjjdjeubdec.udbxhcard / 9b4d0782) 2025-08 基于开源NFCGate改造的HCE双向卡模拟中继木马逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "SuperCard X"
platform: Android
sha256: 9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430
package: "com.rheyhrbhxjjdjeubdec.udbxhcard"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9b4d0782f27576f1\\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip"
sample_on_disk: true
attack_surface: ["android_nfc_hce_relay", "android_package_install"]
coercion_mechanisms: ["nfc_tap_card_relay_lure", "desfire_forget_card_guidance"]
evasion_techniques: ["nfcgate_fork_weaponization", "packer_libjiagu_npmanager"]
solvable_layers: ["HSDR", "3B-Agent"]
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] SuperCard X+ (`com.rheyhrbhxjjdjeubdec.udbxhcard` / `9b4d0782`) 2025-08 基于开源 NFCGate 改造的 HCE 双向卡模拟中继木马逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **SuperCard X+ (2025-08-12 首发)** → [NGate 与 SuperCard X 近场 NFC 贴卡中继窃 PIN 案](../[事件]%20NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md) |
| 完整 SHA-256 | `9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430` |
| 包名 / SDK / 大小 | `com.rheyhrbhxjjdjeubdec.udbxhcard` / `minSdk=26 → targetSdk=34` / `5,663,563` 字节 |
| 桌面名 / 核心服务 | `SuperCard X+` ｜ 注册 `HostApduService`：`io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService` |
| 签名证书 | 键盘乱敲自签名：`CN=fhhd, OU=nfnde, O=ddf, L=xdf, ST=hhh, C=ttt` |
| 权限与 DEX 能力 | 13 项权限（`NFC`, `CHANGE_NFC_STATE`, `DOWNLOAD_WITHOUT_NOTIFICATION`, `REQUEST_INSTALL_PACKAGES`）；DEX 命中 `nfc_host_apdu`, `nfc_isodep_apdu`, `device_admin_reset_pwd`, `a11y_find_by_text` |
| 开源 NFCGate 实证资产 | `assets/html/desfire-info.en.html` (`2,363` B)：明文保留 NFCGate 原版 DESFire 读卡避障说明文档 |
| 本地落盘样本路径 | [9b4d0782...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b4d0782f27576f1/9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b4d0782f27576f1\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk`) |
| 本地加密归档包 | [9b4d0782...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip)（密码 `infected`） |

## 2. 开源 NFCGate 武器化改造与 `io.dxpay.remotenfc` HCE 中继实证

1. **铁证确认源自 NFCGate 开源项目二次武器化**：包内完整保留 `assets/html/desfire-info.en.html`，原文称：`"DESFire cards - Known Bugs: Android has a bug which interferes with DESFire cards, a popular card for payment systems. Once you hold a card to the device, this button will change to read 'Forget card'..."`，直接证明 SuperCard X+ 黑产租赁平台（MaaS）将学术界开源 NFCGate 重打包并商业化为 `io.dxpay.remotenfc` 远程中继工具。
2. **同时具备 Reader（受害者读卡端）与 HCE Emulator（钱骡刷卡端）双能力**：Manifest 显式声明 `HostApduService`（`io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`），DEX 同时调用 `nfc_isodep_apdu` 与 `nfc_host_apdu`，并具备静默下载权限 `DOWNLOAD_WITHOUT_NOTIFICATION` 与 `REQUEST_INSTALL_PACKAGES`，实现端到端实体银行卡 NFC 信号远程克隆盗刷。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + page-tagger + 3B-Agent（可稳检 ✅）**：SG 可基于“非系统/非持牌银行应用声明 `HostApduService` + 同时调用 `IsoDep` 透传 + 含 `remotenfc`/NFCGate 特征资产 + 随机键盘乱敲证书”一击标黑；端侧 Agent 同步阻断任何索要实体卡贴背验证与卡密输入的话术页面。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本经 libjiagu/npmanager 加固，dex 语义不可见，ui_pwd_hits 中的 password/login 等字符串无法作为页面层证据，按静态边界不得盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b4d0782f27576f1/9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk)

**实证复核摘要**：约 5.7MB 加固（libjiagu/npmanager）APK，权限与资产组合指向基于 NFC/HCE 的双向卡模拟中继，而非密码框或登录页诱导。因加壳导致 dex 语义不可见，本判仅达静态元数据与行为边界，NFC 中继行为待解包或运行时验证。

**本地磁盘实测证据锚点**：
- 含 assets/libjiagu.so 等 4 个加固库，packer_hits=['libjiagu','npmanager']，total_dex_bytes=6268572，likely_packed_or_zero_dex=true。
- 权限含 BIND_NFC_SERVICE、CHANGE_NFC_STATE、NFC 与 REQUEST_INSTALL_PACKAGES，资产含 assets/html/desfire-info.en.html，指向 NFC/HCE 中继而非网页凭据钓鱼。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 minimal_13_permissions_zero_a11y，但 ground_truth 的 a11y_and_perm_hits 含 AccessibilityService/AccessibilityNodeInfo，需复核是否加固壳残留或 MD 结论有误
- PACKED_OR_ZERO_DEX 标记成立：likely_packed_or_zero_dex=true，ui_pwd_hits 命中不足以证明存在密码框页面
<!-- CLAUDE_AUDIT_END -->
