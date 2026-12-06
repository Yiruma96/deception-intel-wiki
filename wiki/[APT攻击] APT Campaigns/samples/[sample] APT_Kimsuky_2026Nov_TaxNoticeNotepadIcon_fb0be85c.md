---
title: "[sample] APT_Kimsuky_2026Nov_TaxNoticeNotepadIcon_fb0be85c（2026-11-29 朝鲜Kimsuky同源退税LNK：伪装记事本notepad.exe图标与conhost最小化静默执行）"
category: APT攻击
platform: Windows/LNK
family: Kimsuky-LNK
sha256: fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb0be85cb7a4779b\fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_icon_spoofing
  - windows_lolbin_conhost_powershell
coercion_mechanisms:
  - korean_tax_refund_notice_notepad_icon_lure
evasion_techniques:
  - notepad_exe_icon_location_spoofing
  - sw_showminnoactive_7_conhost_stager
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] APT_Kimsuky_2026Nov_TaxNoticeNotepadIcon_fb0be85c（2026-11-29 朝鲜Kimsuky同源退税LNK：伪装记事本notepad.exe图标与conhost最小化静默执行）

> **一句话画像**：2026-11-29 捕获的同期 Kimsuky 韩文退税快捷方式 `국세환급금지급통지서.lnk`（7.9 KB）：在 ShellLink 图标字段显式指向 `Windows\System32\notepad.exe` 伪装为纯文本文档图标，降低用户对可执行快捷方式的警觉并借 `ShowCommand=7` + `conhost` 静默执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `Kimsuky-LNK` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `국세환급금지급통지서.lnk` / `2026-11-29` / `7,901` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell, conhost` / `padding=0` |
| 本地 LNK 实体路径 | [fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/fb0be85cb7a4779b/fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\fb0be85cb7a4779b\fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\fb0be85cb7a4779b8cadbf8f826848895cf0475e8af5d1481695350eb9b52397.zip`) |
| 挂载主事件档案 | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 实际攻击手法与静态逆向实证

- **图标欺骗 + 最小化执行组合**：通过将快捷方式图标伪装为常见办公/文本查看程序，配合 Windows 默认隐藏 `.lnk` 扩展名机制达成“文档图标运行脚本”诱导效果。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_icon_spoofing, windows_lolbin_conhost_powershell`
  - 诱导/胁迫机制：`korean_tax_refund_notice_notepad_icon_lure`
  - 规避与对抗特征：`notepad_exe_icon_location_spoofing, sw_showminnoactive_7_conhost_stager`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
