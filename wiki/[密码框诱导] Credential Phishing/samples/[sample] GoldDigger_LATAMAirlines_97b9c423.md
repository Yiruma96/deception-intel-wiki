---
title: "[sample] GoldDigger_LATAMAirlines_97b9c423（跨洲扩张铁证：华语GoldFactory木马换皮南美LATAM Airlines仍泄露简体中文密码提示）"
category: 密码框诱导
platform: Android
family: GoldDigger
sha256: 97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b
first_seen: 2025-2026
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\97b9c4233a6889df\\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip"
attack_surface: ["android_accessibility", "android_overlay"]
coercion_mechanisms: ["fake_airline_brand_lure", "credential_entry_form"]
evasion_techniques: ["libdpt_packer", "random_named_native_libs"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Android, 密码框诱导, GoldDigger]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md"
deception_subtype: mobile_banking_overlay
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] GoldDigger_LATAMAirlines_97b9c423（跨洲扩张铁证：华语GoldFactory木马换皮南美LATAM Airlines仍泄露简体中文密码提示）

> **一句话核心结论**：重磅跨洲溯源实证：华语背景 **GoldFactory/GoldDigger** 银行木马（`libASDFGHJ.so` + 49 权限 + 3 桌面别名 + 无障碍 + 设备管理器）不再局限于东南亚政务，已直接换皮冒充南美最大航司 **`LATAM Airlines`**，却在 `account_no_number` 仍未清理干净地残留简体中文提示 `'请输入6–12位，最少1个字母+数字组合'`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b` |
| 威胁家族 / 平台 | **GoldDigger** / Android |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密]] |
| 包名 / 应用名 | `com.vswttx.wjg.jvxbk.lefk` / `LATAM Airlines` |
| SDK 范围 / 权限数 | `minSdk=26 -> targetSdk=32` / 共 `49` 项 |
| 签名证书 | `Common Name: Th, Organizational Unit: bbd580a8a7ed44e4a7495ee869cf1a7f, Organization: bbd580a8a7ed44e4a7495ee869cf1a7f, Local` |
| 本地样本实体路径 | [97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/97b9c4233a6889df/97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\97b9c4233a6889df\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk`) |
| 本地加密归档包（密码 `infected`） | [97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨大洲同源构建器确凿证据**：包名 `com.vswttx.wjg.jvxbk.lefk`，证书格式与 Wave 14 印尼 `CORETAX`/`M-Pajak` 完全一致（`CN=Th` + 32 位哈希 OU），携带同一 `libASDFGHJ.so` 与 3 个桌面隐藏别名，证明同一华语 MaaS 团伙正向拉美航空/金融消费者横向扩展。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 南美航司名却含简体中文密码校验串 + `libASDFGHJ.so` + `CN=Th` 哈希证书 + 49 权限无障碍/设备管理器 | **直接命中** |
| `HSDR` / `3B-Agent` | 拦截假航司应用索取全局无障碍与设备管理器及后续网银凭据钓鱼 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_device_admin`, `android_banking_overlay_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_latam_airlines_travel_app_lure`, `chinese_password_rule_phish_form`
- **对抗规避手法（`evasion_techniques`）**：`cross_continent_brand_reskinning`, `native_libasdfghj_so_protection`, `three_launcher_aliases_stealth`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`mobile_banking_overlay`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 不含SG：packer_hits=libdpt 非空，PACKED_OR_ZERO_DEX 前提下静态门控不可盲标。
- **落盘二进制精确校验**：`SHA-256 = 97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/97b9c4233a6889df/97b9c4233a6889dfe30c37b47c33b3229bc9fbe349d47e1cbb0fec4e241b8a9b.apk)

**实证复核摘要**：加壳单 dex 的 GoldDigger 系银行木马，login/cvv 字符串叠加无障碍、悬浮窗与短信权限，构成银行卡覆盖层窃取的能力级证据；受 libdpt 加壳与空 html 资产限制，覆盖层 UI 未达字节级验证，需重写 MD 中的动态宣称。

**本地磁盘实测证据锚点**：
- 18,847,021 字节单 dex APK，packer_hits=libdpt；权限含 BIND_ACCESSIBILITY_SERVICE、SYSTEM_ALERT_WINDOW、BIND_DEVICE_ADMIN 与短信读写
- ui_pwd_hits 命中 login 与 cvv，提示内置银行卡凭据输入相关字符串，但 html_assets 为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 宣称简体中文密码提示与三启动器别名，ground_truth 未给出对应字符串或别名实测
- libdpt 加壳使覆盖层渲染与动态加载逻辑无法静态验证
<!-- CLAUDE_AUDIT_END -->
