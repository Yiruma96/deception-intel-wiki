---
title: "[sample] WinLNK_AgentTesla_2026PO_Certutil_9cd0777a（2026-11-12 AgentTesla外贸采购单LNK PO-12061723488.lnk：SHELL32图标+最小化cmd与certutil落盘窃密）"
category: 密码框诱导
platform: Windows/LNK
family: AgentTesla
sha256: 9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9cd0777a512fedaa\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_b2b_po_dropper
  - windows_lolbin_cmd_certutil
coercion_mechanisms:
  - b2b_purchase_order_po_12061723488_lure
evasion_techniques:
  - sw_showminnoactive_7_certutil_decode_fetch
  - shell32_dll_document_icon_spoof
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_AgentTesla_2026PO_Certutil_9cd0777a（2026-11-12 AgentTesla外贸采购单LNK PO-12061723488.lnk：SHELL32图标+最小化cmd与certutil落盘窃密）

> **一句话画像**：2026-11-12 捕获的经典企业邮箱/浏览器窃密木马 `AgentTesla` 采购单诱饵 `PO-12061723488.lnk`（2.48 KB）：以 `shell32.dll` 图标与 `SW_SHOWMINNOACTIVE=7` 隐身调用系统解释器与 `certutil` 落地 .NET 窃密主体，专门收割外贸财务人员 Outlook/浏览器/FTP 明文凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `AgentTesla` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `PO-12061723488.lnk` / `2026-11-12` / `2,480` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=cmd.exe, certutil` / `padding=0` |
| 本地 LNK 实体路径 | [9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9cd0777a512fedaa/9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9cd0777a512fedaa\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9cd0777a512fedaab15c431661076017715b99eba96188c4d1c01f943861ee04.zip`) |
| 挂载主事件档案 | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实际攻击手法与静态逆向实证

- **B2B 采购单 + `cmd/certutil` 离地工具链**：与同期 `XWorm`（`d4970278`）共享高度模板化的外贸 PO LNK 生成框架。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_b2b_po_dropper, windows_lolbin_cmd_certutil`
  - 诱导/胁迫机制：`b2b_purchase_order_po_12061723488_lure`
  - 规避与对抗特征：`sw_showminnoactive_7_certutil_decode_fetch, shell32_dll_document_icon_spoof`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
