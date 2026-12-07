---
title: "[sample] APT_DoNot_AndroidSysOnPauseHide_fde7ca90（南亚DoNot APT-C-35：三源同名Android Sys无障碍+onPause/onBack即自禁用入口图标）"
category: APT攻击
platform: Android
family: donot
sha256: fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0
first_seen: 2019
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\donot__fde7ca904d.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\donot__fde7ca904d"
attack_surface: ["android-apt-trojanized-app"]
coercion_mechanisms: ["targeted-brand-impersonation"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, APT攻击, donot]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: local_android_pool
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] APT_DoNot_AndroidSysOnPauseHide_fde7ca90（南亚DoNot APT-C-35：三源同名Android Sys无障碍+onPause/onBack即自禁用入口图标）

> **一句话核心结论**：南亚 **DoNot Team（APT-C-35）** 安卓实测样本（`com.androidsys.app`，`Android Sys`），将应用名、无障碍标签与说明三者全部硬绑定为 `Android Sys` 冒充系统组件，冷启动单按钮直跳设置页，并在 `onPause`/`onBackPressed` 瞬间禁用桌面启动图标抹去存在痕迹。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0` |
| 威胁家族 / 平台 / 年份 | **donot** / Android / `2019` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.androidsys.app` / `Android Sys` |
| 宣称伪装品牌 | Android Sys（伪造系统级 Android 组件身份） |
| 系统无障碍列表服务名 | `Android Sys` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密]] |
| 本地 APK 实体路径 | [donot__fde7ca904d.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__fde7ca904d.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\donot__fde7ca904d.apk`, `616,911` 字节) |
| 本地真机 UTG 实测目录 | [donot__fde7ca904d](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/donot__fde7ca904d) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\donot__fde7ca904d`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：冷启动即用不可取消的原生弹窗要求为与桌面同名的 'Android Sys' 无障碍服务授权，唯一按钮直达系统无障碍设置页，并在用户离开主界面时禁用自身启动组件以切断入口。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：应用名、无障碍服务 android:label、android:description 三者同源指向 @string/app_name，使系统无障碍列表条目与桌面应用名完全一致，用户无法区分系统组件与第三方服务；代码经类名混淆（a.b/b.b.a.a 等）；onPause 与 onBackPressed 中 setComponentEnabledSetting 禁用启动组件
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`COERCE_NO_SKIP_NON_CANCELABLE`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`
- **个案关键洞察**：典型短链低噪 APT 手法：不依赖复杂炫目悬浮窗，靠极简系统伪名与“离开主界面即隐形”快速完成南亚政军目标植入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_apt_spyware`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`cold_start_non_cancelable_single_button_dialog`, `android_sys_system_component_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`onpause_onback_instant_launcher_disable`, `same_string_app_label_and_a11y_desc`, `class_obfuscation_a_b`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 361,608 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = fde7ca904d9ae72ea7e242ee31f7fbaee963937341ca2863d483300828a4c6e0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__fde7ca904d.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 361,608 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS，归类为 `apt_spearphish_chain`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 361,608 字节），packer_hits 为空，AndroidManifest 声明 24 项权限。
- 实测高敏权限/组件命中：AccessibilityNodeInfo, AccessibilityService, BIND_ACCESSIBILITY_SERVICE, READ_CONTACTS, READ_SMS, RECEIVE_SMS, SEND_SMS, WRITE_SETTINGS。
<!-- CLAUDE_AUDIT_END -->
