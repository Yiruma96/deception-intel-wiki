---
title: "[sample] Cerberus_15SpacesBlankLabel_a8ecd437（2024真机UTG池02：15个连续空格作桌面名+土耳其语命令式无障碍名+4个NoDisplay隐匿Activity）"
category: 高危权限诱导
platform: Android
family: Cerberus
sha256: a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b
first_seen: 2024
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Cerberus__a8ecd43776.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Cerberus__a8ecd43776"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse", "device-admin-anti-uninstall"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, Cerberus]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Cerberus_15SpacesBlankLabel_a8ecd437（2024真机UTG池02：15个连续空格作桌面名+土耳其语命令式无障碍名+4个NoDisplay隐匿Activity）

> **一句话核心结论**：2024 年 Pool-02 实测 Cerberus 样本（`com.safe.census`），桌面应用名由 **15 个连续空格**构成实现无字隐身，搭配 4 个 `NoDisplay + excludeFromRecents` 空标签活动，而系统无障碍列表直接呈现命令式土耳其语 `'Lütfen izin Veriniz'`（请授予权限）诱骗点击。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b` |
| 威胁家族 / 平台 / 年份 | **Cerberus** / Android / `2024` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.safe.census` / `—` |
| 宣称伪装品牌 | com.safe.census（名义为『census 人口普查』类工具，实际为 Cerberus 系银行木马） |
| 系统无障碍列表服务名 | `Lütfen izin Veriniz` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Cerberus 无障碍覆盖与短信拦截Android银行木马]] |
| 本地 APK 实体路径 | [Cerberus__a8ecd43776.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__a8ecd43776.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Cerberus__a8ecd43776.apk`, `1,134,158` 字节) |
| 本地真机 UTG 实测目录 | [Cerberus__a8ecd43776](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Cerberus__a8ecd43776) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Cerberus__a8ecd43776`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：空白名伪装 + 二阶段加密 DEX 加载器：静态仅暴露土耳其语诱导性无障碍服务标签『Lütfen izin Veriniz』且无 description、无包名白名单的全屏读取无障碍服务，真正的申请引导流程藏在 assets 加密载荷中运行期解密注入。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：桌面 android:label 为 15 个空格；多个 Activity（fyygvslonj、dpugiw、lvawixefqmeze、hkmetfanmljay）label 为空串且 theme=NoDisplay/excludeFromRecents；类名与成员名全量随机化（RUnIiIeYsTrTmDeJoKxMkFpEbWxUd 等）；无障碍配置 iwxj.xm
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_RESTRICTED_SETTINGS_COACHING`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`TRIG_COLD_START_BLOCK`、`CARRIER_OVERLAY_MASK_OR_GUIDE`
- **个案关键洞察**：“15 空格桌面名 + 命令式无障碍标签”属于极强静态异常特征，`SG` 对纯空白应用名可直接输出高危告警。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`turkish_imperative_please_grant_a11y_label`
- **对抗规避手法（`evasion_techniques`）**：`15_spaces_blank_app_label`, `four_nodisplay_exclude_recents_empty_activities`, `missing_a11y_description`, `encrypted_assets_stage2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 1,474,732 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = a8ecd437766e7960bf5002c553dc047f50db750818bee1a3f0ffdff1633f0d1b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Cerberus__a8ecd43776.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 1,474,732 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 1,474,732 字节），packer_hits 为空，AndroidManifest 声明 35 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, BIND_DEVICE_ADMIN, QUERY_ALL_PACKAGES, READ_CONTACTS, READ_SMS, RECEIVE_SMS, REQUEST_INSTALL_PACKAGES；内嵌 HTML/JS 资产 4 份。
<!-- CLAUDE_AUDIT_END -->
