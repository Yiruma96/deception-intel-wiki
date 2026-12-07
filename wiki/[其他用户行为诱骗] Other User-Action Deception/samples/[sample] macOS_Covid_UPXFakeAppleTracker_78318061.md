---
title: "[sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）"
category: 高危权限诱导
platform: macOS
family: OSX.Covid
sha256: 7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419
archive_sha256: 809631d5c1dfd10a9e185e7ca312eeddcdb46b3ba4afa60ab8cb61accbf3a5fa
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7831806172857a56\\covid"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Covid.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["upx_packed_macho", "unknown_payload_capability"]
coercion_mechanisms: ["unverified_pandemic_theme_lure"]
evasion_techniques: ["upx_packing", "unsigned_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_Covid_UPXFakeAppleTracker_78318061（SentinelOne披露OSX.Covid 704KB UPX加壳样本：借疫情热点冒充苹果官方组件投毒macOS）

> **一句话画像**：SentinelOne 前线披露的 704 KB 无签名 UPX 加壳样本 `OSX.Covid`：趁全球公共卫生热点冒充苹果相关疫情工具分发，通过 UPX 壳压缩隐藏真实载荷特征。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Covid` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `Covid/covid` / `Mach-O x86_64` / `704,528` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `archive_or_packed` |
| 本地解包实体路径 | [covid](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7831806172857a56/covid) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7831806172857a56\covid`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Covid.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Covid.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Covid.zip`) |
| 挂载主事件档案 | [[[事件] PyStealer采用临时签名将macOS窃密应用捆绑包伪装成PDF文档诱导点击越过安全警告运行案]] |

## 2. 实际攻击手法与静态逆向实证

- **热点事件诱饵 + UPX 无签名壳实证**：与 Android 端 `Coronavirus Finder`（`cdae6402`）形成跨端热点社会工程学对照。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_pandemic_theme_upx_trojan`
  - 诱导/胁迫机制：`fake_apple_covid_health_update_lure`
  - 规避与对抗特征：`upx_packed_704kb_unsigned_x86_64_macho`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本经 UPX 加壳，除壳标记外无任何明文行为字符串或 IOC，静态图谱无可提取特征，故剔除 SG，仅保留行为侧 HSDR 与 3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 7831806172857a563d7b4789acddc98fc11763aaf3cedf937630b4a9dce31419` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7831806172857a56/covid)

**实证复核摘要**：实样确为 704 KB 级未签名 x86_64 Mach-O，字节证据仅能证明其经 UPX 加壳，壳内载荷未在本地解压，真实能力与投递叙事均处于静态不可见状态。原报告将疫情热点诱饵、冒充苹果组件等情节作为已证事实，并给出与 Windows ShellLink 相关的 SG 命中依据，均超出 ground_truth 可验证范围。应改写为不透明二进制口径，诚实声明静态分析止步于壳层。

**本地磁盘实测证据锚点**：
- 本地样本为 704,528 字节 Mach-O x86_64（magic cffaedfe），SHA-256 与 MD 一致，bin_certs 为空（未签名）
- 唯一可提取明细字符串为 UPX 壳标记 "$Info: This file is packed with the UPX executable packer hxxp://upx[.]sf[.]net $"
- 除该壳标记外，ground_truth 未提供任何 URL、域名或行为字符串

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 SG 命中依据再次写成解析 Windows ShellLink（SW_SHOWMINNOACTIVE=7 加文档/记事本），与 UPX 加壳 macOS Mach-O 完全不符
- 原 MD 宣称 SG+HSDR 可命中，但样本加壳后无明文行为字符串，静态边界必须降级为不透明二进制口径
- 原 MD 所述冒充苹果官方疫情健康更新的诱导叙事，在 ground_truth 中仅能对应文件名 covid，无可验证界面文案、外联 URL 或行为字节
<!-- CLAUDE_AUDIT_END -->
