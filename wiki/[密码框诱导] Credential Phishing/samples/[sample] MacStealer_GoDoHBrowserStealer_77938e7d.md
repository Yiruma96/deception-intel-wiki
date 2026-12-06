---
title: "[sample] MacStealer_GoDoHBrowserStealer_77938e7d（7.73MB Go语言DNS-over-HTTPS隐蔽解析macOS浏览器与钱包窃密器）"
category: 密码框诱导
platform: macOS
family: GoStealer-DoH
sha256: 77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4
archive_sha256: e1d11ab35c65fca08aa72f0e720275aff153a781faa51c1e64059e682477583e
first_seen: 2025-2026
parent_event: "[[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft"]
coercion_mechanisms: ["trojanized_utility_or_script_delivery"]
evasion_techniques: ["go_static_binary_7_7mb", "dns_over_https_c2_resolution", "b64_gzip_loader"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, GoStealer-DoH]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_GoDoHBrowserStealer_77938e7d（7.73MB Go语言DNS-over-HTTPS隐蔽解析macOS浏览器与钱包窃密器）

> **一句话核心结论**：7.73 MB 未签名 Go 语言 macOS 窃密载荷，链接 `Security.framework`，静态命中 `browser_or_wallet_theft`、`b64_gzip_loader` 及 DNS-over-HTTPS 查询模板 `hxxps://%s%s?name=%s&type=A` 以规避传统明文 DNS 审计。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4` |
| 威胁家族 / 平台 / 日期 | **GoStealer-DoH** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Aurora Stealer Go语言MaaS浏览器与加密钱包窃密木马]] |
| 原始文件名 / 体积 | `77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.macho` / `7,731,824` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 静态行为命中 | `b64_gzip_loader, browser_or_wallet_theft` |
| 本地样本实体路径 | [77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\77938e7d01bf97cf19e7ab0be0f81a366ad5d2e8ccbae332f69383fb641ed1a4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **DoH 加密寻址对抗网关审计**：通过 HTTPS JSON DNS 接口（`?name=%s&type=A`）动态解析回传端点，同时收割本地浏览器凭据库与加密钱包。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_utility_or_script_delivery`
- **对抗规避手法（`evasion_techniques`）**：`go_static_binary_7_7mb`, `dns_over_https_c2_resolution`, `b64_gzip_loader`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
