---
title: "[sample] APT_NukeSped_CoinbaseCareers_fe336a03（朝鲜Lazarus假Coinbase高薪招聘PDF伪装Universal Fat后门）"
category: APT攻击
platform: macOS
family: NukeSped
sha256: fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853
archive_sha256: c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\fe336a032b564eef\\inner_extracted\\fe336a03_Coinbase_online_careers_2022_07.pdf_"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\NukeSped.zip"
attack_surface: ["macos_job_offer_lure_backdoor", "launchd_persistence", "pdf_renamed_fat_binary"]
coercion_mechanisms: ["fake_coinbase_recruitment_lure", "social_engineering_execution"]
evasion_techniques: ["pdf_trailing_underscore_filename_spoof", "universal_fat_binary", "safari_font_sync_agent_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, NukeSped]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_NukeSped_CoinbaseCareers_fe336a03（朝鲜Lazarus假Coinbase高薪招聘PDF伪装Universal Fat后门）

> **一句话核心结论**：真实 Objective-See `NukeSped.zip` 实测样本（`Coinbase_online_careers_2022_07.pdf_`，`fe336a032b56`），朝鲜 Lazarus 延续 Operation Dream Job 经典路线，以假 Coinbase 招聘职位描述 `.pdf_` 伪装 Universal Fat 可执行后门，内嵌真实 PDF 元数据掩护并建立持久化控制。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853` |
| 归档包 SHA-256 / 体积 | `c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f` / `81,185,882` 字节（含 `7` 项） |
| 威胁家族 / 平台 / 来源池 | **NukeSped** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击]] |
| 归档内核心路径 | `NukeSped/N/Coinbase_online_careers_2022_07.pdf_` |
| Mach-O 架构 / 签名链 | `x86_64` / `无签名` (`id=N/A`) |
| 静态命中行为特征 | `dns_or_proxy_hijack, launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [NukeSped.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe336a032b564eef/inner_extracted/fe336a03_Coinbase_online_careers_2022_07.pdf_) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fe336a032b564eef\inner_extracted\fe336a03_Coinbase_online_careers_2022_07.pdf_`) |

## 2. 实测逆向证据与攻击手法剖析

- **招聘文档双扩展名/尾划线伪装**：可执行二进制命名为 `Coinbase_online_careers_2022_07.pdf_`（Universal Fat 双架构 Mach-O），并内嵌真实 Adobe PDF 元数据（`ns.adobe.com/pdf/1.3/`、`xap/1.0/`）用于在执行同时打开诱饵招聘简章。
- **持久化与网络探测**：链接 `libcurl.4.dylib`，静态命中 `launchd_persist` 与 `dns_or_proxy_hijack`，用于针对加密行业高薪求职者的精准远控植入。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 文件名以 `.pdf_` 结尾的未签名 Universal Fat Mach-O 可执行文件 + 内嵌 PDF 头 + LaunchAgents 驻留 | **直接命中** |
| `HSDR` | 拦截伪装文档的可执行体启动后释放真实 PDF 同时外联 C2 与写入持久化项 | **直接命中** |
| `3B-Agent` | 识别招聘场景下诱导手动绕过 Gatekeeper 打开伪 PDF 职位说明的高危社工链 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_trojanized_job_offer_binary`, `macos_apt_implant`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_coinbase_career_pdf_lure`, `social_engineering_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`pdf_underscore_filename_spoof`, `universal_fat_binary`, `embedded_decoy_pdf_header`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — Universal Fat Mach-O 未加密，明文含 `/bin/bash`、`/Library/LaunchAgents/`、`pgrep -f safarifontsagent` 等持久化命令与符号，SG 层可直接解出。
- **落盘二进制精确校验**：`SHA-256 = fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fe336a032b564eef/inner_extracted/fe336a03_Coinbase_online_careers_2022_07.pdf_)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本是以假 Coinbase 招聘描述为诱饵的 macOS 后门：核心载荷实为 958,160 字节 Universal Fat Mach-O，以 `.pdf_` 尾划线命名伪装文档并携带 RDF/XMP 元数据，明文显示经 `/bin/bash` 向 `/Library/LaunchAgents/` 写入 `com[.]safari[.]fontsyncagent` 持久化项、投放 `/Library/Fonts/safarifontsagent` 并用 `pgrep` 做进程互斥。命名主题与 Lazarus 假招聘历史手法一致，但投放链路与 C2 未在本批字节中体现。原 MD 的“x86_64/无签名”与“dns_or_proxy_hijack”判断被实测证书与字符串否定，需按字节事实重写。

**本地磁盘实测证据锚点**：
- 核心载荷 `Coinbase_online_careers_2022_07.pdf_` 实测 958,160 B，SHA-256 `fe336a03…dd2853`，magic `cafebabe` 为 Universal Fat Mach-O（非单架构 x86_64）。
- 明文命中 `/bin/bash`、`/Library/LaunchAgents/`、`/Library/Fonts/safarifontsagent`、`com[.]safari[.]fontsyncagent[.]p`、`pgrep -f safarifontsagent` 及符号 `__Z15IsSafariFAExistv`，呈现字体同步代理伪装、LaunchAgents 持久化与进程互斥。
- 同包含 `Esilet.dmg`、`FinderFontsUpdater`（186,240 B，同证书）及诱饵 `readme.txt`；载荷带 RDF/XMP 元数据（`purl[.]org/dc/elements/1[.]1/`、`ns[.]adobe[.]com/pdf/1[.]3/`）与 `Developer ID Application: Shankey Nohria (264HFWQH63)` 证书。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称 Mach-O 架构 `x86_64`、`无签名 id=N/A`，实测 magic `cafebabe` 为 Universal Fat 多架构，且证书链含 `Developer ID Application: Shankey Nohria (264HFWQH63)`，两项判定均被字节否定。
- 原 MD 角色归档为 81,185,882 B / SHA `c00c36b9…`，与实测核心载荷 958,160 B / `fe336a03…dd2853` 不一致（E1 哈希不匹配），外层归档本身未在本批取证中给出。
- 原 MD 的静态命中 `dns_or_proxy_hijack` 在 ground_truth 中无对应字符串，仅 `launchd_persist` 有证据支撑。
- “执行同时打开诱饵招聘简章”仅由内嵌 RDF/XMP 元数据推断，打开行为与是否内嵌完整 PDF 均未字节验证。
<!-- CLAUDE_AUDIT_END -->
