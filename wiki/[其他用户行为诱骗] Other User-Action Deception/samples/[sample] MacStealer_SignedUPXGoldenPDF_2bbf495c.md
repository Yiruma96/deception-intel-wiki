---
title: "[sample] MacStealer_SignedUPXGoldenPDF_2bbf495c（有效Apple开发者签名+UPX加壳+假PDF标识com.golden.pdf三层规避窃密器）"
category: 密码框诱导
platform: macOS
family: SignedUPX-MacStealer
sha256: 2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893
archive_sha256: a1c0349afdfe314a21d07f116b8c05494889570ab759a8ba97c86a45623e290a
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2bbf495c59ca107e\\inner_extracted\\2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip"
attack_surface: ["macos_packed_signed_macho", "opaque_behavior_layer"]
coercion_mechanisms: ["unverified_lure_claim"]
evasion_techniques: ["upx_macho_packing", "valid_apple_developer_id", "static_obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, SignedUPX-MacStealer]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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
| 本地样本实体路径 | [2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2bbf495c59ca107e/inner_extracted/2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2bbf495c59ca107e\inner_extracted\2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho`) |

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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该二进制被 UPX 加壳，ground_truth 只显示壳标记与签名链等元数据，行为字符串无法从字节层还原，因此 SG 静态层没有可判定的行为特征，予以剔除。
- **落盘二进制精确校验**：`SHA-256 = 2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2bbf495c59ca107e/inner_extracted/2bbf495c_2bbf495c59ca107e8c61e797624eb91dcdb4bd5b9e33aeb3bd52329ae0d85893.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是 993,120 字节的 x86_64 Mach-O。字节层可以确认的事实只有两项：它携带完整的 Apple 证书链与 `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)` 签名，并且被 UPX 壳包裹（可见 `hxxp://upx[.]sf[.]net` 标记）。加壳阻断了符号层与字符串层的还原，因此 ground_truth 中没有任何窃密、密码框或 `com.golden.pdf` 标识的字节证据，静态分析只能止步于签名身份与壳形态。其恶意性质须依赖脱壳后的行为分析或动态沙箱才能定性。

**本地磁盘实测证据锚点**：
- 落盘实体为 993,120 字节 Mach-O（magic `cffaedfe`，x86_64 小端），SHA-256 `2bbf495c...d85893` 与归档内唯一成员一致。
- 证书链为 `Apple Certification Authority` → `Developer ID Certification Authority` → `Developer ID Application: Cameron Oreglia (2WC2M4GJJ3)`。
- 二进制含 UPX 壳标记 `$Info: This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net $`，真实行为串无法直接读取。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与正文声称伪装 PDF 的 Bundle ID `com.golden.pdf`，但 ground_truth 的全部字段均无该字符串或 Info.plist 证据，属于不可验证断言。
- MD 声称静态命中 `browser_or_wallet_theft`，而 ground_truth 的 beh_hits 仅见 Go 运行时符号 `sync/atomic.(*Value).Loa`，没有任何窃密行为串。
- ground_truth 中 `upx[.]sf[.]net`、`apple[.]com`、`crl/ocsp` 等均为 UPX 壳与签名链固有元数据，并非 C2；MD 未对其性质加以区分。
- UPX 加壳使行为层不可解，MD『内含浏览器/钱包窃取逻辑』超出静态可证范围。
<!-- CLAUDE_AUDIT_END -->
