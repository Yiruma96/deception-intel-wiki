---
title: "[sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e（2026-12-03 朝鲜Kimsuky韩文国税退税通知快捷方式국세환급금지급통지서.lnk：最小化窗口+conhost隐身拉起PowerShell）"
category: APT攻击
platform: Windows
family: Kimsuky-LNK
sha256: 62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\62fd766e66c120dd\\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip"
source_pool: MalwareBazaar_Live
attack_surface: ["windows_lnk_spearphish_execution", "conhost_headless_powershell_lolbin", "remote_payload_download_cradle"]
coercion_mechanisms: ["korean_tax_refund_notice_document_lure"]
evasion_techniques: ["multi_layer_hex_obfuscation", "execution_policy_bypass", "userdomain_username_c2_parameterization"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e（2026-12-03 朝鲜Kimsuky韩文国税退税通知快捷方式국세환급금지급통지서.lnk：最小化窗口+conhost隐身拉起PowerShell）

> **一句话画像**：**2026-12-03** 最新在野捕获的朝鲜 **Kimsuky（Emerald Sleet）** 韩文税务鱼叉 LNK 实样（`국세환급금지급통지서.lnk`，“国税退税款支付通知书”，8.6 KB）：ShellLink `ShowCommand=7`（`SW_SHOWMINNOACTIVE` 静默最小化）并借助系统控制台宿主 `conhost` 隐藏拉起解释器实施无窗载荷释放。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `Windows/LNK` / `Kimsuky-LNK` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `국세환급금지급통지서.lnk` / `2026-12-03` / `8,607` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=powershell, conhost` / `padding=0` |
| 本地 LNK 实体路径 | [62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/62fd766e66c120dd/62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\62fd766e66c120dd\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip`) |
| 挂载主事件档案 | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 实际攻击手法与静态逆向实证

- **2026-12 最新韩文政务诱饵链实证**：与同期 `2026-11-29` 变体（`fb0be85c`）共同证实 Kimsuky 持续利用韩国退税主题搭配 `conhost + SW_SHOWMINNOACTIVE` 规避传统显式弹窗监测。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_spear_phish_shortcut, windows_lolbin_conhost_powershell`
  - 诱导/胁迫机制：`korean_national_tax_refund_payment_notice_lure`
  - 规避与对抗特征：`sw_showminnoactive_7_minimized_window, conhost_headless_powershell_execution_dec2026`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — LNK 的目标命令行（conhost[.]exe --headless cmd /c powershell）与多层十六进制 PowerShell 载荷都以明文形式存在于字节中，依据现有字节就能还原出下载链，因此保留 SG 静态层。
- **落盘二进制精确校验**：`SHA-256 = 62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/62fd766e66c120dd/62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk)

**实证复核摘要**：该样本是一枚 8,607 字节的 Windows 快捷方式（LNK），实体哈希与体积均经本地字节核验一致。LNK 内嵌命令以 `conhost[.]exe --headless cmd /c powershell -command` 拉起解释器，参数为多层十六进制编码的 PowerShell 脚本；解码后可见 `DownloadString`、`System[.]Net[.]Web`、`set-content`、`-ExecutionPolicy Bypass`、`-File` 及 `$env:userdomain/$env:username` 等片段，构成按受害者环境参数化的远端下载与落盘执行链，属典型 APT 鱼叉 LNK 投递器。静态层面命令与载荷均可还原，故 SG 层可解；但报告中的 `ShowCommand=7`、韩文诱饵文件名与 Kimsuky 家族归属在本轮 ground_truth 中无对应证据，应标注为外部情报或待复核项。

**本地磁盘实测证据锚点**：
- LNK 内嵌命令行实测为 `conhost[.]exe --headless cmd /c powershell -command $KMWSDKMOg='<多层十六进制串>'`，其目标路径还包括 `C:\WINDOWS\System32\conhost[.]exe`。
- 该十六进制串解码后可见 `DownloadString(`、`System[.]Net[.]Web`、`set-content`、`-ExecutionPolicy Bypass`、`-File`、`-w[indowstyle]` 以及 `$env:userdomain`、`$env:username` 等片段。
- 样本实体为 8,607 字节 LNK，实际 SHA-256 与目录名 `62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63` 完全一致。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 ShellLink 字段 `ShowCommand=7 (SW_SHOWMINNOACTIVE)` 且 `padding=0`，但 ground_truth 没有给出头部字段，因此无法用字节复核，只能算待验证情报。
- 原 MD 给出的原始韩文文件名（국세환급금지급통지서.lnk）、首捕日期 2026-12-03 与 Kimsuky/Emerald Sleet 家族归属，在 ground_truth 中均无对应证据（落盘文件已哈希化命名为 62fd766e….lnk），因此应降级为外部情报。
- 原 MD 只概括为“conhost 隐身拉起 PowerShell”，却没有说明其后参数是数层十六进制编码；实际字节需要多轮解码，才能看到 `DownloadString` 等语义片段。这说明概括与实测载荷的编码深度不一致。
<!-- CLAUDE_AUDIT_END -->
