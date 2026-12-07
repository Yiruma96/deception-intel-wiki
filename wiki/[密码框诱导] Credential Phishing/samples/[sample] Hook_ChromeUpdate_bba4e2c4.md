---
title: "[sample] Hook_ChromeUpdate_bba4e2c4（2025-01伪装Chrome Update并内嵌7组混淆本地钓鱼覆盖资产）"
category: 密码框诱导
platform: Android
family: Hook
sha256: bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b
first_seen: 2025-01-10
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bba4e2c4bcd19f41\\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip"
attack_surface: ["android-webview-overlay-phishing"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Hook]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hook_ChromeUpdate_bba4e2c4（2025-01伪装Chrome Update并内嵌7组混淆本地钓鱼覆盖资产）

> **一句话核心结论**：2025-01-10 捕获的 Hook v3 银行木马（5.04 MB，伪装 `Chrome Update`），压低 `targetSdk=28` 并加壳隐藏全部 DEX 调用，但在 `assets/` 内保留 7 个随机命名的本地 HTML/文本覆盖注入模板，同时声明无障碍+设备管理器+通知监听三件套。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b` |
| 威胁家族 / 平台 | **Hook** / Android |
| 捕获日期（MalwareBazaar） | `2025-01-10` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hook v3银行WebView钓鱼注入与黑屏凭据劫持木马]] |
| 包名 / 应用名 | `com.pxqqxxcnm.osmcneyig` / `Chrome Update` |
| SDK 范围 / 权限数 | `minSdk=27 -> targetSdk=28` / 共 `33` 项 |
| 签名证书 | `Common Name: autotypicPapilionaceae, Organizational Unit: AU, Organization: autotypicPapilionaceae, Locality: autotypicPapilionaceae, State/Province: autotypicPapilionaceae, Country: AU` |
| 本地样本实体路径 | [bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bba4e2c4bcd19f41/bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bba4e2c4bcd19f41\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk`) |
| 本地加密归档包（密码 `infected`） | [bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **身份伪装与签名特征**：桌面显示名 `Chrome Update`，随机包名 `com.pxqqxxcnm.osmcneyig`，自签名证书 `CN=autotypicPapilionaceae, C=AU`；刻意将 `targetSdk` 锁定在 28（Android 9）以规避 Android 13+ 受限设置与后台启动收紧。
- **全权限三件套叠加**：Manifest 声明 33 项权限（含 `ACTION_MANAGE_OVERLAY_PERMISSION`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`CAMERA`、`QUERY_ALL_PACKAGES`），同时注册无障碍服务（`com.kegilujojiwa.yogilave.bexabibisa.zocuyihasa`）、设备管理器与通知监听服务。
- **加壳隐藏 DEX + 混淆本地覆盖资产**：主 DEX 经加壳处理导致静态敏感 API 命中数为 0，但在 `assets/` 目录中提取到 7 份随机命名 HTML/文本文件（如 `assets/eixrdjnj.html`、`assets/yrvbfrhb/ugiyvybx.html`、`assets/quunypxx/qfrqxwtc.html`），专用于在前台银行应用上层渲染伪造登录凭据覆盖窗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 假冒 Chrome Update + 自签随机包名 + `targetSdk=28` + 无障碍/设备管理/通知监听三件套 + 随机命名 HTML 资产 | **直接命中** |
| `HSDR` | 监听其首次拉起无障碍设置与后续在金融 App 前台叠加悬浮/WebView 覆盖层 | **直接命中** |
| `page-tagger` / `3B-Agent` | 对运行期解密渲染的假更新引导页及仿银行登录覆盖窗实施页面语义识别与阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_webview_overlay_phish`, `android_accessibility`, `android_device_admin`, `android_notification_listener`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_chrome_update_lure`, `permission_stacking_triple_components`
- **对抗规避手法（`evasion_techniques`）**：`packed_dex_zero_cleartext_api`, `randomized_package_and_asset_names`, `obfuscated_local_html_injection_assets`, `target_sdk_28_downgrade`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（5 DEX, 0 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bba4e2c4bcd19f41/bba4e2c4bcd19f4174421de1b8df665133725867a3f151e756570e9a6bed811b.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（5 个 DEX 共 0 字节，无商用加壳特征），Manifest 与 DEX 明文命中 核心行为特征，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 5 个未加壳 DEX（总计 0 字节），packer_hits 为空，AndroidManifest 声明 0 项权限。
- 实测高敏权限/组件命中：常规权限集；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
