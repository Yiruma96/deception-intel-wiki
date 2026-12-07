---
title: "[sample] RuMMS_HomoglyphStatsAutoClick_3ba88974（真机UTG：拉丁西里尔混排主进程+曲解为统计访问+1秒后台轮询与获权自点确认）"
category: 密码框诱导
platform: Android
family: RuMMS
sha256: 3ba889748c9a431f241eb64784e78c08194e488724a9746d6a582a6275dfa4a6
first_seen: 2018
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\RuMMS__3ba889748c.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__3ba889748c"
attack_surface: ["android_accessibility", "android_sms_interception"]
coercion_mechanisms: ["euphemistic_statistics_access_lure", "auto_click_confirm_after_grant"]
evasion_techniques: ["mixed_latin_cyrillic_homoglyphs", "zero_accessibility_word_in_desc"]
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
# [sample] RuMMS_HomoglyphStatsAutoClick_3ba88974（真机UTG：拉丁西里尔混排主进程+曲解为统计访问+1秒后台轮询与获权自点确认）

> **一句话核心结论**：真机 UTG 实测 RuMMS 样本（`ru.shift.element`），在服务名 `Оcновнoй прoцeсс` 与提示词中混入拉丁 `c`/`o`/`a` 绕过正则检测，以“统计访问”避提“无障碍”，冷启动即退场转由后台 Runnable 每 10 秒强拉设置页，获权后自动点击确认并回退隐藏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `3ba889748c9a431f241eb64784e78c08194e488724a9746d6a582a6275dfa4a6` |
| 威胁家族 / 平台 / 年份 | **RuMMS** / Android / `2018` |
| 包名 / 桌面显示名 | `ru.shift.element` / `СМC - Сообщениe` |
| 宣称伪装品牌 | 冒充系统短信应用（СМС - Сообщение）并以'系统统计访问权限'名义索取无障碍 |
| 系统无障碍列表服务名 | `Оcновнoй прoцeсс` |
| 静态可见性 / 来源池 | `clear` / `MalRadar_2014_2021` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍]] |
| 本地 APK 实体路径 | [RuMMS__3ba889748c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3ba889748c.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__3ba889748c.apk`, `19,553` 字节) |
| 本地真机 UTG 实测目录 | [RuMMS__3ba889748c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__3ba889748c) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__3ba889748c`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用冷启动即静默退场，由 Application 启动的 1 秒轮询 Runnable 每约 10 秒强制拉起一个只显示俄文故障 Toast 的 Activity 并跳转系统无障碍设置页，无取消入口、拒绝后无限重跳，服务名与文案用同形字伪装成'主进程/统计访问'，获权后由无障碍服务自动点击确认键并回退界面。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：同形字混写：服务名 Оcновнoй прoцeсс 与文案 Сиcтемa/стaтистикe 中混用拉丁 c、o、a 与西里尔字母，绕过字符串比对与人工肉眼识别；无障碍服务以'主进程'命名冒充系统组件；accessibility_desc 中不含'无障碍'字样而以'统计访问'替代；入口 Activity OfferHang 冷启动即 finish()，桌面无可见界面；未声明 androi
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：与 `1596644c` 共同确认 RuMMS 家族在俄语区高度标准化地复用“拉丁-西里尔同形字 + 统计访问委婉话术 + 10 秒后台轮询”铁三角。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、伪造系统名/控制符/多换行及敏感组件组合 | **直接命中** |
| `HSDR` | 监测冷启动/后台轮询强跳系统设置、设置页叠加遮罩、拒权死循环重拉及后续跨应用覆盖/反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、假更新/假安全盾牌 WebView 浮层与设置页指引遮罩 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂，阻断假更新、关盾与非必要无障碍诱导 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_sms_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`silent_exit_plus_10s_background_runnable_relaunch`, `euphemistic_statistics_access_reframing`, `auto_click_confirm_and_back_after_grant`
- **对抗规避手法（`evasion_techniques`）**：`mixed_latin_cyrillic_homoglyphs_c_o_a`, `system_main_process_name_spoof`, `zero_accessibility_word_in_desc`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本未加固、dex 明文且专门跳转系统无障碍设置页，SG 具备可读的诱导页文本输入，但不存在任何假密码框，密码框层不适用。
- **落盘二进制精确校验**：`SHA-256 = 3ba889748c9a431f241eb64784e78c08194e488724a9746d6a582a6275dfa4a6` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__3ba889748c.apk)

**实证复核摘要**：约 19.5KB 未加固 APK，以无障碍服务叠加短信与联系人权限，指向单一 PHP 网关，属无 UI 密码框的静默短信窃取木马，应从密码框诱导子轨改判。以上为静态字节与清单层结论，运行时诱导行为未由本次数据独立验证。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 同时含 BIND_ACCESSIBILITY_SERVICE、AccessibilityService 与 READ_SMS/RECEIVE_SMS/SEND_SMS/READ_CONTACTS，ui_pwd_hits 为空。
- 唯一外联为 hxxp://hellowopung[.]com/e8tmlzl7zeb7jynh5ii8/index[.]php，dex_count=1、total_dex_bytes=21748、packer_hits 为空。

**自查纠偏记录（较旧版报告修正项）**：
- 分类标注为[密码框诱导]但 ui_pwd_hits 为空（CRED_NO_OVERLAY），实为无 UI 密码框的后台短信窃取木马
<!-- CLAUDE_AUDIT_END -->
