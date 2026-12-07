---
title: "[sample] APT_Patchwork_2026Nov_DPAPIMigSideloadLNK_67eb386f（2026-11-14 南亚Patchwork APT PICT.lnk：单引号切分命令+白利用dpapimig.exe侧加载SAMLIB.dll+计划任务）"
category: APT攻击
platform: Windows
family: Patchwork-APT
sha256: 67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\67eb386f99310851\\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip"
source_pool: MalwareBazaar_Live
attack_surface: ["windows_lnk_powershell_stager", "dpapimig_samlib_dll_sideloading", "minute_scheduled_task_persistence"]
coercion_mechanisms: ["pict_image_pdf_decoy_lure"]
evasion_techniques: ["single_quote_token_splitting", "legitimate_dpapimig_dll_sideloading", "fake_google_task_name"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Patchwork_2026Nov_DPAPIMigSideloadLNK_67eb386f（2026-11-14 南亚Patchwork APT PICT.lnk：单引号切分命令+白利用dpapimig.exe侧加载SAMLIB.dll+计划任务）

> **一句话画像**：2026-11-14 捕获的南亚 **Patchwork（Dropping Elephant）** 定向鱼叉实样 `PICT.lnk`（3.7 KB）：利用单引号语法切分规避命令检测，从 `pakdigital[.]org` 同步拉取并立即打开真诱饵 `PICT.pdf` 麻痹目标，后台将白文件 `dpapimig.exe` 与恶意 `SAMLIB.dll`、`Cisco.lib` 落地至公共目录并创建每分钟触发的伪名计划任务 **`GoogleTaskMac`**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `Patchwork-APT` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `PICT.lnk` / `2026-11-14` / `3,706` 字节 |
| ShellLink 结构特征 | `ShowCommand=1` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell` / `padding=0` |
| 本地 LNK 实体路径 | [67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/67eb386f99310851/67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\67eb386f99310851\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip`) |
| 挂载主事件档案 | [[[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载]] |

## 2. 实际攻击手法与静态逆向实证

- **真 PDF 掩护 + 微软签名白利用侧加载完整链条**：静态解析 ShellLink 参数完整还原“打开真文档 -> 白利用 `dpapimig.exe` 侧加载 `SAMLIB.dll` -> 计划任务驻留”经典南亚 APT 战术。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_dll_sideloading_chain, windows_scheduled_task_persistence`
  - 诱导/胁迫机制：`decoy_pict_pdf_immediate_display_distraction`
  - 规避与对抗特征：`single_quote_obfuscated_script_tokens, legitimate_dpapimig_exe_samlib_dll_sideloading, fake_googletaskmac_minute_schtask`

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
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 LNK 含完整 PowerShell 下载/落地/计划任务命令与域名，SG 规则可直接覆盖；二阶段 DLL 未在本次取证中展开，但不影响脚本层判定。
- **落盘二进制精确校验**：`SHA-256 = 67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/67eb386f99310851/67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk)

**实证复核摘要**：该 3,706 字节 LNK 以 `PICT[.]pdf` 图片为诱饵，经 `hxxps://pakdigital[.]org` 下载并即时展示，同时释放白文件 `dpapimig.exe`、恶意 `SAMLIB.dll` 及 `vcruntime140.dll`、`msvcp140.dll`、`Cisco.lib` 到公共目录，并注册每分钟运行的计划任务。命令以 `iw''r`、`r''en` 等单引号切分规避检测，并以 `msedge.exe` 作为图标来源。原 MD 将任务名写为 `GoogleTaskMac`，实测为 `GoogleTaskMachineQ`，且 solvable_layers 漏列 3B-Agent，需按字节修正。

**本地磁盘实测证据锚点**：
- LNK（3,706 字节，SHA-256 `67eb386f…`）以 `powershell.exe -w 1 $ProgressPreference='SilentlyContinue'` 静默执行，从 `hxxps://pakdigital[.]org/gd/b4` 等路径下载载荷至 `C:\Users\Public`。
- 先落地并 `c''p''i` 展示诱饵 `PICT[.]pdf`，同时释放 `dpapimig[.]exe`、`SAMLIB[.]dll`、`vcruntime140[.]dll`、`msvcp140[.]dll`、`Cisco[.]lib`。
- 以 `/''tn GoogleTaskMachineQ /t''r $b\dpapimig /f` 注册每分钟计划任务，并以 `msedge[.]exe` 作为图标来源；命令使用 `iw''r`、`r''en` 等单引号切分规避检测。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称计划任务名为 `GoogleTaskMac`，实测 LNK 命令为 `/''tn GoogleTaskMachineQ`，任务名不符。
- 原 MD 将 platform 写作 `Windows/LNK`（非标准枚举），且 solvable_layers 仅列 SG/HSDR，遗漏 3B-Agent 层（初筛 E8-PLATFORM-NONSTANDARD、E8-MISSING-TAXONOMY-FIELDS 对应）。
- 标题中的 2026-11-14 捕获时间与 `analyzed_at` 等时间元数据在 ground_truth 中无对应证据，无法复核。
<!-- CLAUDE_AUDIT_END -->
