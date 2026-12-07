---
title: "[sample] RuMMS_HomoglyphMainProc_1596644c（真机UTG：拉丁/西里尔混排同形字假主进程+将无障碍曲解为统计+10秒死循环重跳）"
category: 密码框诱导
platform: Android
family: RuMMS
sha256: 1596644cdc7494082d2afb371824f10afc880d00117a3451a4c3231ec230b56c
first_seen: 2018
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\RuMMS__1596644cdc.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__1596644cdc"
attack_surface: ["android_accessibility", "sms_interception"]
coercion_mechanisms: ["fake_error_toast_jump", "throttled_relaunch_loop"]
evasion_techniques: ["homoglyph_spoofing", "system_process_name_spoof"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现, 个案逆向剖析, Android, 密码框诱导, RuMMS]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: local_android_pool
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] RuMMS_HomoglyphMainProc_1596644c（真机UTG：拉丁/西里尔混排同形字假主进程+将无障碍曲解为统计+10秒死循环重跳）

> **一句话核心结论**：真机 UTG 实测 RuMMS 样本，在应用名 `'СМC - Сooбщeниe'` 与无障碍服务名 `'Оcновной прoцесc'`（主进程）中刻意混排拉丁 `c`/`o` 与西里尔字母，全程无说明页、无取消钮，以 10 秒轮询静默重跳无障碍页并用俄语 `статистике`（统计）曲解高危无障碍权限。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `1596644cdc7494082d2afb371824f10afc880d00117a3451a4c3231ec230b56c` |
| 威胁家族 / 平台 / 年份 | **RuMMS** / Android / `2018` |
| 包名 / 桌面显示名 | `org.day.cold` / `СМC - Сooбщeниe` |
| 宣称伪装品牌 | 冒充系统级『主进程』（Оcновной прoцесc）与短信应用（СМC - Сooбщeниe，即 SMS - Message） |
| 系统无障碍列表服务名 | `Оcновной прoцесc` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍]] |
| 本地 APK 实体路径 | [RuMMS__1596644cdc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__1596644cdc.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__1596644cdc.apk`, `19,720` 字节) |
| 本地真机 UTG 实测目录 | [RuMMS__1596644cdc](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__1596644cdc) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__1596644cdc`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：冷启动即以假故障 Toast 加静默跳转 android.settings.ACCESSIBILITY_SETTINGS，并以约10秒节流的轮询死循环反复重跳，直到用户开启名为『主进程』的无障碍服务，全程无说明页、无取消按钮。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：同形字混淆：应用名与服务名中用拉丁字母 c/o 混入西里尔字母（『Сиcтeма』『Оcновной прoцесc』『прoцесc』）；无障碍配置 ercouhzjsf.xml 刻意不声明 android:description，系统列表无任何用途说明；以『статистике（统计）』指代无障碍权限，弱化敏感度；首次运行后 setComponentEnabledSetting 禁用启动器
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`
- **个案关键洞察**：语言委婉化欺骗（把全屏控屏权限称为“开启统计”）叠加跨字母表同形字混淆，为评审委员会提供“静态纯词表检测失效、需 Unicode 规范化 + 语义层识别”的实证样本。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/宣称品牌/无障碍服务标签与描述错配、空白/控制符/多换行异常及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询拉起 `ACTION_ACCESSIBILITY_SETTINGS`、设置页压栈遮罩、拒权死循环重拉及后续跨应用覆盖 | **直接命中** |
| `page-tagger` | 识别高仿系统无障碍设置页、假更新/假安全盾牌 WebView 弹窗及设置页叠加指引浮层 | 协同 |
| `3B-Agent` | 结合前景应用宣称身份与所索高敏权限的语义矛盾，阻断假更新、关盾教学与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_sms_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_error_toast_silent_settings_jump`, `10s_throttled_relaunch_loop`, `euphemistic_statistics_permission_reframing`
- **对抗规避手法（`evasion_techniques`）**：`mixed_latin_cyrillic_homoglyphs`, `system_main_process_name_spoof`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：同族高危权限组合与独立下发路径的同域 URL 在静态层可被识别。
- **落盘二进制精确校验**：`SHA-256 = 1596644cdc7494082d2afb371824f10afc880d00117a3451a4c3231ec230b56c` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__1596644cdc.apk)

**实证复核摘要**：字节级解析确认该 APK 具备无障碍服务与短信全量读写权限，并指向 hellowopung[.]com 的独立下发路径，属同族无界面短信木马。因不存在真实密码框或覆盖层 UI，应从“密码框诱导”主干改判为静默窃密投递器子轨，其“假统计名义”诱导话术仅在 MD 真机记录中出现。

**本地磁盘实测证据锚点**：
- 实测 APK 19,720 字节、单 classes.dex（21,772 字节），packer_hits 为空，sha256 与 MD 一致，可完整解析
- manifest 含 BIND_ACCESSIBILITY_SERVICE 与 READ_SMS/RECEIVE_SMS/SEND_SMS/WRITE_SMS，dex 命中 AccessibilityService；外联 hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php（已 defang）

**自查纠偏记录（较旧版报告修正项）**：
- 目录归入[密码框诱导]，但 ui_pwd_hits 为空、无 html_assets，缺乏 UI 密码框与覆盖层证据（对应 CRED_NO_OVERLAY）
- 同为 hellowopung[.]com 域名但下发路径为 e8tmlzl7zeb7jynh5ii8，与 idx=0/1/2 的路径不同，属同族不同投放
<!-- CLAUDE_AUDIT_END -->
