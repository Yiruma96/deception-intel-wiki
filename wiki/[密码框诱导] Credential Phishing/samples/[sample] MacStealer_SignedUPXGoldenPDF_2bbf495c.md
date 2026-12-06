---
title: "[sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效Apple开发者签名+UPX加壳+假PDF标识com.golden.pdf三层规避窃密器）"
category: 密码框诱导
platform: macOS
family: SignedUPX-MacStealer
sha256: 2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893
archive_sha256: a1c0349afdfe314a21d07f116b8c05494889570ab759a8ba97c86a45623e290a
first_seen: 2025-2026
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip"
attack_surface: ["macos_signed_packed_stealer", "macos_browser_credential_theft"]
coercion_mechanisms: ["fake_pdf_reader_bundle_id_masquerade", "valid_developer_id_trust_exploitation"]
evasion_techniques: ["valid_apple_developer_id_cert", "upx_macho_packing", "spoofed_golden_pdf_bundle_id"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, SignedUPX-MacStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效Apple开发者签名+UPX加壳+假PDF标识com.golden.pdf三层规避窃密器）

> **一句话核心结论**：993 KB x86_64 macOS 窃密器罕见叠加三重规避：**持有有效苹果开发者证书 `Cameron Oreglia (2WC2M4GJJ3)`**、**UPX 二进制加壳**（暴露 `upx.sf.net` 与压缩态 `/usr/lib/dy...`）以及伪装 PDF 工具的 `com.golden.pdf` 标识，内含浏览器/钱包窃取逻辑。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893` |
| 威胁家族 / 平台 | **SignedUPX-MacStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 归档内文件名 / 体积 | `2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho` / `993,120` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)` (`id=com.golden.pdf`) |
| 静态行为特征命中 | `browser_or_wallet_theft` |
| 本地样本实体路径 | [2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **“有效签名 + UPX 加壳”罕见组合**：代码签名段携带真实 `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`，标识符 `com.golden.pdf`；但二进制主体经 UPX 压缩加壳（`hxxp://upx[.]sf[.]net` 且动态加载器路径串被压缩变形），正规苹果公证商业软件几乎从不使用 UPX 加壳，形成极高静态异常度。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 苹果开发者签名 Mach-O 却采用 UPX 加壳 + 浏览器/钱包窃取特征（高置信度异常组合） | **直接命中** |
| `HSDR` | 监测加壳自解压进程访问浏览器凭据与钱包文件 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_signed_packed_stealer`, `macos_browser_credential_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_pdf_reader_bundle_id_masquerade`, `valid_developer_id_trust_exploitation`
- **对抗规避手法（`evasion_techniques`）**：`valid_apple_developer_id_cert`, `upx_macho_packing`, `spoofed_golden_pdf_bundle_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
