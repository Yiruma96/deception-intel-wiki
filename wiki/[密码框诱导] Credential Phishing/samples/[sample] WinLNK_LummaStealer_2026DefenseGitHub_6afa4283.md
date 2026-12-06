---
title: "[sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283（2026-11-27 LummaStealer防务研讨会LNK：伪装PDF图标+滥用GitHub Raw直链拉取VBS窃密载荷）"
category: 密码框诱导
platform: Windows/LNK
family: LummaStealer
sha256: 6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6afa4283b2164247\6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_pdf_icon_spoof
  - legitimate_github_raw_stage_drop
coercion_mechanisms:
  - india_israel_defense_capability_seminar_pdf_lure
evasion_techniques:
  - raw_githubusercontent_com_vbs_hosting
  - sw_showminnoactive_7_curl_fetch
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_LummaStealer_2026DefenseGitHub_6afa4283（2026-11-27 LummaStealer防务研讨会LNK：伪装PDF图标+滥用GitHub Raw直链拉取VBS窃密载荷）

> **一句话画像**：2026-11-27 捕获的 `LummaStealer` 军政主题快捷方式 `India-israel land forces capability seminar.lnk`（1.2 KB）：伪造 `Documents.pdf` 文档感官与 `SHELL32.dll` 图标，以 `ShowCommand=7` 静默借系统自带工具从高信誉域名 **`raw[.]githubusercontent[.]com/adheragupta-max/.../final[.]vbs`** 拉取二阶段脚本部署浏览器/钱包窃密木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `LummaStealer` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `India-israel land forces capability seminar.lnk` / `2026-11-27` / `1,232` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=curl` / `padding=0` |
| 外链（已脱敏） | `hxxps://raw[.]githubusercontent[.]com/adheragupta-max/ht6gvd7j/refs/heads/main/final[.]vbs` |
| 本地 LNK 实体路径 | [6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6afa4283b2164247/6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6afa4283b2164247\6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6afa4283b2164247b05668c063698157f5af9a6449d7f2736758f3fd4d720152.zip`) |
| 挂载主事件档案 | [[[事件] Lumma Stealer 2025全球感染39万台终端与微软多国联合捣毁2300域名案]] |

## 2. 实际攻击手法与静态逆向实证

- **顶级代码托管域直链投递窃密器实证**：与 Wave 26 滥用 Bitbucket、Google→Discord 的 SVG 样本跨平台印证“合法白域托管二阶段脚本”趋势。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_pdf_icon_spoof, legitimate_github_raw_stage_drop`
  - 诱导/胁迫机制：`india_israel_defense_capability_seminar_pdf_lure`
  - 规避与对抗特征：`raw_githubusercontent_com_vbs_hosting, sw_showminnoactive_7_curl_fetch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
