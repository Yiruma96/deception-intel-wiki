---
title: "[sample] Hydra_CommerzbankPortalSettings_cd3ff09b（真机UTG池01：Commerzbank/Portal/GoogleReader/Settings四重人格+Step1-4教学）"
category: 密码框诱导
platform: Android
family: Hydra
sha256: cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505
first_seen: 2023
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hydra__cd3ff09b50.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__cd3ff09b50"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, Hydra]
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
# [sample] Hydra_CommerzbankPortalSettings_cd3ff09b（真机UTG池01：Commerzbank/Portal/GoogleReader/Settings四重人格+Step1-4教学）

> **一句话核心结论**：真机 UTG 实测 Hydra 变体（`com.camp.make`，`Commerzbank Security`），身兼 `Commerzbank Security`/`Portal service`/`GoogleReader`/系统 `Settings` 齿轮图标别名四重身份，通过分步 `Step 1-4 + Go to settings` 教学配合悬浮遮罩诱导开启无描述全权无障碍服务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505` |
| 威胁家族 / 平台 / 年份 | **Hydra** / Android / `2023` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `com.camp.make` / `Commerzbank Security` |
| 宣称伪装品牌 | Commerzbank Security（德国商业银行安全组件）+ 无障碍服务自称 Portal service，另有 GoogleReader / Google 防禁用 / 系统 Settings 多重人格 |
| 系统无障碍列表服务名 | `无独立 android:label，回落为应用名 Commerzbank Security（android:description 为空，系统列表无任何说明文字）` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据]] |
| 本地 APK 实体路径 | [Hydra__cd3ff09b50.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__cd3ff09b50.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hydra__cd3ff09b50.apk`, `3,321,203` 字节) |
| 本地真机 UTG 实测目录 | [Hydra__cd3ff09b50](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__cd3ff09b50) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hydra__cd3ff09b50`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以“Commerzbank Security/Portal service”名义，用中文式分步教学文案（Step1-4 + Go to settings）把用户导流到系统无障碍列表手动开启无描述、可读取窗口内容与手势注入的无障碍服务，并配合悬浮窗叠层与“Settings”别名做伪装。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：多 activity-alias：MainActivity2 别名 label=@string/alternative_app_name("Settings")、icon=@drawable/ic_settings_main 且 enabled=false 可远程启用伪装系统设置；application label 硬编码为 Commerzbank Security 而资源
- **命中自动化行为模式标签**：`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：再次实证 `MainActivity2(label="Settings", icon=ic_settings_main)` 是 Hydra 家族高频复用的持久化图标伪装组件。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_webview_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`step1_to_step4_go_to_settings_coaching`, `fake_bank_portal_security_lure`
- **对抗规避手法（`evasion_techniques`）**：`quadruple_persona_camouflage`, `system_settings_icon_disabled_alias`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 2,887,712 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = cd3ff09b5070985a0797738743b1c62233918666b888dc4867cec9aa82cc5505` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__cd3ff09b50.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 2,887,712 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, QUERY_ALL_PACKAGES，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 2,887,712 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 6 份。
<!-- CLAUDE_AUDIT_END -->
