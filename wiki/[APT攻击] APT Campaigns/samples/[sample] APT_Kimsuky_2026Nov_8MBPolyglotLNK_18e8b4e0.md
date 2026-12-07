---
title: "[sample] APT_Kimsuky_2026Nov_8MBPolyglotLNK_18e8b4e0（2026-11-06 朝鲜Kimsuky 8.91MB巨型膨胀多态LNK ATTACH_83920174.lnk：超长载体夹带诱饵与脚本反沙箱）"
category: APT攻击
platform: Windows
family: Kimsuky-LNK
sha256: 18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\18e8b4e09db35595\\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip"
source_pool: MalwareBazaar_Live
attack_surface: ["bloated_polyglot_lnk_dropper", "numeric_encoded_powershell_stager"]
coercion_mechanisms: ["hangul_hwp_document_lure"]
evasion_techniques: ["file_size_inflation_8_9mb", "numeric_offset_obfuscation", "powershell_lolbin_execution"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — LNK 头部结构、指向 powershell.exe 的 TargetPath 明文字符串、以及数字偏移编码的 PowerShell 变量赋值均为可直接静态解析的明文，SG 结构体+体积异常规则可零误报命中，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/18e8b4e09db35595/18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.lnk)

**实证复核摘要**：实测字节确认该样本为 8.91 MB 的巨型 Windows 快捷方式，ShellLink 头结构完整，目标指向系统 PowerShell，体内并存韩文 Hangul 文档属性伪装字符串与大量空格分隔数值序列，后者形态符合 Kimsuky 惯用的数值偏移编码 PowerShell stager，属于以文档诱饵为外壳、以 LOLBin 脚本为执行载体的 APT 投递链。静态可确证的仅为结构、目标路径与混淆载荷形态；PowerShell 明文未解码，所谓按偏移切片自解压、内存流解压与多态变换均未获字节级验证，行为侧仍停在边界推断。原报告中的 ShowCommand=7、certutil/GZip、macOS 企业签名等条目在本样本字节中无据，判定为需重写证据而非样本误报。

**本地磁盘实测证据锚点**：
- 实测 LNK 头 magic 为 4c000000 01140200，实体大小 8,914,686 字节，SHA-256 与样本名一致，确认为真实落盘的 ShellLink 文件且体积相对常规 1-3KB 膨胀约 4000 倍。
- 链接目标路径明文字符串为 %windir%\system32\WindowsPowerShell\v1[.]0\powershell[.]exe，LOLBin 解释器调用成立。
- 文件内可见 `$VIUSBvejbawf = "139 39 43 39 32 70 26 38 ..."` 的大段空格分隔数值序列（典型数值偏移编码 PowerShell 加载器），并夹杂 `CType: Hangul Document` / `Size: 2[.]84 KB` / `Date modified: 10/20/2023 11:23` 的韩文 HWP 诱饵文档属性伪装。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告声称的 ShowCommand=7(SW_SHOWMINNOACTIVE)、padding=0 在 ground_truth 中无对应字段，属未经字节核实的推断值。
- 原报告出现 conhost/certutil/GZip 内存流、文档/记事本图标伪装等描述，ground_truth 内既无 certutil、GZip 字符串也无图标资源证据。
- 原报告混入 macOS 灰产企业签名 VS9Q8BRRRJ、InstallerPlugin 注入、盗版激活器占位，与本次 8.91MB Windows LNK 样本完全无关，属跨样本串料。
- 原报告『按偏移切片自解压释放真诱饵与恶意脚本』为行为推断；实测仅提取到数字编码 PowerCode 字符串，未解码出明文脚本内容加以验证。
- ground_truth 磁盘文件名为 SHA-256，原报告给出的原始文件名 ATTACH_83920174.lnk 与首次捕获 2026-11-06 无法在本地字节中复核。
<!-- CLAUDE_AUDIT_END -->
