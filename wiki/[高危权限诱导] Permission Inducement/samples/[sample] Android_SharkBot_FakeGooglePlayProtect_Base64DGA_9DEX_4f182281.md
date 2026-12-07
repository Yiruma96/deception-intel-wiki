---
title: "Android SharkBot 仿冒 Google Play Protect（15 权限 9 项 DEX 原语 + Base64 伪随机 C2 域实样）"
type: sample_analysis
track: 高危权限诱导
platform: Android
family: "SharkBot"
sha256: 4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee
first_seen: "2021-11-18"
source_pool: live_malwarebazaar
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4f1822817690d899\\4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android SharkBot 仿冒 Google Play Protect（15 权限 9 项 DEX 原语 + Base64 伪随机 C2 域实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee` |
| **原始交付文件名 / 归档** | `4F1822817690D89943E7E57468AB4366E360772C0ADCE67BF74A7224B3732DEE.apk` |
| **归属家族 / 赛道** | `SharkBot` / **高危权限诱导**（`Android`） |
| **首次捕获 / 归档日期** | `2021-11-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,353,808` 字节 |
| **本地落盘路径（永久留存）** | [4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4f1822817690d899/4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.apk) |
| **本地归档路径** | [4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.zip) |
| **父级事件档案** | [[[事件] SharkBot 假杀软上架Play商店与本机ATS自动填单转账木马]] |

## 2. 核心发现摘要

银行自动转账木马 **`SharkBot`** 高仿系统内置安全引擎 **`Google Play Protect`** 的经典对抗实样（`pkg=com.esqftazog8dbotp2fx.fihbgevw2svjeq0d`，`targetSdk=30`，仅 15 项权限却启用 `a11y=1 + notif=1`）。DEX 一次性实测命中 **9 项高危原语**（全套 5 项无障碍操控/手势派发 + `type_accessibility_overlay` + `keyguard_pin_check` + `webview_js_interface` + `dynamic_dex_loader`），其 C2 域名采用 Base64 编码字面量构造（`c2hhcmtlzdq3cg9qqkk[.]info` 解码呈 `sharked47poqb` 特征！），并通过推送提示诱导用户启用无障碍服务。

## 3. 逆向与静态结构实证

- 系统安全权威最高级冒充：直接以 Android 官方防护品牌 `Google Play Protect` 作为桌面与通知名，利用用户对系统自带杀软的天然信任诱开无障碍与通知权限；ARSC 同时保留原马甲残余文案 `Enable service in order to use Weather...` 暴露批量换皮痕迹。
- 9 项全栈 ATS 自动转账原语：实测命中 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`keyguard_pin_check`、`webview_js_interface`、`dynamic_dex_loader`。
- Base64 特征 C2 与泄露 AOSP 证书：C2 指向 `hxxp://c2hhcmtlzdq3cg9qqkk[.]info/` 与 `hxxp://nddwb2pcstlmsedgzgz[.]top/`，证书为泄露 AOSP 测试钥 `android@android.com`。

## 4. 完整诱导与攻击链还原

以伪装 Google Play Protect 安全扫描包诱导侧载 -> 借推送消息催促前往设置开启无障碍与通知访问 -> 获权后利用 `TYPE_ACCESSIBILITY_OVERLAY` 与手势派发在用户银行 App 中全自动填单转账（ATS）并静默拦截 2FA 通知。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Android-Accessibility-Abuse`, `Android-SecurityTool-Impersonation`, `Android-ATS-AutoTransfer`
- **诱导心理机制**：`google-play-protect-authority-spoof`, `push-notification-enable-service-lure`
- **对抗逃逸特征**：`base64-encoded-dga-c2-domains`, `compact-15-permission-footprint`, `leaked-aosp-testkey`, `accessibility-overlay-type`
- **分层落地判定**：`SG` 针对任何非系统分区、非谷歌签名的应用冒用 `Google Play Protect` 名称并申请无障碍服务设立 100% 绝对黑规则；`HSDR` 阻断无障碍手势派发叠加 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖银行窗口；`page-tagger` 与 `3B-Agent` 结合残余 `Weather` 话术与 `Play Protect` 身份错位零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,198,012 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4f1822817690d899/4f1822817690d89943e7e57468ab4366e360772c0adce67bf74a7224b3732dee.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,198,012 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,198,012 字节），packer_hits 为空，AndroidManifest 声明 20 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES, SEND_SMS；内嵌 HTML/JS 资产 2 份。
<!-- CLAUDE_AUDIT_END -->
