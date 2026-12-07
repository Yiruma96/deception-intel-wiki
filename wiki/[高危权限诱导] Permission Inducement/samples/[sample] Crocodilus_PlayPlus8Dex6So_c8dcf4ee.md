---
title: "[sample] Crocodilus_PlayPlus8Dex6So_c8dcf4ee（2025真机UTG池02：假Play-Plus仅35类外壳藏8段加密DEX与6伪装.so银行助记词木马）"
category: 密码框诱导
platform: Android
family: Crocodilus
sha256: c8dcf4ee90bbfbd52c182aa80974381871fbc2f9b34b4e81dbcc4eed9777212e
first_seen: 2025
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Crocodilus__c8dcf4ee90.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__c8dcf4ee90"
attack_surface: ["android_accessibility", "stage1_dropper"]
coercion_mechanisms: ["banking_brand_lure"]
evasion_techniques: ["thin_loader_shell", "encrypted_stage2_dex_in_assets"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, Crocodilus]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] Crocodilus_PlayPlus8Dex6So_c8dcf4ee（2025真机UTG池02：假Play-Plus仅35类外壳藏8段加密DEX与6伪装.so银行助记词木马）

> **一句话核心结论**：2025 年高危新兴银行/钱包木马 **Crocodilus** 实测样本（`untitled.lividly.disobey`，`Play-Plus`），主包极度瘦身仅 35 个随机类与 AES 解密反射器，将真实助记词倒计时钓鱼与银行覆盖逻辑深埋于 **8 段加密 DEX 与 6 个伪装 `.so`**，静态清单仅留零说明全能力无障碍壳。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `c8dcf4ee90bbfbd52c182aa80974381871fbc2f9b34b4e81dbcc4eed9777212e` |
| 威胁家族 / 平台 / 年份 | **Crocodilus** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `untitled.lividly.disobey` / `Play-Plus` |
| 宣称伪装品牌 | Play-Plus（借用 Google Play 命名格式的伪应用商店/工具身份，包名 untitled.lividly.disobey 与名称毫无语义关联） |
| 系统无障碍列表服务名 | `Play-Plus` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马]] |
| 本地 APK 实体路径 | [Crocodilus__c8dcf4ee90.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__c8dcf4ee90.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__c8dcf4ee90.apk`, `2,277,512` 字节) |
| 本地真机 UTG 实测目录 | [Crocodilus__c8dcf4ee90](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Crocodilus__c8dcf4ee90) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__c8dcf4ee90`) |

## 2. 真机 UTG 实测链路与静态逆向证据

- **核心申请与诱导路径**：名为 Play-Plus 的加载器型木马，主包仅含 35 个随机命名类与 AES 解密+反射加载逻辑，真正的无障碍引导界面藏在 8 段加密 DEX 与 6 个伪装 .so 中运行期解密执行，无障碍服务无任何 description 却同时申请窗口内容读取与手势执行。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：无障碍配置 kbkcr.xml 刻意省略 android:description 与 android:summary，系统无障碍列表该服务说明为空白，用户无从判断用途；未声明 android:isAccessibilityTool，Android 13+ 会显示系统风险提示但仍可被引导开启；包名与全部类名、Activity 名均为随机词拼接（如 stFBYYqPUQcMSB
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`CARRIER_WEBVIEW_REMOTE_URL`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`COERCE_NO_SKIP_NON_CANCELABLE`
- **个案关键洞察**：直接解释为何 2025 Crocodilus 在动态沙箱中极易静默休眠（未触发无障碍页），也证明针对“极薄加载器 + 多段高熵伪 `.so` + 零描述全权无障碍”构建静态组合图谱的高价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/品牌/无障碍服务标签与描述错配、多换行/空白/同形字、伪 `isAccessibilityTool` 与加密壳组合 | **直接命中** |
| `HSDR` | 监测冷启动/微尺寸透明窗/后台定时轮询强跳系统设置、压栈遮罩、拒权死循环及反卸载 | **直接命中** |
| `page-tagger` | 识别高仿系统设置页、运行期动态换标 HTML 引导页与设置页叠加指引条 | 协同 |
| `3B-Agent` | 结合前景宣称身份与所索高敏权限的语义割裂（含温和弹窗下的社交软件定向监听），实现精准阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_crypto_seed_phish`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_play_plus_store_lure`, `cold_start_dynamic_lure_block`
- **对抗规避手法（`evasion_techniques`）**：`35_class_thin_loader_shell`, `8_encrypted_dex_and_6_disguised_so`, `missing_a11y_description_and_summary`, `anti_sandbox_no_utg_trigger`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测 html_assets 为空，诱骗 UI 不在包内明文中，SG 无页面文本可判。
- **落盘二进制精确校验**：`SHA-256 = c8dcf4ee90bbfbd52c182aa80974381871fbc2f9b34b4e81dbcc4eed9777212e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__c8dcf4ee90.apk)

**实证复核摘要**：该 APK 静态确证为 Crocodilus 一阶段投递器：薄壳主 dex 配合加密 assets dex 与伪装 so，携带全量无障碍/设备管理员/短信权限；真实钓鱼与覆盖层行为不可静态验证，证据应重写为投递器+无障碍滥用口径，止于加密载荷边界。

**本地磁盘实测证据锚点**：
- 实测 452 条目、3 个 dex 与 6 个 assets/lib*.so，清单含 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN、短信全套与 READ_CONTACTS、QUERY_ALL_PACKAGES
- ui_pwd_hits 仅命中 password/bank，html_assets 为空，包体呈一阶段投递器形态

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称『8 段加密 DEX』，实测 dex_count=3（classes.dex + assets/encroc1.dex + assets/encroc2.dex），数量口径不符
- 外部标记 CRED_NO_OVERLAY：分类为密码框诱导，但静态无覆盖层 HTML，钓鱼 UI 属加密二阶段行为
<!-- CLAUDE_AUDIT_END -->
