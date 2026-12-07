---
title: "[sample] BankBot_FlashPlayerSelfHide_e9e35896（真机UTG池01：假Flash冷启动藏图标+700ms死循环+叠加设备管理与电池白名单）"
category: 高危权限诱导
platform: Android
family: BankBot
sha256: e9e35896811349f867c961118a409ff750918955daf76b37989b0aa89da8598f
first_seen: 2019
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\BankBot__e9e3589681.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__e9e3589681"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 高危权限诱导, BankBot]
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
# [sample] BankBot_FlashPlayerSelfHide_e9e35896（真机UTG池01：假Flash冷启动藏图标+700ms死循环+叠加设备管理与电池白名单）

> **一句话核心结论**：真机 UTG 实测 BankBot 样本（`Flash Player`），冷启动立即隐藏桌面图标并以 700ms–1s 循环反复强拉无障碍页叠加居中 Toast 提示，大量辅助 Activity 标签置空隐藏任务名，同步串行收割设备管理器与电池白名单。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `e9e35896811349f867c961118a409ff750918955daf76b37989b0aa89da8598f` |
| 威胁家族 / 平台 / 年份 | **BankBot** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `abywinv.yoamhjbrsdsxshkt.zxenmspvja` / `Flash Player` |
| 宣称伪装品牌 | Adobe Flash Player（android:label=Flash Player、无障碍服务 label=Flash Player Service） |
| 系统无障碍列表服务名 | `Flash Player Service` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据]] |
| 本地 APK 实体路径 | [BankBot__e9e3589681.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__e9e3589681.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BankBot__e9e3589681.apk`, `205,254` 字节) |
| 本地真机 UTG 实测目录 | [BankBot__e9e3589681](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/BankBot__e9e3589681) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BankBot__e9e3589681`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：假冒 Adobe Flash Player 的 BankBot 家族样本，冷启动即自禁用桌面图标，随后以 700ms~1s 定时循环在未获无障碍时反复强拉系统 ACCESSIBILITY_SETTINGS 页并居中 Toast 'Enable access for \'Flash Player Service\''，全程无说明页、无取消与跳过，另叠加设备管理器与电池优化白名单索取
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名与全部类名为随机小写字符串（如 abywinv.yoamhjbrsdsxshkt.zxenmspvja.qsxsqjtwrwa）；大量 Activity 声明 android:label=""（空标签，从最近任务/弹窗中隐藏名称）；Launcher 组件在 onCreate 中 setComponentEnabledSetting(COMPONENT_ENABLED_S
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`LURE_FAKE_UPDATE_OR_INSTALL`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：与同日 Anubis `53b6cba1` 共享高度一致的 Flash Player 自藏图标 + 居中 Toast + 700ms 循环代码血缘。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_battery_whitelist`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_hide_icon_700ms_loop`, `centered_toast_enable_flash_service`
- **对抗规避手法（`evasion_techniques`）**：`empty_label_activities`, `set_component_enabled_disabled_icon_hide`, `randomized_package_and_class_names`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 270,372 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = e9e35896811349f867c961118a409ff750918955daf76b37989b0aa89da8598f` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__e9e3589681.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 270,372 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 270,372 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
