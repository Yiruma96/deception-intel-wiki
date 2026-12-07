---
title: "[sample] APT_GreenLambert_GrowlHelper_af7c3954（Longhorn APT冒充GrowlHelper直接调用Security框架检索钥匙串口令）"
category: APT攻击
platform: macOS
family: GreenLambert
sha256: af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655
archive_sha256: a0f2593d895e0f5a9f72436468a16c1f1511ee7aed8de70ddb3b1afb80597a9a
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\af7c395426649c57\\inner_extracted\\af7c3954_GrowlHelper"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\GreenLambert.zip"
attack_surface: ["macos_apt_implant", "keychain_credential_theft"]
coercion_mechanisms: ["benign_growlhelper_masquerade"]
evasion_techniques: ["unsigned_macho", "security_framework_api_abuse", "credential_embedded_c2_url"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, GreenLambert]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] GreenLambert Longhorn跨平台macOS持久植入与钥匙串凭据窃取.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
| 本地实体归档路径（密码 `infect3d / infected`） | [GreenLambert.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/af7c395426649c57/inner_extracted/af7c3954_GrowlHelper) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\af7c395426649c57\inner_extracted\af7c3954_GrowlHelper`) |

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 二进制未加密且明文可见钥匙串 API 与 LaunchAgents 路径，具备 SG 静态规则可命中的字节依据；但链接框架清单与 dns_or_proxy_hijack 尚无实测支撑，SG 判定应限定于字符串可证事实。
- **落盘二进制精确校验**：`SHA-256 = af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/af7c395426649c57/inner_extracted/af7c3954_GrowlHelper)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地实测确认样本为未加密的 32 位 Mach-O 二进制 GrowlHelper（210,964 字节，SHA-256 af7c3954…c655），归档内另有 readMe.txt，仅列 Objective-See、Securelist、奇安信公开分析链接与 VirusTotal 哈希页，属归属线索而非样本能力。明文字符串直接暴露 _SecKeychainFindInternetPassword、_SecKeychainItemCopyAttributesAndData 等 Security.framework 钥匙串接口、LaunchAgent 与 /Library/LaunchDaemons 持久化路径，以及含 8080 端口的 C2 URL 格式串，与 GreenLambert 冒充通知辅助进程的定位基本吻合。本次仅完成字符串与元数据层核验，未反汇编验证控制流，原报告「仅链接四大框架」与 dns_or_proxy_hijack 属推断，且 93 KB 体积口径、归档哈希与落盘路径均需按实测修正。

**本地磁盘实测证据锚点**：
- 实测 Mach-O 魔数 cefaedfe（32 位小端），文件 210,964 字节，SHA-256 af7c395426649c57e44eac0bb6c6a109ac649763065ff5b2b23db71839bac655；归档含 GreenLambert/GrowlHelper 与 GreenLambert/readMe.txt 两个成员。
- 二进制明文字符串命中 _SecKeychainFindInternetPassword、_SecKeychainItemCopyAttributesAndData、_SecKeychainSearchCreateFromAttributes 等 Security.framework 钥匙串 API，以及 LaunchAgent、/Library/LaunchDaemons、%s/Library/LaunchAgents 持久化路径字符串。
- 明文 C2 格式串含 hxxp://%s:%d%s%s、hxxp://%s:%s@%s:%d、hxxp://%s:8080 及 Mozilla/5[.]0 Safari UA；readMe.txt 仅列 hxxps://objective-see[.]com/blog/blog_0x68[.]html 等公开分析链接与 VirusTotal 哈希页，属归属线索而非样本行为。

**自查纠偏记录（较旧版报告修正项）**：
- 体积口径不符：原 MD 称载荷约 93 KB、归档 93,759 字节，实测 GrowlHelper 为 210,964 字节；归档 SHA-256 a0f2593d… 在 ground_truth 中无对应实测值，无法核验。
- 落盘路径与 E1 修正不一致：MD 的 local_sample_path 仍指向 GreenLambert.zip 归档，E1 已要求指向解包内层 inner_extracted/af7c3954_GrowlHelper。
- 「仅链接 CoreFoundation/CoreServices/Security/SystemConfiguration 四大框架」在 ground_truth 中无链接库清单字段支撑，仅见 Security.framework 路径字符串，属未证实推断。
- 「dns_or_proxy_hijack」与「外联 8080 端口」缺乏运行时或直接字符串证据：8080 仅出现在 hxxp://%s:8080 等 URL 格式串中，代理与 DNS 劫持为推断。
- 未说明 readMe.txt 为公开分析链接集合（Objective-See、Securelist、奇安信及 VirusTotal 哈希页），属归属线索而非样本能力，易与样本行为混淆。
<!-- CLAUDE_AUDIT_END -->
