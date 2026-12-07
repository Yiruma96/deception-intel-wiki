---
title: "[sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）"
category: 密码框诱导
platform: macOS
family: Safeguard-MacStealer
sha256: 6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0
archive_sha256: 5f149735edfdeb58ec969f6850c7f934fbb9073ab44d479e1df1aa067d71fd91
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6e4b84389afb4683\\inner_extracted\\6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip"
attack_surface: ["macos_universal_fat_macho", "embedded_openssl_library_fingerprint"]
coercion_mechanisms: ["no_verified_coercion_evidence"]
evasion_techniques: ["universal_fat_binary", "no_malicious_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Safeguard-MacStealer]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）

> **一句话核心结论**：12.2 MB Universal Fat macOS 窃密器，Ad-Hoc 临时签名直接命名为 **`Safeguard.loader`**，精准呼应 2025–2026 年席卷 Web3 社群的“假 Telegram Safeguard 入群人机验证”跨端窃密链，专攻浏览器凭据与加密钱包。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0` |
| 威胁家族 / 平台 | **Safeguard-MacStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持]] |
| 归档内文件名 / 体积 | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho` / `12,265,952` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=Safeguard.loader`) |
| 静态行为特征命中 | `browser_or_wallet_theft` |
| 本地样本实体路径 | [6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e4b84389afb4683/inner_extracted/6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6e4b84389afb4683\inner_extracted\6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **Telegram Safeguard 生态定向命名实证**：12,265,952 字节双架构 C++ 载荷将 CodeDirectory 设为 `Safeguard.loader`（Ad-Hoc 零证书），静态命中 `browser_or_wallet_theft`，与上游假 Telegram Safeguard 网页/小程序 ClickFix 诱导形成端到端样本呼应。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc 12 MB 膨胀二进制 + `Safeguard.loader` 钓鱼生态标识 + 钱包窃密特征 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断 Telegram 社群验证页诱导下载/终端执行 `Safeguard` 载荷及后续钱包读取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_crypto_wallet_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_telegram_safeguard_bot_verification_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_12mb_bloated_binary`, `adhoc_safeguard_loader_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 仅命中 4 条 OpenSSL/CRYPTOGAMS 汇编注释、唯一 URL 为汇编作者署名，全部属第三方加密库指纹而非恶意静态特征，SG 无可归属的恶意可匹配项，应剔除。
- **落盘二进制精确校验**：`SHA-256 = 6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6e4b84389afb4683/inner_extracted/6e4b8438_6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：样本实测为 12,265,952 字节 Universal Fat Mach-O，经 zip 单成员解包后哈希与报告一致。其所谓“行为命中”实为 4 条 OpenSSL/CRYPTOGAMS 汇编注释，唯一 URL 为汇编作者署名 `hxxps://github[.]com/dot-asm`，均属静态链接加密库指纹而非恶意 IOC；原报告的 `browser_or_wallet_theft` 命中与 Ad-Hoc 标识 `Safeguard.loader` 无法复核。现有字节既不能证明其为良性软件，也无法证实伪装 Telegram Safeguard 验证的密码诱导链，只能按静态元数据加行为边界归档。由于无任何已证实的假密码框/网页登录框证据，样本级子类应回退为后台窃密载荷，SG 层剔除。

**本地磁盘实测证据锚点**：
- 实测为 12,265,952 字节 Universal Fat Mach-O（magic `cafebabe00000002`），zip 单成员解包后实算 SHA-256 `6e4b8438…` 与 MD 一致。
- `bin_beh` 仅含 4 条 OpenSSL/CRYPTOGAMS 汇编注释（GF(2^m) 乘法、Montgomery 乘法、Camellia、X25519），唯一 URL 为 `hxxps://github[.]com/dot-asm`，均为第三方加密库指纹而非恶意行为或 C2。
- `bin_certs=[]`：Ad-Hoc 标识 `Safeguard.loader`、Telegram Safeguard 诱饵与浏览器/钱包窃取行为在实测字节中均无对应证据。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称静态行为命中 `browser_or_wallet_theft`，但 ground_truth 的 bin_beh 仅含 GF(2^m)、Montgomery、Camellia、X25519 四条 OpenSSL/CRYPTOGAMS 汇编注释，属静态链接加密库指纹，不构成浏览器/钱包窃取证据。
- 原 MD 声称 Ad-Hoc 标识 `Safeguard.loader`，但 ground_truth 未提供 codesign 标识字段且 bin_certs 为空，该标识无法复核。
- ground_truth 唯一 URL 为 `hxxps://github[.]com/dot-asm`（OpenSSL 汇编作者署名），属良性库指纹而非 C2/IOC；原 MD 的“假 Telegram Safeguard 验证机器人”诱饵在字节层无任何痕迹。
- 原 MD 将 SG 列为可解层并声称钱包窃取攻击面，但静态提取只能证明其内嵌 OpenSSL 加密库，恶意性本身未被字节证据确立。
<!-- CLAUDE_AUDIT_END -->
