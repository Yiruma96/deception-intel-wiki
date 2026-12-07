---
title: "[sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33MB Go 1.24多云元数据探测macOS凭据与CI/CD构建机窃密器）"
category: 密码框诱导
platform: macOS
family: CloudMeta-GoStealer
sha256: f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7
archive_sha256: 373b30d55251aedd4a65f9613f0118295c98a9155665a157c3c7cb4db96dd83a
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f07f6f5f19c960fb\\inner_extracted\\f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip"
attack_surface: ["macos_x86_64_macho_payload", "security_framework_linked"]
coercion_mechanisms: ["silent_execution", "no_ui_coercion_observed"]
evasion_techniques: ["large_9mb_binary", "no_plaintext_ioc_surface"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, CloudMeta-GoStealer]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33MB Go 1.24多云元数据探测macOS凭据与CI/CD构建机窃密器）

> **一句话核心结论**：9.33 MB Go 1.24 编译的 macOS 凭据窃密器，静态同时包含 **AWS (`169.254.169.254`)、阿里云 (`100.100.100.200`)、Azure (`vmId`) 与 GCP (`metadata/v1/id`)** 四大公有云元数据探针，兼顾本地浏览器/钱包窃取与云端 macOS CI/CD 节点凭据收割。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7` |
| 威胁家族 / 平台 | **CloudMeta-GoStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 归档内文件名 / 体积 | `f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho` / `9,329,040` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `b64_gzip_loader, browser_or_wallet_theft, launchd_persist` |
| 本地样本实体路径 | [f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f07f6f5f19c960fb/inner_extracted/f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f07f6f5f19c960fb\inner_extracted\f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **四大公有云 IMDS 全量探测实证**：无签名 x86_64 Go 1.24 二进制链接 `Security.framework` 与 `CoreFoundation`，明文检出 AWS IMDSv2 Token 端点、阿里云内网元数据 IP `100[.]100[.]100[.]200`、Azure Compute Metadata 与 GCP Metadata，同时命中 `browser_or_wallet_theft`、`b64_gzip_loader` 与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 9.3 MB Go 二进制同时含四大公有云 IMDS 探测串 + 浏览器/钱包窃密 + 持久化 | **直接命中** |
| `HSDR` | 拦截非运维进程访问云元数据地址并读取本地浏览器/钱包凭据库 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `cloud_instance_metadata_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`developer_or_ci_runner_compromise`
- **对抗规避手法（`evasion_techniques`）**：`go_1_24_static_binary_9mb`, `multi_cloud_imds_probing_aws_aliyun_azure_gcp`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 静态提取仅剩 Security[.]framework 链接路径与 4 段残缺 https 片段，无完整 IOC 或行为明文，SG 特征层缺乏可匹配字节。
- **落盘二进制精确校验**：`SHA-256 = f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f07f6f5f19c960fb/inner_extracted/f07f6f5f_f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本经磁盘实算为 9,329,040 字节的 64 位 x86_64 Mach-O，外层 ZIP 仅含同名单一成员，取证侧未提取到任何代码签名证书。静态可见证据仅剩对 Security[.]framework 的链接引用与 4 段残缺 hxxps 片段，原报告所宣称的四大公有云 IMDS 探针、b64/gzip 加载器、launchd 持久化与浏览器钱包窃取均无字节级支撑，属不可验证扩充。鉴于明文行为层不可达，分析只能停留在二进制元数据与框架依赖层面，不宜计入 SG 特征层。目录归属「密码框诱导」亦无假密码弹窗、网页登录框或银行覆盖层证据，应按静默窃密载荷重新归类。

**本地磁盘实测证据锚点**：
- 磁盘实算 SHA-256 为 f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7，与 MD 一致，体积 9,329,040 字节，magic cffaedfe07000001（64 位 x86_64 Mach-O）。
- 外层 ZIP 仅含 1 个同名 .macho 成员，is_script=false，无嵌套脚本或文档载荷。
- 静态行为仅命中 /System/Library/Frameworks/Security[.]framework/Versions/A/Security，bin_certs 与 urls 均为空，无完整远端端点明文。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 local_sample_path 仍指向 .zip 归档，而字节级取证对象为解包内层同名 .macho（E1 修正已指向内层文件，MD 字段未同步）。
- MD 宣称的 AWS/阿里云/Azure/GCP IMDS 探针、b64_gzip_loader、launchd_persist 与 browser_or_wallet_theft 在 ground_truth 的 bin_beh/urls 中均无对应字符串，属不可验证扩充。
- ground_truth 的 bin_beh 中仅见 hxxps://L、hxxps://H9、hxxps://E1、hxxps://H 四段残缺片段，属正则截断产物，不能作为远端端点或 C2 IOC 沿用。
<!-- CLAUDE_AUDIT_END -->
