---
title: "[sample] SpyNote_WeChatBlank_cdc1ac84（2026-11-19 劫持微信com.tencent.mm包名+空白应用名+99项全权限RAT）"
category: 高危权限诱导
platform: Android
family: SpyNote
sha256: cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be
first_seen: 2026-11-19
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\cdc1ac840f30a0a4\\cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.apk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip"
attack_surface: ["android_accessibility", "android_full_device_rat"]
coercion_mechanisms: ["wechat_package_impersonation", "blank_app_label"]
evasion_techniques: ["zero_dex_static_boundary", "empty_app_name_string"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 高危权限诱导, SpyNote]
created: 2026-12-06
updated: 2026-12-06
track: 高危权限诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马.md"
deception_subtype: android_accessibility_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] SpyNote_WeChatBlank_cdc1ac84（2026-11-19 劫持微信com.tencent.mm包名+空白应用名+99项全权限RAT）

> **一句话核心结论**：2026-11-19 捕获的 SpyNote/CraxsRAT 样本，直接劫持微信官方包名 `com.tencent.mm` 但采用垃圾自签证书（`CN=Hello, C=MG`），刻意置空应用展示名 `` 实现无标题隐身，压低 `targetSdk=28` 并一次性索取 99 项权限及混淆无障碍类 `genoms.filter.mega.ClassGen12`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be` |
| 威胁家族 / 平台 | **SpyNote** / Android |
| 捕获日期（MalwareBazaar） | `2026-11-19` |
| 归属主线 / 挂接母页 | 高危权限诱导 / [[[事件] MedusaV3与BingoMod与CraxsRAT与SpyNote远控木马]] |
| 包名 / 应用名 | `com.tencent.mm` / `` |
| SDK 范围 / 权限数 | `minSdk=16 -> targetSdk=28` / 共 `99` 项 |
| 签名证书 | `Common Name: Hello, Organizational Unit: Ydudid, Organization: Hdhd, Locality: However, State/Province: Gshsus, Country: MG` |
| 本地样本实体路径 | [cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cdc1ac840f30a0a4/cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.apk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\cdc1ac840f30a0a4\cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.apk`) |
| 本地加密归档包（密码 `infected`） | [cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **国民级应用包名劫持 + 空白名隐身**：包名直接冒用微信 `com.tencent.mm`，却由随机垃圾信息自签（`CN=Hello, OU=Ydudid, O=Hdhd, L=However, C=MG`），应用名置空为 `""` 以降低受害者在桌面与系统“已下载的应用/无障碍列表”中发现和卸载的概率。
- **极端 99 项权限铺满 + 降级 SDK**：将 `targetSdk` 压低至 28，一次性声明 **99 项权限**（覆盖录音输出捕获 `CAPTURE_AUDIO_OUTPUT`、通话接听 `ANSWER_PHONE_CALLS`、NFC、相机、短信通话记录、通知策略等），并注册典型 CraxsRAT/SpyNote 自动生成器命名风格的无障碍服务 `genoms.filter.mega.ClassGen12`。
- **加壳对抗静态扫描**：DEX 经保护处理令静态 API 扫描归零，但包名-签名强伪造、空白名与 99 权限异常度极高。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `com.tencent.mm` 官方签名强冲突 + 空白标签 + 99 项极端权限 + `ClassGen12` Craxs/SpyNote 生成器特征 | **直接命中** |
| `HSDR` | 捕获其运行期请求无障碍服务、通话/录音与后台持久化权限链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`android_accessibility`, `android_full_device_rat`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`blank_icon_label_stealth`, `wechat_package_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`hijacked_wechat_package_name`, `empty_app_label_string`, `packed_dex_zero_cleartext_api`, `99_excessive_permissions_target_sdk_28`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`android_accessibility_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — dex_count=0、无 dex/so，MD 声称的 SG 可解无法由实测字节支撑，故不标注。
- **落盘二进制精确校验**：`SHA-256 = cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/cdc1ac840f30a0a4/cdc1ac840f30a0a4818d1b2b1ac8c219dc86a5b51bcc658bf1f568168acc07be.apk)

**实证复核摘要**：以空白应用名与微信包名双伪装的全权限 Android RAT 样本，无障碍与短信权限组合构成高危权限诱导的核心证据；因 dex 完全缺失，类名级混淆与代码行为均不可静态复核，需按边界口径回写。

**本地磁盘实测证据锚点**：
- a11y_and_perm_hits 命中 BIND_ACCESSIBILITY_SERVICE、AccessibilityService、SYSTEM_ALERT_WINDOW、READ_SMS、SEND_SMS、QUERY_ALL_PACKAGES、WRITE_SETTINGS
- APK 714 条目、dex_count=0、so_files 为空，仅 META-INF/CERT.RSA 证书，ui_pwd_hits 仅命中 login 字样

**自查纠偏记录（较旧版报告修正项）**：
- MD 列 solvable_layers 含 SG，与零 dex 实测边界冲突
- MD 提及混淆无障碍类名 genoms.filter.mega.ClassGen12，但无 dex 可核验
<!-- CLAUDE_AUDIT_END -->
