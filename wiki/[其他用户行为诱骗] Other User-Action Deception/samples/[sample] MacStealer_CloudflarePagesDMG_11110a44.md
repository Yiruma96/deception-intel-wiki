---
title: "[sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-CFPagesDMG
sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
archive_sha256: 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22
first_seen: Historical/LocalPool
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip"
attack_surface: ["macos_dmg_installer_lure", "remote_stage2_payload_fetch"]
coercion_mechanisms: ["no_verified_ui_coercion"]
evasion_techniques: ["cloudflare_pages_legitimate_hosting", "compressed_dmg_container", "curl_stage2_silent_fetch"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-CFPagesDMG]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: local_macos_mb
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] MacStealer_CloudflarePagesDMG_11110a44（1.07MB macOS DMG载体滥用Cloudflare Pages合法云托管拉取窃密载荷）

> **一句话核心结论**：1.07 MB 真实在野 macOS `.dmg` 磁盘映像载体，将二阶段窃密下载端点托管于高信誉合法静态云服务 `*.pages[.]dev`（Cloudflare Pages），规避传统域名黑名单并在挂载运行后触发后续密码框与钥匙串窃取。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` |
| 归档包 SHA-256 / 体积 | `4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` / `1,072,152` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-CFPagesDMG** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 滥用Azure Blob与AWS S3及Cloudflare Pages合法云存储托管钓鱼登录页]] |
| 归档内核心路径 | `11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.dmg` |

| 静态命中行为特征 | `remote_stage_fetch` |
| 本地实体归档路径（密码 `infected`） | [11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云平台滥用抗封禁**：静态提取出硬编码外联端点 `hxxps://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t[.]pages[.]dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26N`，利用随机 48 位子域托管于 Cloudflare 官方 `pages.dev` 域名之下，使基于主域信誉的网关策略失效。
- **DMG 视觉诱导载体特征**：以 1.07 MB 紧凑 `.dmg` 镜像封装（典型 macOS 窃密器用于挂载自定义背景指引图、诱导用户将图标拖入 Terminal 或右键打开以绕过 Gatekeeper 拦截的标准形态）。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | DMG 镜像内嵌无合法公证脚本/载荷且指向高熵随机子域 `pages[.]dev` 远程拉取链路 | **直接命中** |
| `HSDR` | 监测挂载 `/Volumes/*` 目录下启动的进程向 `pages[.]dev` 拉取代码并执行假密码弹窗 | **直接命中** |
| `3B-Agent` | 对挂载 DMG 窗口中出现“右键打开/拖入终端”视觉指引与后续假系统密码框进行多模态阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_dmg_installer_lure`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`dmg_drag_or_right_click_gatekeeper_bypass`
- **对抗规避手法（`evasion_techniques`）**：`cloudflare_pages_legitimate_hosting`, `dmg_container_obfuscation`, `remote_stage_fetch`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 归档内 DMG 首字节为 78 DA（zlib 压缩流），ground_truth 未解包出 APFS/HFS+ 文件系统、Mach-O 或脚本明文，SG 静态层缺少字节级判定条件，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 4073d22b2f894a68f4dd3f9cebb367d518e4a24e30f7ce8be849e6a355066a22` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/11110a446c3d9be21e180834816f8ca67030347aa027f16ac08aaa64f02ab554.zip)

**实证复核摘要**：本地实测确认该样本为 1.07 MB ZIP，内仅含单个 1,110,874 字节 DMG；DMG 首字节为 78 DA，属 zlib 压缩流，未解包出文件系统或 Mach-O，静态可分析面受限。原始字节可稳定提取 Cloudflare Pages 二阶段端点及 nohup curl -s 静默拉取命令，行为边界指向投递器而非可验证的密码框 UI。ground_truth 中不存在 osascript/SwiftUI 假密码弹窗、网页登录框或银行覆盖层证据，故按目录口径重分类为静默窃密投递子类。其二阶段载荷内容与最终窃密行为因容器未解包而无法确认，静态结论仅限行为边界。

**本地磁盘实测证据锚点**：
- 归档 ZIP 实测 1,072,152 字节（SHA-256 4073d22b…），仅含 1 个成员 11110a44….dmg（1,110,874 字节，SHA-256 11110a44…）。
- 该 DMG 文件头为 78 DA（zlib 压缩流），is_macho/is_pe/is_script 均为 false，未解包出文件系统、Mach-O 或脚本。
- DMG 原始字节中提取到硬编码二阶段端点 hxxps://tbgd7je99khvxjp6aciuqe0dewnjy2ldkihnqee6yebgom4t[.]pages[.]dev/4mjYQAKcQPICNJ5qGSWnmoy1WKNQ26NuqUnm53EjQtFHaaBQ8SZEgzOVaiFV4bQasYr4J，并命中 nohup curl -s 同一端点的静默拉取行为串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将 macos_fake_password_dialog_chain 及「挂载运行后触发密码框与钥匙串窃取」写成已证事实，但 ground_truth 仅提取到 Cloudflare Pages 端点与 nohup curl -s 行为串，无任何假密码弹窗/osascript/SwiftUI/Keychain 明文证据，属未经字节验证的行为外推。
- 原 MD 的 solvable_layers 含 SG，与实测不符：DMG 为 78 DA zlib 压缩流且未解包出文件系统或可执行体，SG 静态层不具备判定条件。
- 原 MD 的「MacStealer」家族名与密钥窃取定性缺乏 ground_truth 中的家族指纹/配置佐证，实测仅能确证为经 Cloudflare Pages 拉取二阶段的 DMG 投递器。
<!-- CLAUDE_AUDIT_END -->
