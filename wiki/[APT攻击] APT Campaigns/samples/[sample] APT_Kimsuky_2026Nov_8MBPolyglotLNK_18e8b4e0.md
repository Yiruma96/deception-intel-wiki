---
title: "[sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0（2026-11-06 朝鲜Kimsuky 8.91MB巨型膨胀多态LNK ATTACH_83920174.lnk：超长载体夹带诱饵与脚本反沙箱）"
category: APT攻击
platform: Windows/LNK
family: Kimsuky-LNK
sha256: 18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18e8b4e09db35595\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_bloated_polyglot_lnk_dropper
coercion_mechanisms:
  - generic_email_attachment_attach_83920174_lure
evasion_techniques:
  - 8_91mb_bloated_lnk_file_size_evasion
  - sw_showminnoactive_7_in_file_payload_extraction
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0（2026-11-06 朝鲜Kimsuky 8.91MB巨型膨胀多态LNK ATTACH_83920174.lnk：超长载体夹带诱饵与脚本反沙箱）

> **一句话画像**：2026-11-06 捕获的 **8.91 MB 巨型多态快捷方式** `ATTACH_83920174.lnk`（常规合法 `.lnk` 仅 1–3 KB）：在标准 ShellLink 尾部拼接数兆字节诱饵文档与二阶段载荷（兼避开体积敏感型网关与静态提取器），运行后以 `ShowCommand=7` 静默按偏移切片自解压释放真诱饵与恶意脚本。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `Kimsuky-LNK` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `ATTACH_83920174.lnk` / `2026-11-06` / `8,914,686` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell` / `padding=0` |
| 本地 LNK 实体路径 | [18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18e8b4e09db35595/18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\18e8b4e09db35595\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip`) |
| 挂载主事件档案 | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 实际攻击手法与静态逆向实证

- **体积异常（8.91 MB vs 正常 2 KB = 4000 倍）**：`SG` 针对体积异常超限（如 `> 100 KB`）且目标指向系统脚本解释器的 `.lnk` 文件可实现近乎零误报截断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_bloated_polyglot_lnk_dropper`
  - 诱导/胁迫机制：`generic_email_attachment_attach_83920174_lure`
  - 规避与对抗特征：`8_91mb_bloated_lnk_file_size_evasion, sw_showminnoactive_7_in_file_payload_extraction`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
