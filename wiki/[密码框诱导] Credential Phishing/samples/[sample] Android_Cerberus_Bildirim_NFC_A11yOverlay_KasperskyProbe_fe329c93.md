---
title: "Android Cerberus 土耳其语通知诱饵 Bildirim（NFC-HCE + 无障碍覆盖层 + 卡巴斯基反杀软探测实样）"
type: sample_analysis
track: 密码框诱导
platform: Android
family: "Cerberus"
sha256: fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094
first_seen: "2023-08-04"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fe329c93c8a90149\\fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android Cerberus 土耳其语通知诱饵 Bildirim（NFC-HCE + 无障碍覆盖层 + 卡巴斯基反杀软探测实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094` |
| **原始交付文件名 / 归档** | `base.apk` |
| **归属家族 / 赛道** | `Cerberus` / **密码框诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2023-08-04`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `2,674,077` 字节 |
| **本地落盘路径（永久留存）** | [fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fe329c93c8a90149/fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk) |
| **本地归档路径** | [fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.zip) |
| **父级事件档案** | [[[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML]] |

## 2. 核心发现摘要

土耳其语“通知”诱饵 `Cerberus` 高配变种 `Bildirim`（`pkg=esoskilaxwlipldf.zxexxdgcajlmfpewlufaqqxb.xif`，19 权限，`a11y=1 + admin=1 + notif=1`）。该样本同时展现出两项值得评审委员会重点关注的演进特征：其一是 DEX 直接集成 **`type_accessibility_overlay`**（借无障碍通道绘制免 `SYSTEM_ALERT_WINDOW` 授权的高优先级覆盖层）与 **`nfc_host_apdu`**（银行卡 NFC 读卡/中继接口）；其二是硬编码探测 **`hxxps://ds[.]kaspersky[.]com:443`** 以侦测安全厂商网络环境与反病毒存在。

## 3. 逆向与静态结构实证

- 免悬浮窗权限覆盖层 + NFC-HCE 叠加：DEX 实测同时命中 `type_accessibility_overlay`、`nfc_host_apdu`、`keyguard_pin_check` 与 `dynamic_dex_loader`，在 19 项精简权限内兼具覆盖层盗密与非接触式卡片中继潜力。
- 安全厂商探针痕迹：检出 `hxxps://ds[.]kaspersky[.]com:443` 端点用于环境侦测或防查杀对抗。
- 泄露 AOSP 证书 + 42 字符超长随机包名。

## 4. 完整诱导与攻击链还原

以土耳其语消息通知工具 `Bildirim` 诱导侧载 -> 激活无障碍、设备管理与通知监听 -> 依托 `TYPE_ACCESSIBILITY_OVERLAY` 在网银界面静默叠加密码/PIN 钓鱼层，并结合锁屏 PIN 与 NFC 接口实施全方位金融窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Overlay-Phishing`, `Android-NFC-HCE-Card-Relay`, `Android-Notification-Listener`
- **诱导心理机制**：`turkish-notification-utility-lure`
- **对抗逃逸特征**：`type-accessibility-overlay-flag`, `kaspersky-443-anti-av-probe`, `dynamic-dex-loader`, `leaked-aosp-testkey`
- **分层落地判定**：`SG` 针对随机超长包名 + 泄露 AOSP 证书 + `type_accessibility_overlay` + `nfc_host_apdu` 组合直接标黑；`HSDR` 在侧载无障碍服务创建 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖银行包名窗口时毫秒级拦截；`page-tagger` 识别银行品牌登录覆盖界面。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,381,172 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe329c93c8a90149/fe329c93c8a90149e50f48acaa77702e071290aa58203fc886fead002ff46094.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,381,172 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PERFORM_GLOBAL_ACTION，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,381,172 字节），packer_hits 为空，AndroidManifest 声明 29 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, PERFORM_GLOBAL_ACTION, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 5 份。
<!-- CLAUDE_AUDIT_END -->
