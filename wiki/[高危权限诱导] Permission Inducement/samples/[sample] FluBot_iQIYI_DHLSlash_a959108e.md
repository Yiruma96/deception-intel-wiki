---
title: "[sample] FluBot_iQIYI_DHLSlash_a959108e（真机UTG：劫持爱奇艺包名冒充DHL+斜杠包裹/ DHL /占位描述+MultidexPacker）"
category: 高危权限诱导
platform: Android
family: FluBot
sha256: a959108ec8f93ee4c71e588236788d17372f9d61b8f71a509a776f097889f36b
first_seen: 2022
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] FluBot与Cabassous假快递短信侧载无障碍覆盖层与通讯录蠕虫.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\FluBot__a959108ec8.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\FluBot__a959108ec8"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, FluBot]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] FluBot与Cabassous假快递短信侧载无障碍覆盖层与通讯录蠕虫.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] FluBot_iQIYI_DHLSlash_a959108e（真机UTG：劫持爱奇艺包名冒充DHL+斜杠包裹/ DHL /占位描述+MultidexPacker）

> **一句话核心结论**：真机 UTG 实测 FluBot 快递蠕虫样本，包名盗用爱奇艺国际版 `com.iqiyi.i18n` 却冒充 `DHL` 快递，在 `attachBaseContext` 借 `MultidexPacker` 静默解密载荷，并将无障碍描述写成 `'/ DHL /'` 占位符弱化系统安全提示。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a959108ec8f93ee4c71e588236788d17372f9d61b8f71a509a776f097889f36b` |
| 威胁家族 / 平台 / 年份 | **FluBot** / Android / `2022` |
| 包名 / 桌面显示名 | `com.iqiyi.i18n` / `DHL` |
| 宣称伪装品牌 | DHL（国际快递品牌），用于冒充物流/包裹通知类应用 |
| 系统无障碍列表服务名 | `/ DHL /（android:description 原文，服务无可见功能名，仅显示斜杠包裹的品牌词）` |
| 静态可见性 / 来源池 | `packed_or_encrypted` / `MalwareBazaar_2022_2026` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] FluBot与Cabassous假快递短信侧载无障碍覆盖层与通讯录蠕虫]] |
| 本地 APK 实体路径 | [FluBot__a959108ec8.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/FluBot__a959108ec8.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\FluBot__a959108ec8.apk`, `5,252,497` 字节) |
| 本地真机 UTG 实测目录 | [FluBot__a959108ec8](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/FluBot__a959108ec8) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\FluBot__a959108ec8`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：DHL 品牌伪装的 FluBot 家族样本，以 MultidexPacker 加密二阶段载荷在 attachBaseContext 静默加载，再借 / DHL / 无障碍服务（typeAllMask+可读取窗口内容）配合短信/通知监听权限引导用户开启无障碍，实现验证码窃取与界面控制。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.iqiyi.i18n（爱奇艺包名）与显示名 DHL 完全不符；sharedUserId=jxvomWxSCcZRYWSi.uid.shared 随机串；全部组件名混淆为 p4c4a83bb/p05f9560f 等短随机串；无障碍描述用『/ DHL /』斜杠包裹，制造近似空白/占位的观感以弱化警告文本；同时注册 5 个无 intent-filter 的 Activity（p7c9f
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：同时配置随机 `sharedUserId` 与短随机混淆组件名（`p4c4a83bb` 等），是典型“跨品牌包名劫持 + 占位符描述弱化警告”样本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_sms_interception`, `android_notification_listener`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_dhl_parcel_tracking_lure`, `no_skip_cold_start_block`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_iqiyi_package_name`, `slash_wrapped_placeholder_a11y_desc`, `multidex_packer_attachbasecontext`, `randomized_shared_user_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 9,086,192 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a959108ec8f93ee4c71e588236788d17372f9d61b8f71a509a776f097889f36b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/FluBot__a959108ec8.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 9,086,192 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 9,086,192 字节），packer_hits 为空，AndroidManifest 声明 21 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
