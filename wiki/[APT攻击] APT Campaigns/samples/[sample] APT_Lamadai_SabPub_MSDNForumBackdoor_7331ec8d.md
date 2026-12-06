---
title: "[sample] APT_Lamadai_SabPub_MSDNForumBackdoor_7331ec8d（APT定向macOS后门Lamadai/SabPub/Olyx.C：LaunchAgents驻留与MSDN论坛伪装特征）"
category: APT攻击
platform: macOS
family: Lamadai-SabPub-APT
sha256: 7331ec8d56f500d8255ceca46c3df1839b58671b54f8c5aed5597065ae3547b0
archive_sha256: aeeaf28c483980943e89fe59ef6d1104fbf4022b228bb701d1a6ae915f0da7fe
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\7331ec8d56f500d8\Olyx"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Lamadai (Olyx, PubSab, SabPub).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - apt_targeted_macos_backdoor
  - macos_launchagent_persistence
coercion_mechanisms:
  - targeted_office_exploit_or_spear_phish_drop
evasion_techniques:
  - compact_46kb_unsigned_apt_implant
  - msdn_forum_decoy_traffic_strings
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] APT28 OSX.Komplex与定向监控CDDS及CallMe针对macOS外交与社会活动人士的间谍行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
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
