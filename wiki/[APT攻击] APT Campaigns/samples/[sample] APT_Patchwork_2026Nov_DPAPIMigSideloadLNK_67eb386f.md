---
title: "[sample] APT_Patchwork_2026Nov_DPAPIMigSideloadLNK_67eb386f（2026-11-14 南亚Patchwork APT PICT.lnk：单引号切分命令+白利用dpapimig.exe侧加载SAMLIB.dll+计划任务）"
category: APT攻击
platform: Windows/LNK
family: Patchwork-APT
sha256: 67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\67eb386f99310851\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\67eb386f99310851bca63c97ec80cc7a96f0f7605556ef8e7e1e042c4e521e9f.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_dll_sideloading_chain
  - windows_scheduled_task_persistence
coercion_mechanisms:
  - decoy_pict_pdf_immediate_display_distraction
evasion_techniques:
  - single_quote_obfuscated_script_tokens
  - legitimate_dpapimig_exe_samlib_dll_sideloading
  - fake_googletaskmac_minute_schtask
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] Patchwork（Dropping Elephant）假无人机学术会议LNK与VLC侧载.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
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
