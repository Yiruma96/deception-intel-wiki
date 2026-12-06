---
title: "[sample] WinLNK_ConnectWise_2026Dec_RMMProject_4cb1b4f9（2026-12-05 滥用合法远控ConnectWise/ScreenConnect项目概览LNK：静默部署合规签名远控）"
category: 高危权限诱导
platform: Windows/LNK
family: ConnectWise-RMMAbuse
sha256: 4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb1b4f922d39ee2\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_legit_rmm_deployment
coercion_mechanisms:
  - project_overview_document_shortcut_lure
evasion_techniques:
  - legitimate_signed_connectwise_rmm_abuse
  - sw_showminnoactive_7_shell32_icon_spoof
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_ConnectWise_2026Dec_RMMProject_4cb1b4f9（2026-12-05 滥用合法远控ConnectWise/ScreenConnect项目概览LNK：静默部署合规签名远控）

> **一句话画像**：**2026-12-05** 最新捕获的商业 RMM 滥用实样 `gaskiprojectoverview.lnk`（2.4 KB）：借项目概览文档外观与 `SHELL32.dll` 图标，经 `ShowCommand=7` 静默触发后台脚本下载并静默安装**合法签名的 ConnectWise ScreenConnect 远控客户端**，绕过传统恶意软件查杀直接获取交互式桌面控制权。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/LNK` / `ConnectWise-RMMAbuse` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `gaskiprojectoverview.lnk` / `2026-12-05` / `2,428` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell` / `padding=0` |
| 本地 LNK 实体路径 | [4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4cb1b4f922d39ee2/4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4cb1b4f922d39ee2\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4cb1b4f922d39ee287a5cdc418183cc3745efc2f25ee48349555d58eaf4e1325.zip`) |
| 挂载主事件档案 | [[[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 合法 RMM 静默纳管最新实证**：证明单看二阶段二进制有效厂商签名必然放行，必须前置在 `.lnk -> script -> 非预期 RMM 安装` 进程链由 `HSDR` 截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_legit_rmm_deployment`
  - 诱导/胁迫机制：`project_overview_document_shortcut_lure`
  - 规避与对抗特征：`legitimate_signed_connectwise_rmm_abuse, sw_showminnoactive_7_shell32_icon_spoof`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
