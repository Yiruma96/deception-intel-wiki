---
title: "[sample] NGate (com.ghostnfc.client.opop35272586 / af56cbeb) 2026-10 冒充司法机构STJ的Android 14纯NFC IsoDep近场贴卡中继窃密逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "NGate"
platform: "Android"
sha256: "af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630"
package: "com.ghostnfc.client.opop35272586"
parent_event: "../[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md"
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\af56cbeba5bb0e5b\af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.apk"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip"
sample_on_disk: true
attack_surface: ["android_nfc_isodep_relay", "android_fake_pin_prompt", "android_accessibility_overlay_helper"]
coercion_mechanisms: ["brand_impersonation_gov_court_stj", "nfc_tap_card_verification_lure", "fake_pin_entry_before_tap"]
evasion_techniques: ["minimal_9_permissions_zero_sms_zero_a11y_manifest", "android14_target_sdk34", "ghostnfc_builder_random_suffix"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# [sample] NGate (`com.ghostnfc.client.opop35272586` / `af56cbeb`) 2026-10 冒充司法机构 `STJ` 的 Android 14 纯 NFC `IsoDep` 近场贴卡中继窃密逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **NGate / GhostTap (2026-10-02 首发)** → [NGate 与 SuperCard X 近场 NFC 贴卡中继窃 PIN 案](../[事件]%20NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md) |
| 完整 SHA-256 | `af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630` |
| 包名 / SDK / 大小 | `com.ghostnfc.client.opop35272586`（与 Wave 2 样本 `opop59405446` 同属 `ghostnfc` 生成器家族！）/ `minSdk=23 → targetSdk=34` / `13,102,853` 字节 |
| 桌面伪装名 | **`STJ`**（冒充巴西联邦高等司法法院 Superior Tribunal de Justiça 政务/司法机构验证工具） |
| 签名证书 | `CN=Android Debug, O=Android, C=US`（调试证书直接签发） |
| 权限面与 DEX 能力 | **仅 9 项极简权限**（无短信/无通讯录/Manifest 零无障碍服务！核心权限仅 `NFC`, `POST_NOTIFICATIONS`）；DEX 命中 `nfc_isodep_apdu`, `keyguard_pin_check`, `type_accessibility_overlay`, `a11y_find_by_id`, `a11y_find_by_text` |
| 本地落盘样本路径 | [af56cbeb...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/af56cbeba5bb0e5b/af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\af56cbeba5bb0e5b\af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.apk`) |
| 本地加密归档包 | [af56cbeb...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip)（密码 `infected`） |

## 2. 2026 年底 `ghostnfc` 生成器工业化变体与“零无障碍贴卡窃 PIN”机制

1. **工业化包名生成器血缘实证**：本样本包名 `com.ghostnfc.client.opop35272586` 与 Wave 2 剖析的 `com.ghostnfc.client.opop59405446`（`b17d030b`）完全遵循 `com.ghostnfc.client.opop<8位数字>` 模板，均使用默认 `Android Debug` 证书打包，证实该 NFC 贴卡中继木马已进入多地区（欧洲→拉美司法机构 `STJ`）批量定制阶段。
2. **极简 9 权限绕过全部高危权限审查**：全包仅声明 9 项权限且无任何 `AccessibilityService` 组件，完全依赖社会工程学引导受害者在假界面先输入银行卡 PIN 码，随后将实体银行卡紧贴手机背面 NFC 感应区，由 `IsoDep.transceive()` 实时透传 EMV APDU 指令至远端 ATM/POS 钱骡机完成无卡取现。

## 3. 面向检测体系的分层可解决性与评审边界

- **SG + page-tagger + 3B-Agent（可解决 ✅；纯高危权限拦截失效 ⚠️）**：因为该样本仅用普通权限 `NFC`（无需用户弹窗授权！），单靠权限审批拦截完全无效；必须由 **SG** 捕获 `com.ghostnfc.client.*` + `Android Debug` 签名 + 非官方支付应用的 `IsoDep` APDU 透传调用，并在受害者面对“输入银行卡 PIN + 将实体卡贴近手机背面验证”的界面时由 **`page-tagger` + `3B-Agent`** 进行语义级实时阻断。
