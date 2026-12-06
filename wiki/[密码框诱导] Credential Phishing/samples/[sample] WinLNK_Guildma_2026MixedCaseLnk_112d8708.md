---
title: "[sample] WinLNK_Guildma_2026MixedCaseLnk_112d8708（2026-11-05 拉美银行木马Guildma混排大小写后缀.lNk快捷方式：最小化cmd触发网银覆盖载荷）"
category: 密码框诱导
platform: Windows/LNK
family: Guildma-Banker
sha256: 112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\112d870878ff5037\112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_latam_banking_dropper
coercion_mechanisms:
  - numeric_brazilian_boleto_invoice_lure
evasion_techniques:
  - mixed_case_extension_dot_lNk_evasion
  - sw_showminnoactive_7_cmd_launcher
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Grandoreiro与Mekotio与Coyote与Mispadu拉美欧网银锁屏遮罩与二维码挖洞木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_Guildma_2026MixedCaseLnk_112d8708（2026-11-05 拉美银行木马Guildma混排大小写后缀.lNk快捷方式：最小化cmd触发网银覆盖载荷）

> **一句话画像**：2026-11-05 捕获的拉美大型桌面银行覆盖木马 `Guildma` 实样（`0385072566765651364.lNk`，1.4 KB）：文件名刻意采用大小写混排 **`.lNk`** 规避区分大小写的粗糙邮件过滤规则，仿巴西电子票据编号诱导财务双击后以 `ShowCommand=7` 无窗启动二阶段网银劫持模块。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/LNK` / `Guildma-Banker` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `0385072566765651364.lNk` / `2026-11-05` / `1,400` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=cmd.exe` / `padding=0` |
| 本地 LNK 实体路径 | [112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/112d870878ff5037/112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\112d870878ff5037\112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\112d870878ff503724c46bc8fe46bae27defcf70ae0a9dcf47cfd083eaea497b.zip`) |
| 挂载主事件档案 | [[[事件] Grandoreiro与Mekotio与Coyote与Mispadu拉美欧网银锁屏遮罩与二维码挖洞木马]] |

## 2. 实际攻击手法与静态逆向实证

- **混排扩展名 `.lNk` + 拉美桌面网银覆盖谱系实证**：补齐 Windows 端拉美桌面银行覆盖木马的真实 LNK 入口样本。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_latam_banking_dropper`
  - 诱导/胁迫机制：`numeric_brazilian_boleto_invoice_lure`
  - 规避与对抗特征：`mixed_case_extension_dot_lNk_evasion, sw_showminnoactive_7_cmd_launcher`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
