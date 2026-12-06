---
title: "[sample] APT_Kimsuky_2026Dec_KoreanTaxRefundLNK_62fd766e（2026-12-03 朝鲜Kimsuky韩文国税退税通知快捷方式국세환급금지급통지서.lnk：最小化窗口+conhost隐身拉起PowerShell）"
category: APT攻击
platform: Windows/LNK
family: Kimsuky-LNK
sha256: 62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\62fd766e66c120dd\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_spear_phish_shortcut
  - windows_lolbin_conhost_powershell
coercion_mechanisms:
  - korean_national_tax_refund_payment_notice_lure
evasion_techniques:
  - sw_showminnoactive_7_minimized_window
  - conhost_headless_powershell_execution_dec2026
solvable_layers:
  - SG
  - HSDR
  - 3B-Agent
parent_event: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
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
