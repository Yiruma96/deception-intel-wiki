---
title: "[sample] Octo_InstallApp_d079d95e（2025-01 SDK33 22份美颜SDK诱饵JSON掩护+内存DEX无障碍保护话术）"
category: 高危权限诱导
platform: Android
family: Octo
sha256: d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82
first_seen: 2025-01-25
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d079d95e295d0dd3\\d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, Octo]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Octo_InstallApp_d079d95e（2025-01 SDK33 22份美颜SDK诱饵JSON掩护+内存DEX无障碍保护话术）

> **一句话核心结论**：2025-01-25 捕获的 Octo 样本（8.13 MB，SDK 33，`Install-app`），借 22 份国产美颜滤镜 SDK 配置文件（`vip_huanfu.json` 等）做良性资产膨胀伪装，以安全防护话术 `Enable this service to protect your device.` 诱开无障碍并经 `InMemoryDexClassLoader` 动态加载远控载荷。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82` |
| 威胁家族 / 平台 | **Octo** / Android |
| 捕获日期（MalwareBazaar） | `2025-01-25` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Octo2与Chameleon与Zombinder受限设置绕过及降级锁屏]] |
| 包名 / 应用名 | `com.ocaptive_onevq` / `Install-app` |
| SDK 范围 / 权限数 | `minSdk=28 -> targetSdk=33` / 共 `25` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US` |
| 本地样本实体路径 | [d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d079d95e295d0dd3/d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d079d95e295d0dd3\d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk`) |
| 本地加密归档包（密码 `infected`） | [d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **良性美颜资产伪装膨胀**：包名 `com.ocaptive_onevq`，桌面显示 `Install-app`，APK 达 8.13 MB，内含 `assets/defaultBeautyV7.json`、`defaultBeautyV8.json`、`vip_huanfu.json`、`defaultExternalRender.json` 等 22 份常见商业美颜渲染 SDK 资产，用于拉低静态分类器恶意置信度。
- **典型安全守护伪装话术**：无障碍服务描述字符串 `kgsP9Hhbl` 明文为 `"Enable this service to protect your device."`，将高危远程控屏服务包装成设备保护开关，配合设备管理器（`tblxTMf`）与通知监听（`fwp5iX`）构建完整接管面。
- **动态内存加载与锁屏侦测**：DEX 检出 `inmemory_dex_loader`、`dynamic_dex_loader`、`keyguard_pin_check` 与 `webview_js_interface`，在获取授权后内存释放真实黑屏 VNC 与网银覆盖模块。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 通用伪造 `CN=Android` 证书 + `Install-app` 泛化名 + 无障碍/设备管理/通知监听三件套 + `InMemoryDexClassLoader` | **直接命中** |
| `HSDR` | 监测通用安装器名应用启动即拉起无障碍与设备管理器授权页 | **直接命中** |
| `3B-Agent` | 识破 `"Enable this service to protect your device."` 典型无障碍伪安全话术 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_notification_listener`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_security_protection_a11y_lure`, `generic_installer_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`in_memory_dex_classloader`, `benign_beauty_sdk_asset_padding`, `target_sdk_33_adaptation`, `android_debug_cert_abuse`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,655,732 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d079d95e295d0dd3/d079d95e295d0dd3141bff5072d5c12264b271bc8114231dea4f219e8a89ee82.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,655,732 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,655,732 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
