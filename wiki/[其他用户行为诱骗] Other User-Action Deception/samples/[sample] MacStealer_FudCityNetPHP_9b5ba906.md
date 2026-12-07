---
title: "[sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）"
category: 密码框诱导
platform: macOS
family: MacStealer-FudCity
sha256: 9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695
archive_sha256: aa9f6aa322c0b565885f1c7ffb84a68079e2f13aee89c9799d9f45936de475de
first_seen: 2025-2026
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9b5ba906608c7487\\inner_extracted\\9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip"
attack_surface: ["macos_native_loader", "php_c2_polling", "ua_spoofing"]
coercion_mechanisms: ["silent_c2_delivery", "no_ui_social_engineering_observed"]
evasion_techniques: ["ultra_compact_36kb", "dual_domain_failover", "browser_ua_mimicry"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-FudCity]
created: 2026-12-07
updated: 2026-12-07
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_FudCityNetPHP_9b5ba906（36KB极简macOS双域PHP回传窃密加载器fudcitydelivers.com）

> **一句话核心结论**：仅 36 KB 的极简无签名 x86_64 Mach-O 加载器，硬编码双备选 PHP 控制端 `fudcitydelivers[.]com/net.php`（直白带地下免杀暗语 `fud`）与 `sctemarkets[.]com/net.php`，用于静默下发窃密与弹窗任务。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695` |
| 威胁家族 / 平台 / 日期 | **MacStealer-FudCity** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始文件名 / 体积 | `9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho` / `36,072` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `无签名/脚本` (`id=N/A`) |
| 本地样本实体路径 | [9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b5ba906608c7487/inner_extracted/9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b5ba906608c7487\inner_extracted\9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **地下免杀服务直白域名实证**：极薄 36 KB 二进制双域冗余回连 `fudcitydelivers[.]com/net.php` 与 `sctemarkets[.]com/net.php`，降低一阶段文件静态特征暴露。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`lightweight_stage1_stealer_dropper`
- **对抗规避手法（`evasion_techniques`）**：`ultra_compact_36kb_macho`, `dual_domain_php_c2_failover`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 36KB Mach-O 内含明文双域 PHP C2 URL 与伪装 User-Agent 字符串，静态字符串/签名层可稳定落规则，故保留 SG；但其假密码弹窗等 UI 行为在本文件字节中无任何佐证，不能作为 SG 判定依据。
- **落盘二进制精确校验**：`SHA-256 = 9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9b5ba906608c7487/inner_extracted/9b5ba906_9b5ba906608c74877edb7937e0a32bb09b22689d66700a64bf0237a26249a695.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：本地字节核验显示该样本为 36,072 字节、无证书链的 64 位 Mach-O，静态仅可见双域 PHP 回连端点与伪装成 Windows Chrome 83 的 User-Agent，符合一阶段静默加载器/窃密投递器的特征。ground_truth 中不存在假密码弹窗、钥匙串访问或 Telegram 回传的任何明文证据，故其『密码框诱导』子轨归属无法在本文件层面成立，应改判为 silent_infostealer_dropper。其 UI 层实际诱骗行为已超出本样本的静态可证边界，需依赖父事件或运行时样本另行取证。

**本地磁盘实测证据锚点**：
- 内层 Mach-O 实测 SHA-256 为 9b5ba906…a695、大小 36,072 字节，魔数 cffaedfe07000001（64 位小端 Mach-O），bin_certs 为空即无签名证书链。
- 解包仅 1 个成员；静态提取到双域回连端点 hxxps://fudcitydelivers[.]com/net[.]php 与 hxxps://sctemarkets[.]com/net[.]php。
- 二进制内嵌 Mozilla/5[.]0 (Windows NT 10[.]0; Win64; x64) AppleWebKit/537[.]36 … Chrome/83[.]0[.]4103[.]61 的 Windows Chrome User-Agent，与 macOS 文件格式不符，属平台指纹伪装。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称的『假 System Preferences 密码框』『钥匙串窃取』『Telegram 回传』在本样本 ground_truth 中无任何明文串或行为证据支撑，属于从母事件层推断而来，且超出了样本本身的证据边界。
- 原 MD 中 archive_sha256（aa9f6aa3…475de）未出现在 ground_truth 中，无法核验；实测仅确认内层 Mach-O 的 SHA-256 与 36,072 字节。
- 原 MD 家族名 MacStealer-FudCity 系依据域名与母事件的命名推断，ground_truth 未提供任何家族字符串或签名佐证。
<!-- CLAUDE_AUDIT_END -->
