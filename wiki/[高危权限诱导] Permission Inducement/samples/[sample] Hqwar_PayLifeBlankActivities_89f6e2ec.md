---
title: "[sample] Hqwar_PayLifeBlankActivities_89f6e2ec（真机UTG：冒充PayLife银行卡安全+十余空标签excludeFromRecents跳板+字节数组反射）"
category: 高危权限诱导
platform: Android
family: Hqwar
sha256: 89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270
first_seen: 2019
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Hqwar__89f6e2ecfb.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__89f6e2ecfb"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Hqwar]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Hqwar_PayLifeBlankActivities_89f6e2ec（真机UTG：冒充PayLife银行卡安全+十余空标签excludeFromRecents跳板+字节数组反射）

> **一句话核心结论**：真机 UTG 实测 Hqwar 投放器，冒充欧洲支付安全品牌 `PayLife Kartensicherheit`，Manifest 声明零描述的 `PayLife` 无障碍服务与十余个空标签 `excludeFromRecents/singleTask` 隐蔽跳板 Activity，真实实现类由启动时字节数组解密反射装载。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270` |
| 威胁家族 / 平台 / 年份 | **Hqwar** / Android / `2019` |
| 包名 / 桌面显示名 | `com.pagkijxim.tycdlm` / `PayLife Kartensicherheit` |
| 宣称伪装品牌 | PayLife（银行卡/支付安全工具） |
| 系统无障碍列表服务名 | `PayLife` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案]] |
| 本地 APK 实体路径 | [Hqwar__89f6e2ecfb.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__89f6e2ecfb.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Hqwar__89f6e2ecfb.apk`, `466,620` 字节) |
| 本地真机 UTG 实测目录 | [Hqwar__89f6e2ecfb](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hqwar__89f6e2ecfb) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Hqwar__89f6e2ecfb`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：无障碍服务仅在 Manifest 中以 PayLife 名义声明，实现类与全部引导/跳转逻辑缺失于包内 DEX，由 Application 启动时的字节数组解密与反射装载二阶段载荷后运行期生成。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务未声明 android:description，系统无障碍列表只显示品牌名 PayLife 而无功能说明；十余个引导类 Activity 全部 android:label="" 且共用图标 @drawable/gnovtvwmsveg，多数叠加 excludeFromRecents/singleTask 使入口名不可见；类名与字段名为随机化乱码（SCoGtet、IZTjtACHVQ、
- **命中自动化行为模式标签**：`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：十余个空标签 + `excludeFromRecents` 隐身跳板活动阵列专门用于切断人工取证与任务栈追踪。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | 辅助 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_paylife_card_security_lure`
- **对抗规避手法（`evasion_techniques`）**：`byte_array_reflection_stage2_loader`, `ten_empty_label_exclude_from_recents_activities`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 357,308 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hqwar__89f6e2ecfb.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 357,308 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 357,308 字节），packer_hits 为空，AndroidManifest 声明 22 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
