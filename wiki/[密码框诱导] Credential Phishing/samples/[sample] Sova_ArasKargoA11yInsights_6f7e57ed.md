---
title: "[sample] Sova_ArasKargoA11yInsights_6f7e57ed（真机UTG：假土耳其快递Aras Kargo盗用微软Accessibility Insights开源说明洗白无障碍）"
category: 密码框诱导
platform: Android
family: Sova
sha256: 6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4
first_seen: 2023
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Sova__6f7e57ed72.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72"
attack_surface: ["android-overlay-phishing", "accessibility-credential-harvest"]
coercion_mechanisms: ["fake-banking-login-overlay"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, Sova]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md"
deception_subtype: mobile_banking_overlay
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Sova_ArasKargoA11yInsights_6f7e57ed（真机UTG：假土耳其快递Aras Kargo盗用微软Accessibility Insights开源说明洗白无障碍）

> **一句话核心结论**：真机 UTG 实测 Sova 样本，冒用土耳其快递品牌 `Aras Kargo`，空壳 Launcher 经 `DexClassLoader` 解密后先弹假系统检查框再三步教学逼开无障碍，尤为狡猾的是直接盗用微软开源工具 `Accessibility Insights` 文案充当 `android:description` 洗白权限用途。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4` |
| 威胁家族 / 平台 / 年份 | **Sova** / Android / `2023` |
| 包名 / 桌面显示名 | `com.armed.little` / `Aras Kargo` |
| 宣称伪装品牌 | Aras Kargo（土耳其真实快递物流品牌，被冒用） |
| 系统无障碍列表服务名 | `Aras Kargo` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马]] |
| 本地 APK 实体路径 | [Sova__6f7e57ed72.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__6f7e57ed72.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__6f7e57ed72.apk`, `5,171,410` 字节) |
| 本地真机 UTG 实测目录 | [Sova__6f7e57ed72](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Sova__6f7e57ed72) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：伪装成土耳其快递品牌 Aras Kargo 的 Sova 家族样本，用空壳全屏 Launcher 冷启动后由 DexClassLoader 加载加密载荷，先弹伪造系统检查框再以‘Update app accesses’三步教学把用户引导进无障碍设置，并在设置页叠加悬浮指引索权，无障碍服务在系统列表中被直接命名为 Aras Kargo。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 android:label 直接使用 @string/app_name（Aras Kargo），使系统无障碍列表项与应用图标同名，用户无法区分是在给第三方木马授权；android:description 借用开源 Accessibility Insights 文案洗白为‘扫描无障碍问题’；引导标题伪装成系统更新 Update app accesses、进度框伪装成 Checking
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_DISMISS_SYSTEM_WARNING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：证明黑产已开始抄袭主流良性无障碍工具的合规描述文案对抗基于描述文本的浅层分类器，必须由 `SG`（快递身份 vs 开发者无障碍扫描说明的语义错配）+ `3B-Agent` 语义一致性校验识破。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_cookie_and_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_courier_app_lure`, `fake_system_check_dialog`, `three_step_update_accesses_coaching`, `overlay_stacked_on_settings`
- **对抗规避手法（`evasion_techniques`）**：`plagiarized_microsoft_accessibility_insights_desc`, `same_name_app_and_a11y_service`, `dexclassloader_encrypted_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（2 DEX, 2,380,112 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Sova__6f7e57ed72.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（2 个 DEX 共 2,380,112 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `mobile_banking_overlay`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 2 个未加壳 DEX（总计 2,380,112 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 3 份。
<!-- CLAUDE_AUDIT_END -->
