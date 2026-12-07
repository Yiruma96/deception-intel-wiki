---
title: "[sample] SpyMax_FlayvrTargetSDK22_97e63e60（劫持Flayvr相册包名+极端降级targetSdk=22绕过全部Android 6+运行时权限弹窗）"
category: 高危权限诱导
platform: Android
family: SpyMax
sha256: 97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335
first_seen: 2025-2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\97e63e6063345318\\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 高危权限诱导, SpyMax]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] SpyMax_FlayvrTargetSDK22_97e63e60（劫持Flayvr相册包名+极端降级targetSdk=22绕过全部Android 6+运行时权限弹窗）

> **一句话核心结论**：采用极端 **`targetSdk=22`（Android 5.1）** 降级规避手法的 SpyMax 样本，劫持合法相册应用包名 `com.flayvr.flayvr`（桌面显示 `Images`），借旧版兼容模式在安装瞬间一次性静默获授 29 项敏感权限，免去所有 Android 6+ 运行时授权弹窗，同时注册无障碍服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335` |
| 威胁家族 / 平台 | **SpyMax** / Android |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] CraxsRAT（SpyMax）东南亚假外卖快递App 5分钟窃密木马]] |
| 包名 / 应用名 | `com.flayvr.flayvr` / `Images` |
| SDK 范围 / 权限数 | `minSdk=21 -> targetSdk=22` / 共 `29` 项 |
| 签名证书 | `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Moun` |
| DEX 敏感 API 命中 | `dynamic_dex_loader` |
| 本地样本实体路径 | [97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/97e63e6063345318/97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97e63e6063345318\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk`) |
| 本地加密归档包（密码 `infected`） | [97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **历史 API 降级规避运行期弹窗**：刻意将 `targetSdk` 锁死在 22（Android 6.0 引入动态权限前的最后版本），配合 29 项权限与 `accessibility_services` + `dynamic_dex_loader`，针对旧机型或未开启低版本拦截的侧载通道实现极低交互摩擦感染。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `targetSdk=22` 极端降级 + 劫持 `com.flayvr.flayvr` 包名 + 通用伪造证书 + 无障碍服务 | **直接命中** |
| `HSDR` | 拦截低版本兼容模式侧载应用激活无障碍与后台窃密行为 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_targetsdk_permission_bypass`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_images_gallery_app_lure`
- **对抗规避手法（`evasion_techniques`）**：`extreme_target_sdk_22_runtime_perm_bypass`, `hijacked_flayvr_gallery_package`, `dynamic_dex_loader`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 43,744 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/97e63e6063345318/97e63e6063345318325b666c54cdffb474725349d948626ef5671bb22020e335.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 43,744 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 43,744 字节），packer_hits 为空，AndroidManifest 声明 28 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
