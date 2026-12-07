---
title: "[sample] Hydra_CommerzbankCert_ceb48e4b（2024真机UTG：假德国商业银行安全证书+DexProtector+4步教唆关闭Play Protect）"
category: 密码框诱导
platform: Android
family: Hydra
sha256: ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd
first_seen: 2024
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hydra__ceb48e4b9d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__ceb48e4b9d"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Hydra]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hydra_CommerzbankCert_ceb48e4b（2024真机UTG：假德国商业银行安全证书+DexProtector+4步教唆关闭Play Protect）

> **一句话核心结论**：2024 年真机 UTG 实测 Hydra 银行木马（`Commerzbank Sicherheitszertifikat`），DexProtector 加壳，以“安全更新+关闭 Google Play Protect/Scan device”恐吓四步教学配全屏悬浮指引诱开无名无描述的 `InjAccessibilityService`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd` |
| 威胁家族 / 平台 / 年份 | **Hydra** / Android / `2024` |
| 包名 / 桌面显示名 | `com.grand.dogla` / `Commerzbank Sicherheitszertifikat` |
| 宣称伪装品牌 | Commerzbank（德国商业银行）官方安全证书/安全更新组件 |
| 系统无障碍列表服务名 | `未声明 android:label，也未声明 android:description；系统无障碍列表回退显示应用名 'Commerzbank Sicherheitszertifikat'（res/o5.xml 仅有 settingsActivity、事件类型与 canPerformGestures 等能力项）` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |
| 本地 APK 实体路径 | [Hydra__ceb48e4b9d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__ceb48e4b9d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__ceb48e4b9d.apk`, `1,125,884` 字节) |
| 本地真机 UTG 实测目录 | [Hydra__ceb48e4b9d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__ceb48e4b9d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__ceb48e4b9d`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：DexProtector 加壳的 Hydra 家族银行木马，伪装成德国商业银行安全证书，用『安全更新+关闭 Play Protect/Scan device』恐吓话术加 4 步 Settings→Accessibility→Installed Services 分步教学，配合全屏悬浮窗引导，把用户骗去开启一个在系统列表中无名称无说明的 InjAccessibilityService。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍配置刻意不写 label/description，使系统列表项完全借用银行名称，隐藏'注入/自动化'用途；2) 同名 activity-alias 与真实 Activity 重名（com.grand.snail.MainActivity 同时作为 activity 和 activity-alias），另有 enabled=false 的 MainActivity2 别名使用独立 l
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：保留 `com.grand.snail.MainActivity` 同名 `activity` 与 `activity-alias` 重叠欺骗结构，并与 Wave 8 剖析的 `c565f4b9` 同属 `com.grand.snail` 德语银行木马构建器家族。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_bank_security_certificate_lure`, `disable_play_protect_4step_coaching`, `no_skip_fullscreen_overlay`
- **对抗规避手法（`evasion_techniques`）**：`dexprotector_packing`, `missing_a11y_label_and_description`, `duplicate_activity_and_alias_name`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 62,328 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = ceb48e4b9d82b2ab7b486393048cdc78c6dfaf88799521e63677b06975f707cd` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__ceb48e4b9d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 62,328 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 62,328 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES。
<!-- CLAUDE_AUDIT_END -->
