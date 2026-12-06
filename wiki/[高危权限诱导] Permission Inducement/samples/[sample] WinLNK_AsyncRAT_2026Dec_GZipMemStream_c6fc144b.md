---
title: "[sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b（2026-12-03 AsyncRAT地缘政治PDF诱饵LNK：Base64+GZip内存流纯无文件解压远控）"
category: 高危权限诱导
platform: Windows/LNK
family: AsyncRAT
sha256: c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c6fc144bd337e804\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_fileless_gzip_memory_loader
coercion_mechanisms:
  - geopolitical_libya_russia_pdf_names_2026_lure
evasion_techniques:
  - base64_plus_gzipstream_in_memory_decompression
  - sw_showminnoactive_7_shell32_icon
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b（2026-12-03 AsyncRAT地缘政治PDF诱饵LNK：Base64+GZip内存流纯无文件解压远控）

> **一句话画像**：**2026-12-03** 捕获的 `AsyncRAT` 地缘政治文档诱饵 `Libya Russia PDF names 2026.lnk`（2.75 KB）：在 ShellLink 参数中直接内联 Base64 编码的 GZip 压缩流，经 `MemoryStream + GZipStream` 在纯内存中解压执行二阶段载荷，无须额外外网首跳下载即可触发远控驻留。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/LNK` / `AsyncRAT` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `Libya Russia PDF names 2026.lnk` / `2026-12-03` / `2,759` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell` / `padding=0` |
| 本地 LNK 实体路径 | [c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c6fc144bd337e804/c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c6fc144bd337e804\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip`) |
| 挂载主事件档案 | [[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **纯内联 GZip 内存流自解压 LNK 实证**：无硬编码恶意 URL 绕过静态域名检测，`SG` 对 LNK 参数内出现内存流解压缩原语具备高置信度识别力。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_fileless_gzip_memory_loader`
  - 诱导/胁迫机制：`geopolitical_libya_russia_pdf_names_2026_lure`
  - 规避与对抗特征：`base64_plus_gzipstream_in_memory_decompression, sw_showminnoactive_7_shell32_icon`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
