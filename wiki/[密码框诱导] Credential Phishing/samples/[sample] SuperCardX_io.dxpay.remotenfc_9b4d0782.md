---
title: "[sample] SuperCard X+ (com.rheyhrbhxjjdjeubdec.udbxhcard / 9b4d0782) 2025-08 基于开源NFCGate改造的HCE双向卡模拟中继木马逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "SuperCard X"
platform: "Android"
sha256: "9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430"
package: "com.rheyhrbhxjjdjeubdec.udbxhcard"
parent_event: "../[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b4d0782f27576f1\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip"
sample_on_disk: true
attack_surface: ["android_nfc_hce_relay", "android_nfc_isodep_relay", "android_package_install"]
coercion_mechanisms: ["nfc_tap_card_relay_lure", "desfire_forget_card_guidance", "stage_update_install"]
evasion_techniques: ["nfcgate_opensource_fork_weaponization", "minimal_13_permissions_zero_a11y", "android14_target_sdk34", "random_cert_fields"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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
