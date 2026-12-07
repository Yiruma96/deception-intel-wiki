---
title: "[sample] Lucy_57NewlinesLeftEdgeAutoClick_dac40ca7（真机UTG：57个连续换行挤出警告+左缘遮罩+获权自动点击系统授权窗）"
category: 高危权限诱导
platform: Android
family: Lucy
sha256: dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Lucy__dac40ca71d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__dac40ca71d"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, Lucy]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] Lucy_57NewlinesLeftEdgeAutoClick_dac40ca7（真机UTG：57个连续换行挤出警告+左缘遮罩+获权自动点击系统授权窗）

> **一句话核心结论**：真机 UTG 实测 Lucy 高对抗样本（`Video Player`），在无障碍标签 `Android Video Optimization` 后暴力填充约 **57 个连续换行符加句点**将系统安全警示彻底顶出屏幕外，并配合长篇开源播放器论述掩护读屏/手势能力，获权瞬间拉起左缘悬浮遮罩并自动点击系统授权弹窗。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0` |
| 威胁家族 / 平台 / 年份 | **Lucy** / Android / `2020` |
| 包名 / 桌面显示名 | `dtlrquunob.ntrbhppvnr.dbawnbxoxz` / `Video Player` |
| 宣称伪装品牌 | Android Video Optimization（伪装成系统级视频流优化/开源视频播放器优化组件） |
| 系统无障碍列表服务名 | `Android Video Optimization \n\n\n\n\n\n\n\n\n \n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n.` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] Lucy移动端DaaS勒索投递器借35重换行挤出警告与伪视频优化诱导无障碍自授权]] |
| 本地 APK 实体路径 | [Lucy__dac40ca71d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__dac40ca71d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Lucy__dac40ca71d.apk`, `321,982` 字节) |
| 本地真机 UTG 实测目录 | [Lucy__dac40ca71d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Lucy__dac40ca71d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Lucy__dac40ca71d`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：以'视频播放器需要开启 Android Video Optimization 才能继续观看'为借口，用不可取消的原生 AlertDialog 一键跳转系统无障碍设置页并在返回后循环重弹，同时在系统无障碍列表用约 57 个换行把服务标签撑出屏幕、以开源播放器长文掩盖读取屏幕与派发手势能力，获权后立即加左缘悬浮遮罩并自动点击系统授权弹窗。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 服务标签 fake_label 在'Android Video Optimization'后填充约 57 个换行再加一个句点，把系统无障碍列表中'该服务可读取屏幕全部内容'的警示行推出可视区域；2) android:description 使用大段开源视频播放器优越性论述（采购门槛、私有源码、许可费用、安全补丁），只字不提 canRetrieveWindowContent/dispatc
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`LURE_FAKE_UPDATE_OR_INSTALL`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`LURE_RESTRICTED_SETTINGS_COACHING`
- **个案关键洞察**：对比 Wave 13 的 35 换行版，本样本将换行挤出升级至 57 行以适配更高分辨率大屏手机，凸显该对抗技巧的持续工程化演进。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | **直接命中** |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_ransomware_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_video_optimization_lure`, `non_cancelable_alertdialog_refusal_loop`, `57_newline_warning_push_offscreen`, `post_grant_left_edge_overlay_and_auto_click`
- **对抗规避手法（`evasion_techniques`）**：`57_newlines_in_a11y_label`, `long_open_source_essay_a11y_description`, `left_edge_mask_auto_grant`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 164,468 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = dac40ca71dab0a40ed4d7de64b463f7b91ecd473a279451788369087edfff8d0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Lucy__dac40ca71d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 164,468 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 164,468 字节），packer_hits 为空，AndroidManifest 声明 13 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW, dispatchGesture。
<!-- CLAUDE_AUDIT_END -->
