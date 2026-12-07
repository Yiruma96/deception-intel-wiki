---
title: "[sample] Hydra_BAWAGSettingsAlias_f49e1713（真机UTG：仿BAWAG安全组件+预埋系统Settings图标别名+假Play Protect关盾页）"
category: 密码框诱导
platform: Android
family: Hydra
sha256: f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016
first_seen: 2023
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hydra__f49e171359.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__f49e171359"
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
# [sample] Hydra_BAWAGSettingsAlias_f49e1713（真机UTG：仿BAWAG安全组件+预埋系统Settings图标别名+假Play Protect关盾页）

> **一句话核心结论**：真机 UTG 实测 Hydra 样本，融 `BAWAG Security` / `GoogleReader` / 伪系统 **`Settings`** 图标别名三重伪装于一体，配套假 Play Protect 页面教唆关闭防护，并以分步教学诱开零描述裸开关 `InjAccessibilityService`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016` |
| 威胁家族 / 平台 / 年份 | **Hydra** / Android / `2023` |
| 包名 / 桌面显示名 | `com.digpbzgcd.pelnoisux` / `BAWAG Security` |
| 宣称伪装品牌 | BAWAG（奥地利银行）+ Google 安全更新 / GoogleReader / 系统“Settings”应用 |
| 系统无障碍列表服务名 | `BAWAG Security（服务未声明 android:label，系统列表回退为应用名；android:description 缺失，列表内无任何说明文字）` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |
| 本地 APK 实体路径 | [Hydra__f49e171359.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__f49e171359.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__f49e171359.apk`, `4,895,531` 字节) |
| 本地真机 UTG 实测目录 | [Hydra__f49e171359](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__f49e171359) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__f49e171359`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“BAWAG Security / GoogleReader / Settings 伪图标”多重伪装，用假安全更新与分步教学（Settings→Accessibility→Installed Services→打开开关）把用户引导到系统无障碍页，为无描述、无配置入口的 InjAccessibilityService 打开全事件+手势+取窗内容的裸开关，并以伪 Play Protect 页诱导关闭系统防护。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 服务配置 android:description 缺失、settingsActivity=""，无障碍列表呈现为无说明的裸开关；2) activity-alias 伪装系统设置：label="Settings"、icon=@drawable/ic_settings_main、默认 enabled=false 可远程/本地开启，替换桌面图标；3) 设备管理器接收器 android:desc
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_FAKE_SETTINGS_SCREEN`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：预置 `label="Settings"` 且配系统齿轮图标 `@drawable/ic_settings_main` 的休眠 `activity-alias`，感染后可一键伪装成系统设置图标长期驻留逃避用户排查。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_fake_settings_screen`, `android_play_protect_disable`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_bank_security_update_lure`, `fake_play_protect_disable_page`, `step_by_step_installed_services_coaching`
- **对抗规避手法（`evasion_techniques`）**：`system_settings_icon_activity_alias`, `missing_a11y_description_and_settings_activity`, `packed_encrypted_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 5,872,860 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = f49e1713594da76ab2beb1aee8d31edf634737273b711fd6519137b1a39f8016` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__f49e171359.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 5,872,860 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 5,872,860 字节），packer_hits 为空，AndroidManifest 声明 34 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
