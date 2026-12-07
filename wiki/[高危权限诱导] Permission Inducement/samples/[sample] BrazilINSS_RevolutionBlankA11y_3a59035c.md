---
title: "[sample] BrazilINSS_RevolutionBlankA11y_3a59035c（2026真机UTG池02：巴西社保INSS残留+无障碍名与描述双置空+获权800ms全屏黑遮罩自点录屏）"
category: 高危权限诱导
platform: Android
family: Unattributed
sha256: 3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b
first_seen: 2026
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Unattributed__3a59035ce3.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__3a59035ce3"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, Unattributed]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] BrazilINSS_RevolutionBlankA11y_3a59035c（2026真机UTG池02：巴西社保INSS残留+无障碍名与描述双置空+获权800ms全屏黑遮罩自点录屏）

> **一句话核心结论**：2026 年巴西 `PixRevolution` 关联实样（`com.fenixeye.rvl`，资源残留 `meu.inss.gov.br` 社保仿冒），将无障碍名称与描述双双置为空串导致系统列表出现空白条目，教学页却指导开启 `Revolution`，获权 800ms 即弹全屏黑遮罩自动点确屏幕共享并阻断撤权。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b` |
| 威胁家族 / 平台 / 年份 | **Unattributed** / Android / `2026` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.fenixeye.rvl` / `2MainShhhh` |
| 宣称伪装品牌 | Revolution（HTML 教学页要求用户选择并启用名为 Revolution 的无障碍服务；资源中另残留 meu.inss.gov.br 巴西社保仿冒线索） |
| 系统无障碍列表服务名 | `空字符串（accessibility_service_label = ""，系统无障碍列表显示空白条目，描述 accessibility_service_description 亦为空）` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵]] |
| 本地 APK 实体路径 | [Unattributed__3a59035ce3.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__3a59035ce3.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__3a59035ce3.apk`, `887,767` 字节) |
| 本地真机 UTG 实测目录 | [Unattributed__3a59035ce3](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Unattributed__3a59035ce3) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__3a59035ce3`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即以本地葡语 HTML 教学页诱导用户进系统无障碍设置，服务名与描述被置空、页面却宣称服务叫 Revolution，获权后 800ms 自启回前台并用全屏黑遮罩与节点自动点击完成屏幕共享授权及反撤权。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务 label 与 description 均置为空字符串，使用户在系统列表中只能看到无名称/无说明的空白条目，无法核对真实身份；应用名 2MainShhhh 无语义噪声化；教学页与系统列表名称不一致（Revolution vs 空白）；服务器地址用 Base64 字符串并在运行时解码校验（aHR0cDovLzIwMC4xNTQuMTI1…）；业务类大量 R8 混淆
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_WEBVIEW_LOCAL_HTML`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`LURE_RESTRICTED_SETTINGS_COACHING`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：教学页宣称名（`Revolution`）与系统无障碍列表真实条目（空串 `""`）完全脱节，且 800ms 黑屏自动点确录屏的时序极短，验证必须在无障碍授权前前置阻断。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_media_projection`, `android_anti_uninstall`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`portuguese_html_revolution_a11y_guide`, `post_grant_800ms_fullscreen_black_overlay_auto_screen_share`
- **对抗规避手法（`evasion_techniques`）**：`empty_string_a11y_label_and_description`, `noisy_app_name_2mainshhhh`, `base64_runtime_c2_decode`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 710,616 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__3a59035ce3.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 710,616 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, createVirtualDisplay，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 710,616 字节），packer_hits 为空，AndroidManifest 声明 11 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, MediaProjection, createVirtualDisplay, dispatchGesture；内嵌 HTML/JS 资产 1 份。
<!-- CLAUDE_AUDIT_END -->
