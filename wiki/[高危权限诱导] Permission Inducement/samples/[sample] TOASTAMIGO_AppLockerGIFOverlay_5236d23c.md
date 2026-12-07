---
title: "[sample] TOASTAMIGO_AppLockerGIFOverlay_5236d23c（真机UTG：假应用锁在系统无障碍页压栈TYPE_SYSTEM_ALERT全屏半透明GIF遮罩+800ms重弹）"
category: 高危权限诱导
platform: Android
family: TOASTAMIGO
sha256: 5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9
first_seen: 2017
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\TOASTAMIGO__5236d23c1c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TOASTAMIGO__5236d23c1c"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 高危权限诱导, TOASTAMIGO]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] TOASTAMIGO_AppLockerGIFOverlay_5236d23c（真机UTG：假应用锁在系统无障碍页压栈TYPE_SYSTEM_ALERT全屏半透明GIF遮罩+800ms重弹）

> **一句话核心结论**：真机 UTG 实测 TOASTAMIGO 样本（外壳 `Smart AppLocker`，内部实为 `com.luna.powersaver` 自动安装/广告框架），冷启动以不可取消原生弹窗阻断，跳转系统无障碍列表瞬间叠加 `TYPE_SYSTEM_ALERT` 全屏半透明 GIF 动画遮罩指引点击，拒权 800ms 即重弹、点取消直接闪退逼迫妥协。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9` |
| 威胁家族 / 平台 / 年份 | **TOASTAMIGO** / Android / `2017` |
| 包名 / 桌面显示名 | `com.agomi.applocker` / `Smart AppLocker` |
| 宣称伪装品牌 | 自称应用锁工具 App Locker（内部标签 Appz Lock Preference），代码主体实际为 com.luna.powersaver 电量/广告任务与自动安装框架 |
| 系统无障碍列表服务名 | `服务未声明 android:label，系统无障碍列表显示应用名 Smart AppLocker` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] TOASTAMIGO伪装应用锁借全屏半透明遮罩与GIF动图覆盖设置页诱导无障碍劫持国产启动器]] |
| 本地 APK 实体路径 | [TOASTAMIGO__5236d23c1c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__5236d23c1c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\TOASTAMIGO__5236d23c1c.apk`, `8,057,434` 字节) |
| 本地真机 UTG 实测目录 | [TOASTAMIGO__5236d23c1c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/TOASTAMIGO__5236d23c1c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\TOASTAMIGO__5236d23c1c`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即检测自身无障碍服务是否开启，未开启则以不可取消原生 Dialog（Attention + 教用户进设置页）阻断使用，确认后跳系统无障碍列表并立刻用 TYPE_SYSTEM_ALERT 全屏半透明 GIF 遮罩指引点击，返回未开启则 800ms 后重弹，取消即退出应用。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 com.agomi.applocker 与代码内实际命名空间 com.goami.applocker 存在拼写不一致的品牌/域名混淆；无障碍 android:description 仅声明“锁应用”，与实际 typeAllMask + canRetrieveWindowContent + canRequestFilterKeyEvents 的自动化能力范围不符；未使用同形字、activi
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_OVERLAY_MASK_OR_GUIDE`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`COERCE_OVERLAY_STACK_ON_SETTINGS`、`LURE_RESTRICTED_SETTINGS_COACHING`、`BENIGN_TRANSPARENT_RATIONALE`
- **个案关键洞察**：重要“半透明良性外观 + 过度索权”对照样本：其表面带有应用锁功能说辞（`BENIGN_TRANSPARENT_RATIONALE`），却实际索要 `typeAllMask + canRetrieveWindowContent` 并在系统设置页上压栈全屏 GIF 遮罩，需要 `HSDR + 3B-Agent` 结合功能最小必要原则精准界定越权。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | **直接命中** |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_overlay`, `android_auto_install_adware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_applocker_utility_lure`, `fullscreen_translucent_gif_overlay_on_settings`, `800ms_refusal_relaunch_and_exit_on_cancel`
- **对抗规避手法（`evasion_techniques`）**：`package_vs_code_typosquat_agomi_goami`, `minimal_lock_app_description_hiding_full_control`, `type_system_alert_overlay_guidance`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 7,102,884 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 5236d23c1c97fbf88f6aea34a2eaceaed085224d65d2322e94a8f5bc0a8002e9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TOASTAMIGO__5236d23c1c.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 7,102,884 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 7,102,884 字节），packer_hits 为空，AndroidManifest 声明 18 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, PACKAGE_USAGE_STATS, SYSTEM_ALERT_WINDOW, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
