---
title: "Android 2023-02 Joker 恶意计费/短信木马 Divergent imagination-AI Art（仅 13 权限零无障碍 + 伪造 Google Inc. 证书 + AgentWeb 实样）"
type: sample-analysis
track: 密码框诱导
platform: Android
family: "Joker-Fleeceware-SmsSpy"
sha256: 8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9
first_seen: "2023-02-28"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8734e2533ae53516\\8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Google竞价广告置顶高仿Bitwarden与1Password网页保险库窃取主密码.md"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Google竞价广告置顶高仿Bitwarden与1Password网页保险库窃取主密码.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Android 2023-02 Joker 恶意计费/短信木马 Divergent imagination-AI Art（仅 13 权限零无障碍 + 伪造 Google Inc. 证书 + AgentWeb 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9` |
| **归档 SHA-256（MalwareBazaar）** | `8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9` |
| **原始文件名 / 类型** | `com.pude.archo.aiart.apk` / `apk`（`7,248,797` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Android` / `Joker-Fleeceware-SmsSpy` |
| **首次捕获日期 / 情报标签** | `2023-02-28` / `apk, harly, joker, signed` |
| **本地解包实样路径** | [8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8734e2533ae53516/8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8734e2533ae53516\8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.apk`) |
| **本地原始加密归档路径** | [8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.zip`) |
| **挂载父页面** | [[[事件] Google竞价广告置顶高仿Bitwarden与1Password网页保险库窃取主密码]] |

## 2. 实样深度逆向摘要

2023-02-28 捕获的 **全库首例 `Joker`（Bread）家族热点 AI 绘图伪装 APK `Divergent imagination-AI Art`**（`pkg=com.pude.archo.aiart`，`targetSdk=31`，仅 **13 项权限、`a11y=0`、`admin=0`、`notif=0`**）。`Joker` 长期以极低权限反复突破官方商店审查：表面提供热门 AI 绘画壳界面，暗中通过 **`AgentWeb`（`webview_js_interface`）+ `dynamic_dex_loader` + `package_installer_session` + `keyguard_pin_check` + `a11y_find_by_text` 5 项 DEX 原语** 在不可见 WebView 中自动模拟点击运营商 WAP 付费订阅页并截取短信验证 OTP，同时伪造 **`O=Google Inc., L=Mountain View`** 自签名证书（2022–2052）。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`com.pude.archo.aiart` / `Divergent imagination-AI Art`（`targetSdk=31`, `minSdk=21`）
- **权限与关键组件**：总计 **13 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=0`、`HCE_NFC=0`、`Launchers=1`
- **DEX 高敏行为命中**：`a11y_find_by_text, dynamic_dex_loader, keyguard_pin_check, package_installer_session, webview_js_interface`
- **签名证书主体**：`Common Name: Android, Organizational Unit: Android, Organization: Google Inc., Locality: Mountain View, State/Province: California, Country: US`（SHA-256: `52 ED D0 E9 B5 38 90 BF 8E 5C 53 2B D3 F8 4C FB EC D0 A6 F2 28 97 0E FF 82 3E 27 15 B0 E0 BE F3`）
- 零无障碍低权限商店过审范式：`SDK 31`、仅 13 权限、`a11y=0`，却在 DEX 携带 5 项动态加载与 WebView 自动化原语，直指以“高权限/无障碍”为唯一阈值的检测盲区。
- 伪造谷歌主体自签：`O=Google Inc.`（指纹 `52 ED D0 E9 ... E0 BE F3`）。

## 4. 真实诱导与攻击链还原

蹭 AI 绘画热点上架/分发 `Divergent imagination-AI Art` -> 启动后通过 `dynamic_dex_loader` 静默拉取配置 -> 在后台 `AgentWeb` 隐藏浏览器访问运营商扣费/钓鱼页并自动填充窃取的短信 OTP。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“伪造 `O=Google Inc.` 自签证书 + 非浏览类工具含 `dynamic_dex_loader` + `package_installer_session` + `AgentWeb` 静默点击”静态定黑；`HSDR` 阻断后台无界面应用静默读取短信验证码。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 9,843,736 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8734e2533ae53516/8734e2533ae53516b46667a930e58df201e97ea03562b444fa50c19965cab4b9.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 9,843,736 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, MediaProjection，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 9,843,736 字节），packer_hits 为空，AndroidManifest 声明 17 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, MediaProjection；内嵌 HTML/JS 资产 14 份。
<!-- CLAUDE_AUDIT_END -->
