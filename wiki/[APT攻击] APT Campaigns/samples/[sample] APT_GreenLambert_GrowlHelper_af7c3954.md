---
title: "[sample] APT_GreenLambert_GrowlHelper_af7c3954（Longhorn APT冒充GrowlHelper直接调用Security框架检索钥匙串口令）"
category: APT攻击
platform: macOS
family: GreenLambert
sha256: af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655
archive_sha256: a0f2593d895e0f5a9f72436468a16c1f1511ee7aed8de70ddb3b1afb80597a9a
first_seen: Historical/LocalPool
parent_event: "[[[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GreenLambert.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GreenLambert.zip"
attack_surface: ["macos_apt_implant", "macos_keychain_theft"]
coercion_mechanisms: ["benign_notification_helper_masquerade"]
evasion_techniques: ["growlhelper_name_impersonation", "direct_security_framework_keychain_api", "system_proxy_aware_c2"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, GreenLambert]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] APT_GreenLambert_GrowlHelper_af7c3954（Longhorn APT冒充GrowlHelper直接调用Security框架检索钥匙串口令）

> **一句话核心结论**：真实 Objective-See `GreenLambert.zip` 实测样本（`GrowlHelper`，`af7c39542664`，93 KB），冒充经典 macOS 通知辅助进程 `GrowlHelper`，直接链接 `Security.framework` 调用 `KeychainFindInternetPassword` 抽取互联网凭据并借助系统代理配置与 LaunchAgents 隐蔽通信。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655` |
| 归档包 SHA-256 / 体积 | `a0f2593d895e0f5a9f72436468a16c1f1511ee7aed8de70ddb3b1afb80597a9a` / `93,759` 字节（含 `2` 项） |
| 威胁家族 / 平台 / 来源池 | **GreenLambert** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取]] |
| 归档内核心路径 | `GreenLambert/GrowlHelper` |
| Mach-O 架构 / 签名链 | `Mach-O` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `dns_or_proxy_hijack, keychain_theft, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [GreenLambert.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/GreenLambert.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\GreenLambert.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简轻量原生间谍载荷**：体积仅 93 KB，无签名 Mach-O 伪装成 `GrowlHelper`，仅链接 `CoreFoundation`、`CoreServices`、`Security`、`SystemConfiguration` 四大核心框架。
- **钥匙串 API 直接调取**：明文检出 `KeychainFindInternetPassword`、`KeychainItemCopyAttributesAndData` 等钥匙串检索接口，同时命中 `dns_or_proxy_hijack`（读取/复用系统网络代理配置）与 `launchd_persist`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 未签名 `GrowlHelper` 二进制直接调用 `KeychainFindInternetPassword` + 持久化特征 | **直接命中** |
| `HSDR` | 拦截非系统、无签名进程批量读取系统钥匙串互联网密码条目并外联 8080 端口 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_keychain_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`benign_notification_helper_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`growlhelper_name_impersonation`, `direct_security_framework_keychain_api`, `system_proxy_aware_c2`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
