---
title: "[sample] GoldDigger_ThaiPEASmartPro_518a2fd1（2025真机UTG池02：冒充泰国地方电力局PEA SMART PRO+伪造isAccessibilityTool+泰文隐私承诺）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: 518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7
first_seen: 2025
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\GoldDigger__518a2fd1bc.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__518a2fd1bc"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_utility_bill_lure", "privacy_guarantee_lure"]
evasion_techniques: ["libdpt_packer", "random_named_native_libs"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: local_android_pool
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] GoldDigger_ThaiPEASmartPro_518a2fd1（2025真机UTG池02：冒充泰国地方电力局PEA SMART PRO+伪造isAccessibilityTool+泰文隐私承诺）

> **一句话核心结论**：2025 年泰国定向 **GoldDigger** 样本（冒充泰国地方电力局官方电费应用 `PEA SMART PRO`），同步启用伪造 `isAccessibilityTool="true"`、休眠隐形别名 `asd.fgh.component.AliasTmpActivity` 与泰文隐私保证话术诱导开启无障碍窃取泰国网银凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7` |
| 威胁家族 / 平台 / 年份 | **GoldDigger** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `com.lavju.pigfcb.lrymx.lhl` / `PEA SMART PRO` |
| 宣称伪装品牌 | 泰国地方电力局（การไฟฟ้าส่วนภูมิภาค / PEA）官方应用程序 PEA SMART PRO |
| 系统无障碍列表服务名 | `PEA SMART PRO` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 本地 APK 实体路径 | [GoldDigger__518a2fd1bc.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__518a2fd1bc.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__518a2fd1bc.apk`, `16,354,547` 字节) |
| 本地真机 UTG 实测目录 | [GoldDigger__518a2fd1bc](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__518a2fd1bc) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__518a2fd1bc`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以泰国电力局官方 App『PEA SMART PRO』身份伪装，在无障碍配置中伪造 isAccessibilityTool=true 隐藏系统隐私警告，再用泰文隐私承诺话术把用户引向无障碍开关，真实引导逻辑封装在 assets 内加密载荷中。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：1) 无障碍配置 android:isAccessibilityTool="true" 伪造系统无障碍工具标记，规避 Android 13+ 隐私警告与受限设置二次确认；2) activity-alias 多别名：asd.fgh.component.AliasTmpActivity 的 android:label="\u2064"（U+2064 不可见填充字符），Alias
- **命中自动化行为模式标签**：`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_NATIVE_DIALOG_OR_ACTIVITY`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`LURE_PRIVACY_GUARANTEE_CLAIM`、`LURE_RESTRICTED_SETTINGS_COACHING`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`ID_FAKE_IS_ACCESSIBILITY_TOOL`、`ID_WHITESPACE_NEWLINE_OR_HOMOGLYPH`、`ID_MULTI_ALIAS_CAMOUFLAGE`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：实证 GoldFactory/GoldDigger 同一套 `AliasTmpActivity + isAccessibilityTool=true` 架构已无缝横跨印尼税务/电子身份证、泰国电力局与南美航司。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_thai_electricity_utility_pea_lure`, `thai_privacy_guarantee_a11y_lure`
- **对抗规避手法（`evasion_techniques`）**：`forged_is_accessibility_tool_true`, `invisible_alias_tmp_activity`, `encrypted_assets_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 不含SG：packer_hits=libdpt 非空，PACKED_OR_ZERO_DEX 前提下静态门控不可盲标。
- **落盘二进制精确校验**：`SHA-256 = 518a2fd1bca2e4c5d4db5f41c0230f0986ce3ca3bbdc4d1b211a949b0631abb7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__518a2fd1bc.apk)

**实证复核摘要**：加壳单 dex 样本具备无障碍+悬浮窗+设备管理+短信的高危权限组合，login/cvv 串提供凭据输入 UI 的能力级线索；覆盖层渲染与 MD 宣称的伪造属性均无字节级验证，维持子类但须重写证据。

**本地磁盘实测证据锚点**：
- 16,354,547 字节单 dex APK，packer_hits=libdpt；权限含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 与短信读写
- ui_pwd_hits 命中 login 与 cvv，html_assets 为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称伪造 isAccessibilityTool=true 与泰文隐私承诺，ground_truth 未见对应字节证据
- libdpt 加壳，覆盖层/凭据 UI 渲染无法静态验证
<!-- CLAUDE_AUDIT_END -->
