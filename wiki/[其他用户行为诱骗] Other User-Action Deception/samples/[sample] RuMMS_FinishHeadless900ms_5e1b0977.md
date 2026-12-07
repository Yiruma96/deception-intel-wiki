---
title: "[sample] RuMMS_FinishHeadless900ms_5e1b0977（真机UTG池01：启动即finish无界面外壳+900ms自循环+同形字Ocнoвнoй прoцecc）"
category: 密码框诱导
platform: Android
family: RuMMS
sha256: 5e1b0977286ed7904ed068c6ce210e88d2e6330c295d1fce6a239490590b5ff4
first_seen: 2018
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\RuMMS__5e1b097728.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__5e1b097728"
attack_surface: ["android_accessibility", "sms_interception"]
coercion_mechanisms: ["headless_finish_loop", "fake_system_fault_toast"]
evasion_techniques: ["homoglyph_app_name", "missing_a11y_description"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 真机UTG复现池01, 个案逆向剖析, Android, 密码框诱导, RuMMS]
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
# [sample] RuMMS_FinishHeadless900ms_5e1b0977（真机UTG池01：启动即finish无界面外壳+900ms自循环+同形字Ocнoвнoй прoцecc）

> **一句话核心结论**：真机 UTG 实测 RuMMS 变体（`com.difficult.alarm`，`'СМС - Соoбщeние'`），入口 Activity 启动立即 `finish()` 营造无界面假象，后台 `Application` 以 900ms 轮询每 10 秒强拉无障碍页逼开混排拉丁 `O`/`o`/`c` 的 `'Ocнoвнoй прoцecc'`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `5e1b0977286ed7904ed068c6ce210e88d2e6330c295d1fce6a239490590b5ff4` |
| 威胁家族 / 平台 / 年份 | **RuMMS** / Android / `2018` |
| 实测池分类 / 静态可见性 | `Pool01_ReproA11y` / `clear` |
| 包名 / 桌面显示名 | `com.difficult.alarm` / `СМС - Соoбщeние` |
| 宣称伪装品牌 | 伪装为系统短信应用（СМС - Сообщение）与名为『Основной процесс（主进程）』的系统核心组件 |
| 系统无障碍列表服务名 | `Ocнoвнoй прoцecc` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] RuMMS银行短信木马借拉丁西里尔同形字混排与9.8秒周期透明跳板死循环逼开无障碍]] |
| 本地 APK 实体路径 | [RuMMS__5e1b097728.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__5e1b097728.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\RuMMS__5e1b097728.apk`, `19,591` 字节) |
| 本地真机 UTG 实测目录 | [RuMMS__5e1b097728](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/RuMMS__5e1b097728) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\RuMMS__5e1b097728`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：应用无任何引导说明页，靠 Application 内 900ms 自循环在检测到无障碍未开启时每约 10 秒用伪造『系统故障』Toast 并强制跳转系统无障碍设置页，图标 Activity 直接 finish 形成无界面外壳与拒权循环。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：多处同形字混排：应用名 Соoбщeние 与标题 Ocнoвнoй 中拉丁 o/O/c 与西里尔 о/с 混用，规避字符串比对与肉眼识别；无障碍服务 meta-data 不设 android:description 使系统设置页无任何功能说明；启动 Activity 立即 finish() 造成『无界面应用』假象；类名全部随机化（Chimpanzee/Functional
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`TRIG_BACKGROUND_OR_NOTIF_RELAUNCH`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_SYSTEM_ERROR_OR_OPTIMIZE`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`
- **个案关键洞察**：至此 `01_复现无障碍页面` 基准池中全部 RuMMS 样本实现 100% 逆向覆盖，印证跨版本高度一致的同形字与定时强跳特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_sms_interception`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`instant_finish_headless_900ms_loop`, `fake_system_fault_toast_settings_jump`
- **对抗规避手法（`evasion_techniques`）**：`mixed_latin_cyrillic_homoglyphs_o_c`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：高危无障碍+短信权限组合与同族下发 URL 在静态清单与 dex 串中可直接识别。
- **落盘二进制精确校验**：`SHA-256 = 5e1b0977286ed7904ed068c6ce210e88d2e6330c295d1fce6a239490590b5ff4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/RuMMS__5e1b097728.apk)

**实证复核摘要**：静态元数据与 dex 串证实这是一款具备无障碍接入与短信全链路权限的无界面短信木马，且与同批样本共用同一下发路径。因无任何 UI 密码框或覆盖层证据，不宜继续挂在“密码框诱导”主干；行为级外壳逻辑仅停留在 MD 记录层面，本次核验止于静态元数据边界。

**本地磁盘实测证据锚点**：
- 实测 APK 19,591 字节、单 classes.dex（21,884 字节），packer_hits 为空，sha256 与 MD 记录一致，可完整静态解析
- manifest 含 BIND_ACCESSIBILITY_SERVICE 与 READ_SMS/SEND_SMS/RECEIVE_SMS；dex 命中 AccessibilityService；外联 hxxp://hellowopung[.]com/g4lihra9pa66wsotb3ne/index[.]php（已 defang）

**自查纠偏记录（较旧版报告修正项）**：
- 目录归入[密码框诱导]，但 ui_pwd_hits 为空、无 html_assets，不存在真实密码框或银行覆盖层（对应 CRED_NO_OVERLAY）
- MD 声称“启动即 finish 无界面外壳+900ms 自循环”，ground_truth 仅能佐证无 UI 资产与空密码框命中，节拍逻辑未做代码级核验
<!-- CLAUDE_AUDIT_END -->
