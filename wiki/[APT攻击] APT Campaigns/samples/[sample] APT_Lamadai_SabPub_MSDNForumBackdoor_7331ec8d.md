---
title: "[sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d（APT定向macOS后门Lamadai/SabPub/Olyx.C：LaunchAgents驻留与MSDN论坛伪装特征）"
category: APT攻击
platform: macOS
family: Lamadai-SabPub-APT
sha256: 7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0
archive_sha256: aeeaf28c483980943e89fe59ef6d1104fbf4022b228bb701d1a6ae915f0da7fe
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\7331ec8d56f500d8\\Olyx"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Lamadai (Olyx, PubSab, SabPub).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["macos_apt_backdoor_implant", "unsigned_mach_o_payload", "embedded_launchagent_plist"]
coercion_mechanisms: ["targeted_spearphish_delivery"]
evasion_techniques: ["no_code_signing", "minimal_plaintext_strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
behavior_5class: "其他社工投递"
harmony_demo_mapping: "静默 APT 后门（无 UI）：在鸿蒙 PC 上模拟“鱼叉文档投递→静默落地 32 位后门→LaunchAgent 等效自启→C2 回连”链路，不还原弹窗；重点验证端侧对老式无签名 32 位后门的静态检出与自启持久化拦截"
---
# [sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d（APT定向macOS后门Lamadai/SabPub/Olyx.C：LaunchAgents驻留与MSDN论坛伪装特征）

> **一句话画像**：面向 NGO/外交人士的经典定向 macOS APT 后门 `Lamadai / SabPub / Olyx.C`（46.1 KB 无签名 Mach-O）：借定向鱼叉办公文档释放并写入 `LaunchAgents` 驻留，内部伪装微软 MSDN 论坛 URL 混淆网络特征。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS` / `Lamadai-SabPub-APT` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `Lamadai (Olyx, PubSab, SabPub)/Olyx.C/Olyx` / `Mach-O Mach-O` / `46,120` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `launchd` |
| 本地解包实体路径 | [Olyx](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7331ec8d56f500d8/Olyx) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7331ec8d56f500d8\Olyx`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Lamadai (Olyx, PubSab, SabPub).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Lamadai%20(Olyx,%20PubSab,%20SabPub).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Lamadai (Olyx, PubSab, SabPub).zip`) |
| 挂载主事件档案 | [[[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动]] |

## 2. 实际攻击手法与静态逆向实证

- **经典定向 macOS APT 后门补全**：与 `IceFog`、`MacKontrol`、`WildPressure`、`Komplex` 共同构成多代 macOS APT 纵向演进基线。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apt_targeted_macos_backdoor, macos_launchagent_persistence`
  - 诱导/胁迫机制：`targeted_office_exploit_or_spear_phish_drop`
  - 规避与对抗特征：`compact_46kb_unsigned_apt_implant, msdn_forum_decoy_traffic_strings`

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
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本是 46,120 字节无签名 Mach-O，除内嵌一条 Apple plist DTD 字符串外无任何明文 URL、域名、命令行或脚本结构，SG 静态图谱无可解析落点，按零信任原则剔除 SG、仅保留行为侧研判。
- **落盘二进制精确校验**：`SHA-256 = 7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7331ec8d56f500d8/Olyx)

**实证复核摘要**：本样本为 46,120 字节无签名 64 位 Mach-O（Olyx），SHA-256 与 Objective-See 归档一致，确为 Lamadai/SabPub 家族载荷实体。ground_truth 仅提取到一条 Apple plist DTD 明文字符串，暗示内嵌 LaunchAgent 驻留模板，但无标签、路径或命令可供验证，其余网络通信与持久化细节均不可静态确认。原报告 SG 段落大量援引 Windows LNK、VS9Q8BRRRJ 签名、ConnectWise RMM、韩文退税单等无关特征，均无字节支撑，属跨样本拼接。按零信任原则，本样本静态边界为不透明二进制，仅保留 HSDR 与 3B-Agent 行为侧研判，SG 静态层予以剔除。

**本地磁盘实测证据锚点**：
- 落盘实样 SHA-256 为 `7331ec8d…3547b0`，大小 46,120 字节，magic `cefaedfe` 确证为 64 位 Mach-O；`bin_certs` 为空，样本无任何代码签名。
- `bin_beh` 仅命中一条明文 plist 声明：`<!DOCTYPE plist … "hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd">`，提示二进制内嵌 LaunchAgent plist 模板，但无可读标签、路径或命令。
- 除上述 DTD 外未提取到任何 URL、域名或 shell 命令字符串，静态可读面极小，行为链无法从字节层还原。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告 SG 段落所列 Windows ShellLink 结构体（SW_SHOWMINNOACTIVE=7）、conhost/certutil/GZip 内存流、.lNk 后缀混排、企业签名 VS9Q8BRRRJ、InstallerPlugin 注入、NULL.prova、ConnectWise RMM 静默安装等特征，在 ground_truth 中无任何字节支持（bin_certs 为空，bin_beh 仅一条 plist DTD）。
- 原报告声称的「MSDN 论坛伪装 URL」未被 bin_beh 检出；唯一可读 URL 为 hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd（plist DOCTYPE 声明），不构成 MSDN 伪装证据。
- 原报告 SG 层援引韩文退税单、军政防务 PDF、外贸 PO 扫描件、盗版 Office 激活窗等诱导语境，与本地 46KB Mach-O 实样无对应关系，属跨样本拼接。
- 原报告将「launchd」列为行为命中，但 ground_truth 仅提供 plist DOCTYPE 字符串，无法验证任何 LaunchAgents 写入路径、plist 标签名或启动参数。
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`其他社工投递`
- **方案 A 归属赛道**：`APT攻击`（细分类型：`apt_spearphish_chain`）
- **对应鸿蒙 PC 模拟目标**：静默 APT 后门（无 UI）：在鸿蒙 PC 上模拟“鱼叉文档投递→静默落地 32 位后门→LaunchAgent 等效自启→C2 回连”链路，不还原弹窗；重点验证端侧对老式无签名 32 位后门的静态检出与自启持久化拦截
- **界面诱骗规格（UI 复现要素）**：无诱骗界面[实测边界]：deep_gt 未提取到任何 api_symbols 与 high_value_strings，二进制内没有可复刻的弹窗文案。投递侧为定向鱼叉邮件加恶意 Word 文档（CVE-2012-0158）[同族动态行为参考·ESET 2012]，邮件正文与附件名需按同族公开报道复刻（伪装为时政/人权议题文档），不含应用内 UI。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 针对藏/维活动人士的定向鱼叉邮件，附件为利用 CVE-2012-0158 的恶意 Word 文档，释放 OSX.Lamadai/Olyx 后门 [同族参考·ESET].
- Step 2 (身份伪装/绕过): 落地为 32 位 i386 Mach-O（ncmds=11、仅 38 条符号），完全未签名、无 Entitlements；无 AppKit/Foundation 框架依赖，纯命令行静默运行。
- Step 3 (诱骗界面与交互): 无任何用户可见界面；用户与文档交互期间后门已静默驻留。
- Step 4 (关键系统API/命令调用): 符号表被剥离、无可读导入（本次 deep_gt 未直出 API）；MD 既有分析标注以 embedded LaunchAgent plist 写入 ~/Library/LaunchAgents 实现登录自启。
- Step 5 (窃密/持久化/外传): 回连 C2 接收指令并回传主机/文件信息（[同族参考] ESET 披露其具备文件窃取与远程控制）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Mach-O 结构：i386 32 位、ncmds=11、sym_count=38、runtimes 为空
- code_sig：signed=false、signing_id 为空、无 Entitlements/证书
- deep_gt 的 api_symbols、high_value_strings、urls 均为空数组（静态明文近乎为零）
- MD 元数据：attack_surface 标注 embedded_launchagent_plist，落地文件名为 Olyx

> **静态 vs 动态边界诚实声明**：仅 32 位结构、未签名、符号极简等元数据为字节级实证；API 与字符串全空，LaunchAgent 持久化与 C2 回连来自既有 MD 与家族公开分析，均以 [同族动态行为参考] 标注；pt_dossier 的“行为4/行为5”映射在本样本上无静态信号支撑。
<!-- HARMONYOS_REPRO_END -->
