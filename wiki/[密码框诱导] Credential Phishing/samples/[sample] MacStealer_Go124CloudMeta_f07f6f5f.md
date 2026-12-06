---
title: "[sample] MacStealer_Go124CloudMeta_f07f6f5f（9.33MB Go 1.24多云元数据探测macOS凭据与CI/CD构建机窃密器）"
category: 密码框诱导
platform: macOS
family: CloudMeta-GoStealer
sha256: f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7
archive_sha256: 373b30d55251aedd4a65f9613f0118295c98a9155665a157c3c7cb4db96dd83a
first_seen: 2025-2026
parent_event: "[[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip"
attack_surface: ["macos_native_stealer_binary", "cloud_instance_metadata_credential_theft"]
coercion_mechanisms: ["developer_or_ci_runner_compromise"]
evasion_techniques: ["go_1_24_static_binary_9mb", "multi_cloud_imds_probing_aws_aliyun_azure_gcp", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, CloudMeta-GoStealer]
created: 2026-12-06
updated: 2026-12-06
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
| 本地样本实体路径 | [f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f07f6f5f19c960fb6d7e0617624cc2d309ac80875bd26987d2c309c434e181f7.zip`) |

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
