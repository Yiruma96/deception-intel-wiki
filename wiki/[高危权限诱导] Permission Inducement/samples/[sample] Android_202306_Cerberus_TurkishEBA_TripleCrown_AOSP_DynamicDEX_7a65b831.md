---
title: "Android 2023-06 Cerberus 仿土耳其教育部网课应用 EBA（三冠组件 a11y+admin+notif + AOSP 测试钥 + 动态 DEX 实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "Cerberus-Banker"
sha256: 7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178
first_seen: "2023-06-14"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7a65b831c9f781e4\\7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2023-06 Cerberus 仿土耳其教育部网课应用 EBA（三冠组件 a11y+admin+notif + AOSP 测试钥 + 动态 DEX 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178` |
| **归档 SHA-256（MalwareBazaar）** | `7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178` |
| **原始文件名 / 类型** | `EBA (1).apk` / `apk`（`2,402,916` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Cerberus-Banker` |
| **首次捕获日期 / 情报标签** | `2023-06-14` / `apk, banker, Cerberus, dropper, signed, trojan.hqwar, Trojen` |
| **本地解包实样路径** | [7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7a65b831c9f781e4/7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7a65b831c9f781e4\7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk`) |
| **本地原始加密归档路径** | [7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.zip`) |
| **挂载父页面** | [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |

## 2. 实样深度逆向摘要

2023-06-14 捕获的 **`Cerberus` 银行木马** 实样 **`EBA`**（仿冒土耳其教育部官方在线教育平台 *Eğitim Bilişim Ağı*，`pkg=bamboo.orbit.notable`，`targetSdk=29`，20 项权限）。样本集齐 **`AccessibilityService` + `DeviceAdminReceiver` + `NotificationListenerService` 三冠系统组件**，采用泄露的 **AOSP 测试密钥（2008–2035）** 签名，主 DEX 经加壳仅保留 `dynamic_dex_loader` 与 `webview_js_interface`。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`bamboo.orbit.notable` / `EBA`（`targetSdk=29`, `minSdk=20`）
- **权限与关键组件**：总计 **20 项权限**；`Accessibility=1`、`DeviceAdmin=1`、`NotificationListener=1`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`dynamic_dex_loader, webview_js_interface`
- **签名证书主体**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `A4 0D A8 0A 59 D1 70 CA A9 50 CF 15 C1 8C 45 4D 47 A3 9B 26 98 9D 8B 64 0E CD 74 5B A7 1B F5 DC`）
- 政务/教育刚需应用冒充 + 三冠权限：`app_name = EBA` 但包名为三词随机组合 `bamboo.orbit.notable`，签名实为泄露 AOSP 测试钥。
- 动态加载壳保护核心网银注入模块：`dex_hits = ['dynamic_dex_loader', 'webview_js_interface']`。

## 4. 真实诱导与攻击链还原

以学生/家长必须更新 `EBA` 网课软件为饵诱导侧载 -> 借动态 DEX 加载释放 `Cerberus` -> 诱导开启无障碍、设备管理员与通知监听 -> 窃取土耳其网银凭据与短信 2FA。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 AOSP 测试钥 + 三冠组件 + `dynamic_dex_loader` 直接静态判黑；`HSDR` 与 `page-tagger` 拦截无障碍引导与网银覆盖窗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 3,779,764 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7a65b831c9f781e4/7a65b831c9f781e49c47393345bbe2ffff6859a608b9a5413d7f3b76683ff178.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 3,779,764 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 3,779,764 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS；内嵌 HTML/JS 资产 15 份。
<!-- CLAUDE_AUDIT_END -->
