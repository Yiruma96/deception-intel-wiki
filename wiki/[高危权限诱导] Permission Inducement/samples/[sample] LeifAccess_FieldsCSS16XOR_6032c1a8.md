---
title: "[sample] LeifAccess_FieldsCSS16XOR_6032c1a8（真机UTG池02：假SystemSecurityServices用assets/fields.css伪装二阶段DEX+Base64加16轮XOR+guide.gif）"
category: 高危权限诱导
platform: Android
family: LeifAccess
sha256: 6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969
first_seen: 2020
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\LeifAccess__6032c1a8b5.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\LeifAccess__6032c1a8b5"
attack_surface: ["android-accessibility-service-abuse", "high-risk-permission-escalation"]
coercion_mechanisms: ["accessibility-permission-inducement"]
evasion_techniques: ["android-manifest-permission-abuse"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 反沙箱未触发池02, 个案逆向剖析, Android, 高危权限诱导, LeifAccess]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: local_android_pool
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX.md"
deception_subtype: android_accessibility_abuse
analysis_depth: deep_byte_verified
audit_verified_by: "deterministic-apk-manifest-dex-forensics"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] LeifAccess_FieldsCSS16XOR_6032c1a8（真机UTG池02：假SystemSecurityServices用assets/fields.css伪装二阶段DEX+Base64加16轮XOR+guide.gif）

> **一句话核心结论**：Pool-02 实测 **LeifAccess** 样本（`SystemSecurityServices`），全部敏感字符串经 Base64 + 16 轮循环 XOR 加密，更将二阶段恶意 DEX 伪装成前端样式文件 **`assets/fields.css`** 反射加载，前端以“防病毒”话术配 `guide.gif` 与 `Settings$Secure` 轮询逼开无障碍自动填表与点击。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969` |
| 威胁家族 / 平台 / 年份 | **LeifAccess** / Android / `2020` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `clear` |
| 包名 / 桌面显示名 | `com.services.ibgpe.hflbsqqjrmlfej` / `SystemSecurityServices` |
| 宣称伪装品牌 | SystemSecurityServices（伪造的系统级安全/杀毒服务） |
| 系统无障碍列表服务名 | `SystemSecurityServices` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX]] |
| 本地 APK 实体路径 | [LeifAccess__6032c1a8b5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/LeifAccess__6032c1a8b5.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\LeifAccess__6032c1a8b5.apk`, `307,935` 字节) |
| 本地真机 UTG 实测目录 | [LeifAccess__6032c1a8b5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/LeifAccess__6032c1a8b5) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\LeifAccess__6032c1a8b5`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以 SystemSecurityServices 名义冒用系统安全组件，用『保护手机免受病毒』文案与 guide.gif 图文教用户开启无障碍，并靠 Settings$Secure 轮询在未授权时反复重跳系统无障碍设置页，获权后自动点击/手势/填充文本。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：类名混淆为 com.inter.obfuscated.a~z；全部关键字符串（Action、类名、方法名、日志文案）经 Base64+16轮循环 XOR 加密；二阶段 DEX 以 assets/fields.css 伪装为样式文件并以 DexClassLoader 动态装载；入口 Activity 无 UI 仅做反射分发；application 与 service 复用同一
- **命中自动化行为模式标签**：`TRIG_COLD_START_BLOCK`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`、`CARRIER_GIF_OR_IMAGE_GUIDE`、`LURE_FAKE_SECURITY_ANTIFRAUD`、`COERCE_NO_SKIP_NON_CANCELABLE`、`COERCE_REFUSAL_LOOP_RELAUNCH`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`
- **个案关键洞察**：“样式表 `.css` 后缀伪装 DEX 载荷 + 16 轮 XOR”为 `SG` 层扩展高熵非代码资产反射加载检测提供了清晰实证。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | **直接命中** |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_antivirus_protect_phone_lure`, `guide_gif_settings_coaching`, `settings_secure_polling_relaunch`
- **对抗规避手法（`evasion_techniques`）**：`stage2_dex_disguised_as_assets_fields_css`, `base64_plus_16_round_xor_strings`, `headless_anti_analysis_entry`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地确定性 APK Manifest+DEX 字节取证引擎 (`deterministic-apk-manifest-dex-forensics`)
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为未加壳标准 APK（1 DEX, 11,444 字节），Manifest 权限与关键组件字节明文可读，SG 静态图谱可直接覆盖。
- **落盘二进制精确校验**：`SHA-256 = 6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/LeifAccess__6032c1a8b5.apk)

**实证复核摘要**：经本地 ZIP/AXML/DEX 确定性取证核验，该未加壳 APK 落盘哈希与报告完全一致（1 个 DEX 共 11,444 字节，无商用加壳特征），Manifest 与 DEX 明文命中 AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW，归类为 `android_accessibility_abuse`，SG 静态层与端侧行为/页面/3B-Agent 协同可解。

**本地磁盘实测证据锚点**：
- 实测 APK 含 1 个未加壳 DEX（总计 11,444 字节），packer_hits 为空，AndroidManifest 声明 9 项权限。
- 实测高敏权限/组件命中：AccessibilityService, BIND_ACCESSIBILITY_SERVICE, SYSTEM_ALERT_WINDOW。
<!-- CLAUDE_AUDIT_END -->
