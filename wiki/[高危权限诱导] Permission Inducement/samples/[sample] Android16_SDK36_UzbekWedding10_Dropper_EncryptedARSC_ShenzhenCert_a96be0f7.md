---
title: "Android 16（SDK 36）2026-12 乌兹别克婚礼照 Tօ ’ ʏdan arxivi(10).jpeg 一阶段投放器（=d2bm+jw= 加密 ARSC + 深圳青戈科技签名实样）"
type: sample-analysis
track: 高危权限诱导
platform: Android
family: "Evangelion-Dropper-Uzbek"
sha256: a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a96be0f707bcca28\\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
attack_surface: ["installer sideload dropper", "VPN service binding"]
coercion_mechanisms: ["photo-archive decoy"]
evasion_techniques: ["minimal a11y surface", "brand-named self-signed cert"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证.md"
deception_subtype: android_zero_a11y_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Android 16（SDK 36）2026-12 乌兹别克婚礼照 Tօ ’ ʏdan arxivi(10).jpeg 一阶段投放器（=d2bm+jw= 加密 ARSC + 深圳青戈科技签名实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69` |
| **归档 SHA-256（MalwareBazaar）** | `a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69` |
| **原始文件名 / 类型** | `Toydan_arxivi_10_EVANGELION_Dropper_a96be0f707bc.apk` / `apk`（`1,508,092` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Android` / `Evangelion-Dropper-Uzbek` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `apk, banker, dropper, EVANGELION, signed, stealer` |
| **本地解包实样路径** | [a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a96be0f707bcca28/a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a96be0f707bcca28\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk`) |
| **本地原始加密归档路径** | [a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.zip`) |
| **挂载父页面** | [[[事件] 2026年Q2至Q3安卓Mamont与Creduz银行木马大规模转向Dropper壳化分发绕过受限设置统计实证]] |

## 2. 实样深度逆向摘要

2026-12-06 与第 42 波二阶段（`9d0e8b4d`）精准配对的 **Android 16（`targetSdk=36`）`Evangelion` 一阶段投放器**（`pkg=run.our.world`，25 项权限，`a11y=0`，`vpn=1`，`launchers=2`）。样本桌面名同样采用亚美尼亚字母 `օ` + 小型大写 `ʏ` 混排的 `Tօ ’ ʏdan arxivi(10).jpeg` 并内置 `hidden_app_name = Chrome`，但 **ARSC 全部更新诱导文案（`available_update`、`update`、`update_app_size`、`update_btn_done`）均采用独立每次构建生成的 `=d2bm+jw=` 前缀密文加密**，且采用伪造中国企业主体 **`CN=Shenzhen Qingge Technology, L=Shenzhen, ST=Guangdong, C=CN`（2026–2125）** 自签名。

## 3. 二进制 / 静态结构硬证据

- **包名 / 应用名**：`run.our.world` / `Tօ ’ ʏdan arxivi(10).jpeg`（`targetSdk=36`, `minSdk=26`）
- **权限与关键组件**：总计 **25 项权限**；`Accessibility=0`、`DeviceAdmin=0`、`NotificationListener=0`、`VpnService=1`、`HCE_NFC=0`、`Launchers=2`
- **DEX 高敏行为命中**：`package_installer_session, vpn_service_prepare`
- **签名证书主体**：`Common Name: Shenzhen Qingge Technology, Organizational Unit: IT, Organization: Shenzhen Qingge Technology, Locality: Shenzhen, State/Province: Guangdong, Country: CN`（SHA-256: `F3 1C 76 82 14 EB 89 28 14 B3 FF 18 05 32 78 BC FE FB F9 30 2E 6A D5 19 CC A9 C9 DE AE 1E 7D BF`）
- 多态一包一密 ARSC 加密实证：对比第 42 波二阶段（前缀 `*lue*77m_`）与本波 `To'ydan arxivi (8)`（前缀 `#l88Y7*5r6#`），本样本改用 `=d2bm+jw=` 前缀加密 `available_update`/`update_btn_done`，彻底击穿静态明文文案正则。
- 双入口图标换标机制：`launchers=2` 配合 `hidden_app_name = Chrome` 用于安装后隐藏照片图标、切换为系统浏览器假图标。
- 伪造国内科技公司签名主体：`CN=Shenzhen Qingge Technology, O=Shenzhen Qingge Technology, L=Shenzhen, C=CN`（有效期 99 年至 2125）。

## 4. 真实诱导与攻击链还原

经 Telegram 发送伪装婚礼相册的 `.jpeg` 同形字 APK -> 适配 Android 16 且零无障碍绕过受限设置 -> 运行期解密 `=d2bm+jw=` 更新弹窗文案 -> 借 `PackageInstaller$Session` 释放二阶段（`9d0e8b4d`）并换标为 `Chrome`。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“高熵统一前缀密文 ARSC + 假 `.jpeg` 扩展名 + `hidden_app_name=Chrome` + `package_installer_session`”建立结构特征检测；`page-tagger` 在运行期 UI 渲染解密后弹窗时直接捕获诱导语义。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_zero_a11y_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 未见可验证的假密码框 UI，SG 仅能凭 REQUEST_INSTALL_PACKAGES 与零无障碍清单的投放器静态特征弱命中。
- **落盘二进制精确校验**：`SHA-256 = a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a96be0f707bcca28/a96be0f707bcca2893d255d8d02afe11948f53f94ee86c7eb961f12440738b69.apk)

**实证复核摘要**：基于解析级静态证据，该 APK 为单 dex 零无障碍清单投放器，具备安装包投放与 VPN 服务绑定，未发现可验证的假密码 UI 或 C2 域名；按严苛口径应改判零无障碍投放器子轨。

**本地磁盘实测证据锚点**：
- 单 classes.dex（1,116,720 字节），无 .so、无 packer 命中，APK 共 142 条目；清单含 REQUEST_INSTALL_PACKAGES、BIND_VPN_SERVICE，但无任何无障碍权限。
- 证书为 META-INF/ONEDROID.RSA；urls 为空；ui_pwd_hits 仅命中 password/signin/cvv/webview 字符串，不构成假密码 UI 证据。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称加密 ARSC、同形字应用名与假 Chrome 身份均无法由 ground_truth 字段证实，ui_pwd_hits 仅为字符串级命中
- 清单 24 项权限中无 BIND_ACCESSIBILITY_SERVICE/AccessibilityService，与高危权限诱导主干的 a11y 诱导叙事不匹配
<!-- CLAUDE_AUDIT_END -->
