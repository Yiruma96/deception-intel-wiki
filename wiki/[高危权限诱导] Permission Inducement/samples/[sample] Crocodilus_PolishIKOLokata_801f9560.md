---
title: "[sample] Crocodilus_PolishIKOLokata_801f9560（2025真机UTG池02：冒充波兰银行IKO Lokata存款产品+伪.so/.dex密文一阶段Dropper）"
category: 密码框诱导
platform: Android
family: Crocodilus
sha256: 801f956057aa608c7393b2fcca9b731c610c6bd5e14f4f3c1d64e8f211828319
first_seen: 2025
parent_event: "wiki/[高危权限诱导] Permission Inducement/[总览] 本地实采样本按类统计与比例基线索引.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\android\\样本库\\恶意样本\\Crocodilus__801f956057.apk"
local_utg_dir: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__801f956057"
attack_surface: ["android_accessibility", "stage1_dropper"]
coercion_mechanisms: ["banking_brand_lure"]
evasion_techniques: ["encrypted_stage2_dex_in_assets", "disguised_so_payload"]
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
# [sample] Crocodilus_PolishIKOLokata_801f9560（2025真机UTG池02：冒充波兰银行IKO Lokata存款产品+伪.so/.dex密文一阶段Dropper）

> **一句话核心结论**：2025 年瞄准波兰储户的 **Crocodilus** 样本（随机词包名 `unrelated.hamburger`，桌面冒充波兰主流银行存款产品 `IKO Lokata`），全量无障碍实现与引导界面藏于伪装成 `.dex`/`.so` 的 AES 密文二阶段，清单仅露零描述高权无障碍开关。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `801f956057aa608c7393b2fcca9b731c610c6bd5e14f4f3c1d64e8f211828319` |
| 威胁家族 / 平台 / 年份 | **Crocodilus** / Android / `2025` |
| 实测池分类 / 静态可见性 | `Pool02_NoA11yTrigger` / `packed_or_encrypted` |
| 包名 / 桌面显示名 | `unrelated.hamburger` / `IKO Lokata` |
| 宣称伪装品牌 | IKO（波兰 IKO 银行）Lokata 存款产品 |
| 系统无障碍列表服务名 | `IKO Lokata` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Crocodilus十二小时助记词倒计时恐吓与篡改通讯录伪造银行客服木马]] |
| 本地 APK 实体路径 | [Crocodilus__801f956057.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__801f956057.apk) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Crocodilus__801f956057.apk`, `2,269,076` 字节) |
| 本地真机 UTG 实测目录 | [Crocodilus__801f956057](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Crocodilus__801f956057) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Crocodilus__801f956057`) |

## 2. 静态逆向与反沙箱触发链路证据

- **核心申请与诱导路径**：以波兰银行品牌 IKO Lokata 冒充、包名无关联的一阶段加密 Dropper，无障碍服务实现与引导页面全部藏于 AES 加密的二阶段载荷，仅能从 Manifest 确证其声明了高能力无障碍服务且无用途说明。
- **身份错配与 UI 混淆实证**：**是（存在伪装/错配）** ｜ 混淆手法：包名 unrelated.hamburger 与所冒充品牌完全无关；无障碍服务 android:description 缺失，系统无障碍列表中仅显示品牌名而无任何用途说明；所有类名/包名采用随机语义词混淆（如 mCrlHbKuUbzQ、woHOKBMFI）；资产以 .dex/.so 后缀伪装密文；Manifest 中声明多个 activity-alias 与大量干扰性组件
- **命中自动化行为模式标签**：`STATIC_PACKED_OR_ENCRYPTED_PAYLOAD`、`DROPPER_STAGE1_INSTALL_OR_EMBEDDED`、`ID_SYSTEM_OR_BRAND_IMPERSONATION`、`CARRIER_SYSTEM_A11Y_DESCRIPTION`
- **个案关键洞察**：印证 Crocodilus 在 2025 年从通用浏览器/钱包伪装向欧洲本土银行细分理财产品（`IKO Lokata`）精准渗透的趋势。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验包名/签名/品牌错配、假系统组件、伪 `isAccessibilityTool`、ZIP 伪加密、`.css`/`.so` 伪装 DEX 与私用区字符 | **直接命中** |
| `HSDR` | 监测运行期触发系统设置页强跳、Root/Xposed 改写 `Settings.Secure`、假取消按钮跳转、自藏图标及 LiveKit/录屏外泄 | **直接命中** |
| `page-tagger` | 识别假兼容/假自动卸载页、动态换标 HTML 引导、红绿清单与设置页伪开关手指浮层 | 协同 |
| `3B-Agent` | 识破刻意错拼文案（`Accessiblility`）、假免费/隐私承诺与非必要无障碍诱导，实现语义级鲁棒拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_stage1_dropper`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_polish_bank_iko_deposit_lure`
- **对抗规避手法（`evasion_techniques`）**：`aes_encrypted_stage2_disguised_as_so_and_dex`, `unrelated_random_word_package_name`, `missing_a11y_description`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：实测 html_assets 为空，银行 UI 需二阶段解密或动态下发，SG 无法取得页面文本。
- **落盘二进制精确校验**：`SHA-256 = 801f956057aa608c7393b2fcca9b731c610c6bd5e14f4f3c1d64e8f211828319` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Crocodilus__801f956057.apk)

**实证复核摘要**：该样本静态确证为无障碍滥用+加密二阶段投递结构，携带设备管理员与短信权限，指向银行覆盖层家族但覆盖层本身无法静态验证；证据需重写并注明分析止于加密载荷与清单边界。

**本地磁盘实测证据锚点**：
- 实测 447 条目、3 个 dex（含 assets/encroc1.dex、encroc2.dex）与 7 个 assets/lib1–lib7.so，清单含 BIND_ACCESSIBILITY_SERVICE、BIND_DEVICE_ADMIN 及短信收发全套权限
- ui_pwd_hits 仅命中 password/signin/bank，html_assets 为空，未见可静态解析的覆盖层页面

**自查纠偏记录（较旧版报告修正项）**：
- 外部标记 CRED_NO_OVERLAY：分类为密码框诱导，但静态无覆盖层资产，银行登录界面属加密载荷内行为
- banking_overlay 仅由 ui_pwd_hits 的 bank/signin 字符串旁证，未经字节级 UI 复核
<!-- CLAUDE_AUDIT_END -->
