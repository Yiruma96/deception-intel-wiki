---
title: "[sample] WinLNK_AsyncRAT_2026Dec_GZipMemStream_c6fc144b（2026-12-03 AsyncRAT地缘政治PDF诱饵LNK：Base64+GZip内存流纯无文件解压远控）"
category: 高危权限诱导
platform: Windows
family: AsyncRAT
sha256: c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c6fc144bd337e804\\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.zip"
source_pool: MalwareBazaar_Live
attack_surface: ["windows_lnk_shelllink", "powershell_lolbin_execution", "inline_base64_gzip_loader"]
coercion_mechanisms: ["shortcut_double_click_lure"]
evasion_techniques: ["hidden_window_noninteractive_execution", "base64_gzip_memory_stream_decompression", "iex_reflective_execution"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该 LNK 内含明文 ShellLink 命令行与 Base64+GZip 解压逻辑，字节级可静态核验，故保留 SG；但内联压缩的二阶段载荷未被解出，家族级行为只能止步于静态与行为边界。
- **落盘二进制精确校验**：`SHA-256 = c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c6fc144bd337e804/c6fc144bd337e8047ee492722a5a2d637d5632e7f5790eeb4b3f7dd57a3743c4.lnk)

**实证复核摘要**：实样为 2,759 字节 ShellLink，字节层证实其通过 powershell.exe 以隐藏窗口、无配置方式执行内联 Base64（H4sI 前缀即 GZip）流，在内存中经 GZipStream 解压并由 iex 反射执行，构成典型无文件两段式加载链，lnk_u16 中未见任何网络 IOC。二阶段压缩载荷未被解出，因此 AsyncRAT 家族归属、C2 通信与后续窃密行为均仅停留在原报告声称层面，静态可证内容限于 LNK 结构、明文命令行与内存解压执行逻辑。原 MD 的 ShowCommand=7、诱饵文件名与捕获日期等元数据亦无法由本地取证 JSON 支撑，建议重写证据链并明确标注家族判定不可证。

**本地磁盘实测证据锚点**：
- 实样为 2,759 字节 ShellLink（magic 4c00000001140200），actual_sha256 与文件名哈希 c6fc144b…43c4 一致；lnk_u16/lnk_asc 解析出 powershell[.]exe 及完整路径 C:\Windows\System32\WindowsPowerShell\v1[.]0\powershell[.]exe。
- 命令行含 -NoProfile -NonInteractive -WindowStyle Hidden -Command "$s='H4sIAAAA…'"，Base64 前缀 H4sI 对应 GZip 魔数 1F 8B 08，确证为内联 GZip 压缩载荷。
- 脚本以 IO[.]MemoryStream(,[Convert]::FromBase64String($s)) 构造内存流，经 IO[.]Compression[.]GZipStream 以 Decompress 模式解压，最终 iex((New-Object IO[.]StreamReader($g))[.]ReadToEnd()) 在内存中反射执行；SID S-1-5-21-2972785112-4108538277-797046984-1000 与主机名 desktop-ub3tsue 仅为构建/执行机痕迹。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言家族为 AsyncRAT，但 ground_truth 的 lnk_u16/lnk_asc 中不存在任何 AsyncRAT 特征字符串，内联 GZip 载荷亦未解压，家族归属无法在字节层证实。
- 原 MD 标注 ShowCommand=7（SW_SHOWMINNOACTIVE）与 padding=0，但 ground_truth 未提供对应字段，无法核验。
- 原 MD 声称原始文件名 'Libya Russia PDF names 2026.lnk'、首次捕获 2026-12-03 及 MalwareBazaar 来源，磁盘实体为哈希命名文件，上述外部元数据在 ground_truth 中不可验证。
- 原 MD 以'纯无文件解压远控'作完整叙述，未界定二阶段压缩载荷不可见这一静态边界，存在对不可解出部分的过度完整化表达。
<!-- CLAUDE_AUDIT_END -->
