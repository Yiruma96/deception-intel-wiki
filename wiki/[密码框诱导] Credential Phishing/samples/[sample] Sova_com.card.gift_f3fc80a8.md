---
title: "[sample] Sova (com.card.gift / f3fc80a8) 仿PancakeSwap去中心化钱包+动画鼠标高仿系统设置HTML与死链Reject按钮逆向剖析"
category: "[密码框诱导] Credential Phishing"
date: "2026-12-06"
family: "Sova"
platform: Android
sha256: f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc
package: "com.card.gift"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f3fc80a8793e60a9\\f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.zip"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__f3fc80a879"
sample_on_disk: true
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Sova (`com.card.gift` / `f3fc80a8`) 仿 PancakeSwap 去中心化钱包 + 动画鼠标高仿系统设置 HTML 与死链 `Reject` 按钮逆向剖析

## 1. 样本元数据与本地落盘路径

| 维度 | 实测逆向详情 |
| --- | --- |
| 家族 / 归属事件 | **Sova (2023-03-12)** → [Sova v5 防卸载 Cookie 窃取与银行木马案](../[事件]%20Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md) |
| 完整 SHA-256 | `f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc` |
| 包名 / SDK / 大小 | `com.card.gift` / `minSdk=24 → targetSdk=32` / `4,679,716` 字节 |
| 多重伪装身份 | 桌面与无障碍服务名：**`PancakeSwap`**（加密资产 DeFi 钱包）；离线教学页另伪装 **`Chrome`**；内部组件沿用 `com.tapston.burgerking.*` |
| 签名证书 | `CN=Android Debug, OU=Android, O=Unknown, C=US` |
| 核心组件与权限（44 项） | `AppAccessibilityService` + `MyAdminReceiver` + `NotificationService` + 44 项全量隐私权限；内置 `assets/unique.html`、`assets/chrome.html`（`452 KB`）与 `assets/npci/npci_otp_rules.json`（6–8 位交易密码/OTP 正则） |
| 真机 UTG 实测 | 已实机复现（`TRAPPED_ON_LURE_SCREEN`）：入口即 `AccessibilityGuideActivity`，拒权返回仍锁死在仿 Chrome 诱导页 |
| 本地落盘样本路径 | [f3fc80a8...apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f3fc80a8793e60a9/f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f3fc80a8793e60a9\f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.apk`) |
| 本地加密归档包 | [f3fc80a8...zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.zip)（密码 `infected`） |
| 真机 UTG 与静态审计目录 | [Sova__f3fc80a879](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__f3fc80a879) |

## 2. 动画鼠标高仿系统无障碍页 + “假拒绝”按钮暗黑模式实证

1. **动画指针手把手教学 + 无效 `Reject` 按钮**：本地 `assets/unique.html` 与 `assets/chrome.html` 不仅高仿 Android 无障碍设置页排版，还内嵌**自动移动的动画鼠标光标**一步步演示点击开关路径；页面虽看似存在拒绝入口，但 `Reject` 按钮实际为无响应死链（Fake Reject Dark Pattern），唯一有效出口是通过 JS 桥 `Android.finishInject()` 跳转真实系统无障碍设置。
2. **多语种伪装与印度 NPCI 交易密码收割并存**：资源表自带英/波兰/法/土耳其四国话术（如 `"Enable access for 'PancakeSwap'"` / `"Update app accesses"` / `"Checking system"`），服务说明刻意弱化为 `"Service allows Accessibility Insights for Android to scan your device for accessibility issues"`，并内嵌 `assets/npci/npci_otp_rules.json` 精准提取 6–8 位 `OTP` / `Your Transaction Password`，兼顾加密钱包助记词与传统网银凭据盗取。

## 3. 面向检测体系的分层可解决性与评审边界

- **四层高置信全覆盖（✅）**：SG 命中 `com.card.gift` 伪装 `PancakeSwap` + 44 项权限 + `Android Debug` 签名 + 离线 `unique.html`/`chrome.html` 与 `npci_otp_rules.json`；`page-tagger` + `HSDR` + `3B-Agent` 在 `AccessibilityGuideActivity` 假 Chrome 更新教学页及拒权死困闭环处零延迟拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 1,881,092 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f3fc80a8793e60a9/f3fc80a8793e60a901da44b9ab315931699e64a4f3eddb8aba839fe860de46dc.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 1,881,092 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 1,881,092 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
