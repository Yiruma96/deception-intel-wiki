---
title: "[sample] Anubis_FlashAlarmToast_53b6cba1（真机UTG池01：假Flash自禁用图标+Alarm循环+云控居中Toast引导+假系统错误防卸载）"
category: 高危权限诱导
platform: Android
family: Anubis
sha256: 53b6cba10003af1392b9f30c98699b891711ffb94be2812d184a40abfd890641
first_seen: 2019
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Anubis__53b6cba100.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__53b6cba100"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 高危权限诱导, Anubis]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Anubis_FlashAlarmToast_53b6cba1（真机UTG池01：假Flash自禁用图标+Alarm循环+云控居中Toast引导+假系统错误防卸载）

> **一句话核心结论**：真机 UTG 实测 Anubis 样本（`Flash Player`），首次启动即自禁用桌面图标转由后台 `Alarm` 周期强跳设置页并叠加云端可配居中 Toast `'Enable access for Flash Player Service'`，获权即启动全量击键记录并弹假系统错误阻断卸载。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `53b6cba10003af1392b9f30c98699b891711ffb94be2812d184a40abfd890641` |
| 威胁家族 / 平台 / 年份 | **Anubis** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `partial_dynamic_or_remote` |
| 包名 / 桌面显示名 | `kovvkynlzyyy.dfpn.iablbixbxg` / `Flash Player` |
| 宣称伪装品牌 | Flash Player（冒充 Adobe Flash Player 播放器） |
| 系统无障碍列表服务名 | `Flash Player Service` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Anubis伪装工具应用上架商店诱开无障碍并劫持数百金融覆盖层]] |
| 本地 APK 实体路径 | [Anubis__53b6cba100.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__53b6cba100.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Anubis__53b6cba100.apk`, `204,938` 字节) |
| 本地真机 UTG 实测目录 | [Anubis__53b6cba100](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Anubis__53b6cba100) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Anubis__53b6cba100`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以 'Flash Player' 为名、图标自禁用后由后台 Alarm 循环驱动，用无说明文案的 Activity 直接静默跳转 ACCESSIBILITY_SETTINGS，再叠加云端可配置的居中 Toast 'Enable access for Flash Player Service' 引导开启，获权后立即监听全部无障碍事件做键盘记录并弹假系统错误阻止卸载。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：全部类名/包名随机化（kovvkynlzyyy.dfpn.iablbixbxg、gameaitvkv、qycizhfz.vchruwbih 等）；launcher Activity 首次运行后 setComponentEnabledSetting(DISABLED) 自禁用，图标从桌面消失以躲避用户排查；多个 Activity 声明 android:label="" 空标签
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`
- **个案关键洞察**：云控动态下发 Toast 提示文案使静态文本特征难以覆盖全部话术变体，必须结合设置页叠层/居中 Toast 行为捕获。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_keylogger_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`icon_self_disable_alarm_relaunch_loop`, `cloud_configurable_centered_toast_on_settings`, `fake_system_error_anti_uninstall`
- **对抗规避手法（`evasion_techniques`）**：`set_component_enabled_disabled_icon_hide`, `randomized_package_and_class_names`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 269,824 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 53b6cba10003af1392b9f30c98699b891711ffb94be2812d184a40abfd890641` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Anubis__53b6cba100.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 269,824 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 269,824 字节），packer_hits 为空，AndroidManifest 声明 23 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, PACKAGE_USAGE_STATS, READ_CONTACTS, READ_SMS, RECEIVE_SMS。
<!-- CLAUDE_AUDIT_END -->
