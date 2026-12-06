---
title: "[sample] RuMMS_962msPollHomoglyphProc_05c54c9c（真机UTG池01：962ms轮询+每9.77秒俄语故障Toast重跳+同形字Систeмный прoцecc）"
category: 密码框诱导
platform: Android
family: RuMMS
sha256: 05c54c9c0840a86e6358bc7ca93985aec36d03bcbad3d961952c2e23bf797222
first_seen: 2018
parent_event: "[[[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__05c54c9c08.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__05c54c9c08"
attack_surface: ["android_accessibility", "android_sms_interception"]
coercion_mechanisms: ["962ms_poll_9_77s_toast_relaunch_loop", "auto_click_confirm_after_grant"]
evasion_techniques: ["mixed_latin_cyrillic_homoglyphs", "headless_no_main_ui", "missing_a11y_description"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, RuMMS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] RuMMS_962msPollHomoglyphProc_05c54c9c（真机UTG池01：962ms轮询+每9.77秒俄语故障Toast重跳+同形字Систeмный прoцecc）

> **一句话核心结论**：真机 UTG 实测 RuMMS 精确节拍样本（`ru.calendar.pen`，`'СMС - Пoсланиe'`），无可见主界面，靠 962ms 后台轮询每 9.77 秒弹出俄语系统异常 Toast 并强跳无障碍设置页诱开同形字服务 `'Систeмный прoцecc'`（系统进程），获权即自点确认。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `05c54c9c0840a86e6358bc7ca93985aec36d03bcbad3d961952c2e23bf797222` |
| 威胁家族 / 平台 / 年份 | **RuMMS** / Android / `2018` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `ru.calendar.pen` / `СMС - Пoсланиe` |
| 宣称伪装品牌 | Систeмный прoцecc（系统进程／系统统计组件） |
| 系统无障碍列表服务名 | `Систeмный прoцecc` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍]] |
| 本地 APK 实体路径 | [RuMMS__05c54c9c08.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__05c54c9c08.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__05c54c9c08.apk`, `19,559` 字节) |
| 本地真机 UTG 实测目录 | [RuMMS__05c54c9c08](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__05c54c9c08) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__05c54c9c08`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用无可见主界面，靠 962ms 后台轮询检测无障碍授权状态，未授权即每 9.77 秒用一条俄语『系统运行不正常』Toast 后强制跳转系统无障碍设置，服务名伪装成『Систeмный прoцecc（系统进程）』并省略用途说明，获权后还能用无障碍节点自行点击确认按钮。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍服务标签冒用系统组件名义『Систeмный прoцecc』；标签与文案中使用西里尔/拉丁同形字混排（Сиcтeма 的 c、прoцecc 的 o/e 实为拉丁字符），规避肉眼与关键字比对；服务 meta-data 指向的 res/xml/pkhjk.xml 未声明 android:description，系统无障碍列表不显示任何用途说明；Launcher 页 M
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：精确到毫秒级的 962ms/9.77s 节拍特征为 `HSDR` 周期性重跳检测算法提供真实时间窗标定依据。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_sms_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`962ms_poll_9_77s_toast_relaunch_loop`, `auto_click_confirm_after_grant`
- **对抗规避手法（`evasion_techniques`）**：`mixed_latin_cyrillic_homoglyphs`, `headless_no_main_ui`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
