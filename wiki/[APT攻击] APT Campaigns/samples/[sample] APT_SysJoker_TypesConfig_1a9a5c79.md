---
title: "[sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）"
category: APT攻击
platform: macOS
family: SysJoker
sha256: 1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac
archive_sha256: 34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da
first_seen: Historical/LocalPool
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1a9a5c797777f374\\inner_extracted\\1a9a5c79_types-config.ts"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\SysJoker.zip"
attack_surface: ["macos_apt_implant", "macos_developer_supply_chain_lure"]
coercion_mechanisms: ["typescript_config_file_masquerade"]
evasion_techniques: ["source_extension_binary_camouflage", "google_drive_dead_drop_c2", "launchagent_plist_masquerade"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, APT攻击, SysJoker]
created: 2026-12-06
updated: 2026-12-06
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_SysJoker_TypesConfig_1a9a5c79（冒充types-config.ts的Universal Fat后门+Google Drive动态C2死信箱）

> **一句话核心结论**：真实 Objective-See `SysJoker.zip` 实测样本（`types-config.ts` `1a9a5c797777`，98 KB），将双架构 Universal Fat Mach-O 伪装成 TypeScript 配置文件（Ad-Hoc 标识 `test-5555...`），经硬编码 Google Drive 下载链接动态解码真实 C2 并借助 LaunchAgents 持久潜伏。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` |
| 归档包 SHA-256 / 体积 | `34928b119c218c0fdf2c285a784feec4ea312287267a18ce4e727f490b2bc2da` / `98,977` 字节（含 `3` 项） |
| 威胁家族 / 平台 / 来源池 | **SysJoker** / macOS / `ObjectiveSee_Local` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] SysJoker伪装TypeScript配置与Google Drive死信箱跨平台macOS后门]] |
| 归档内核心路径 | `SysJoker/types-config.ts` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=test-555549448174817ef4cf398d975b7860466eaec7`) |
| 静态命中行为特征 | `launchd_persist` |
| 本地实体归档路径（密码 `infect3d / infected`） | [SysJoker.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a9a5c797777f374/inner_extracted/1a9a5c79_types-config.ts) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1a9a5c797777f374\inner_extracted\1a9a5c79_types-config.ts`) |

## 2. 实测逆向证据与攻击手法剖析

- **前端源码扩展名伪装可执行体**：二进制文件以 `.ts`（TypeScript 源码）命名却实为 Universal Fat Mach-O（Ad-Hoc 临时签名 `test-555549448174817ef4cf398d975b7860466eaec7`），链接 `libc++` 与 `libcurl.4.dylib`，极具开发者环境迷惑性。
- **Google Drive 死信箱动态寻址**：静态直接提取出硬编码死信箱地址 `hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu`，通过合法云盘文档动态下发编码 C2 域名，并配合 `launchd_persist` 长期驻留。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 文件扩展名为 `.ts` 但文件头为 Mach-O Universal Fat + 硬编码 Google Drive 下载型死信箱 + LaunchAgents 驻留 | **直接命中** |
| `HSDR` | 拦截伪装源码文件被直接执行后访问 Google Drive 死信箱并写入持久化配置 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_apt_implant`, `macos_developer_supply_chain_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`typescript_source_file_extension_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`ts_extension_macho_camouflage`, `universal_fat_adhoc_test_id`, `google_drive_dead_drop_c2`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载荷为无签名 Mach-O（bin_certs 为空）且存在 .ts 扩展名与 cafebabe magic 的强不一致，SG 可稳定判定其为伪装可执行体，故保留。
- **落盘二进制精确校验**：`SHA-256 = 1a9a5c797777f37463b44de2b49a7f95abca786db3977dcdac0f79da739c08ac` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1a9a5c797777f374/inner_extracted/1a9a5c79_types-config.ts)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：实测内层 types-config.ts 为 360,176 字节 Universal Fat Mach-O（magic cafebabe），扩展名与真实格式强冲突，SHA-256 与 E1 修正后一致。载荷内嵌 Google Drive 下载分发链接，并命中 /Library/LaunchAgents 及其 com[.]apple[.]update[.]plist 伪装路径与 Safari 14_1_2 UA 字符串，可作为其 LaunchAgent 持久化与死信箱取件的实证。原报告 98 KB 体积口径与 libc++/libcurl 链接细节缺乏实测支撑，须按 360,176 字节更正。

**本地磁盘实测证据锚点**：
- 内层 1a9a5c79_types-config.ts 实测 360,176 字节，magic cafebabe00000002 证实为 Universal Fat Mach-O，而非 TypeScript 源码；SHA-256 1a9a5c79… 与 E1 修正值一致
- 载荷内嵌 hxxps://drive[.]google[.]com/uc?export=download&id=1W64PQQxrwY3XjBnv_QAeBQu-ePr537eu 作为动态载荷/C2 分发入口
- beh_hits 命中 /Library/LaunchAgents 与 /Library/LaunchAgents/com[.]apple[.]update[.]plist 伪装持久化路径，并内嵌 macOS 10_15_7 Safari 14_1_2 UA 字符串

**自查纠偏记录（较旧版报告修正项）**：
- 体积口径错误：原 MD 称 98 KB / 98,977 字节（含 3 项），而 ground_truth 实测该载荷文件为 360,176 字节
- 原 MD 称链接 libc++ 与 libcurl.4.dylib，ground_truth 的 bin_beh 与 top_payloads 中无对应依赖证据
- 原 MD 的 local_sample_path 仍指向 SysJoker.zip 归档而非 E1 修正后实测的内层 types-config.ts 文件路径
- archive_sha256 34928b11… 未被 ground_truth 覆盖核验；Ad-Hoc 标识 test-55554944… 亦无 certs 字段可逐字比对
<!-- CLAUDE_AUDIT_END -->
