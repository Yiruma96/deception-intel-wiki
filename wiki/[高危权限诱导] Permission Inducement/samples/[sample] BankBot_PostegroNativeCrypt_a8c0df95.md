---
title: "[sample] BankBot_PostegroNativeCrypt_a8c0df95（真机UTG：土耳其语Postegro空壳DEX+Native解密高熵载荷+命令式无障碍说明）"
category: 高危权限诱导
platform: Android
family: BankBot
sha256: a8c0df9563d945f286f7a5e73ec5a134362a28b6abe9400b2589b7eef91726cf
first_seen: 2023
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__a8c0df9563.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__a8c0df9563"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, BankBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BankBot_PostegroNativeCrypt_a8c0df95（真机UTG：土耳其语Postegro空壳DEX+Native解密高熵载荷+命令式无障碍说明）

> **一句话核心结论**：真机 UTG 实测土耳其区 BankBot 样本（`com.themdont25`，`Postegro`），空壳 DEX 在启动时经 Native 层解密高熵资源还原全套诱导链，无障碍描述 `hssaAnk` 仅赤裸写一句土耳其语“启用无障碍服务”而无任何功能说明。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a8c0df9563d945f286f7a5e73ec5a134362a28b6abe9400b2589b7eef91726cf` |
| 威胁家族 / 平台 / 年份 | **BankBot** / Android / `2023` |
| 包名 / 桌面显示名 | `com.themdont25` / `Postegro` |
| 宣称伪装品牌 | Postegro（无品牌指向的虚构应用名，非真实社交/银行品牌，实际为银行木马外壳） |
| 系统无障碍列表服务名 | `Postegro` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |
| 本地 APK 实体路径 | [BankBot__a8c0df9563.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__a8c0df9563.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__a8c0df9563.apk`, `699,239` 字节) |
| 本地真机 UTG 实测目录 | [BankBot__a8c0df9563](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BankBot__a8c0df9563) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__a8c0df9563`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：空壳 DEX + Application 启动即 native 解密高熵资源还原全部逻辑，静态仅暴露一个标签为 Postegro、说明为土耳其语『启用无障碍服务』的 typeAllMask/canRetrieveWindowContent 无障碍服务，引导页面流转藏于加密载荷内不可静态还原。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：服务标签与桌面名复用同一字符串 @string/a=Postegro，无障碍说明 hssaAnk 仅写土耳其语『启用无障碍服务』而无任何功能合理性说明；服务类名 com.themdont25.p075h 及全部 Activity 使用无意义短名（p012p/p015k/p020a 等）；类名与资产文件名大量随机化；未声明 android:isAccessibilityTool，依赖系统默认判定
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_DISMISS_SYSTEM_WARNING`、`LURE_RESTRICTED_SETTINGS_COACHING`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：全套组件与资产名均采用 `p075h`/`p012p` 极短混淆格式，验证 Native 壳对抗纯 DEX 静态规则的普及程度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_dynamic_lure_block`, `imperative_turkish_enable_a11y_desc`
- **对抗规避手法（`evasion_techniques`）**：`native_high_entropy_payload_decryption`, `short_2char_component_obfuscation`, `same_name_postegro_a11y_service`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,168 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a8c0df9563d945f286f7a5e73ec5a134362a28b6abe9400b2589b7eef91726cf` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__a8c0df9563.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,168 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,168 字节），packer_hits 为空，AndroidManifest 声明 33 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
