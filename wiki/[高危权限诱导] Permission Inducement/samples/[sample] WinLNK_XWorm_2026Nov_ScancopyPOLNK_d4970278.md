---
title: "[sample] WinLNK_XWorm_2026Nov_ScancopyPOLNK_d4970278（2026-11-11 XWorm假扫描件采购单OrderPO_LG7658.lnk：描述伪装Scancopy_pdf+最小化cmd/certutil）"
category: 高危权限诱导
platform: Windows/LNK
family: XWorm
sha256: d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d497027812a58777\d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.zip"
source_pool: MalwareBazaar_Live
attack_surface:
  - windows_lnk_fake_pdf_scan_dropper
  - windows_lolbin_cmd_certutil
coercion_mechanisms:
  - b2b_order_po_and_scancopy_pdf_description_lure
evasion_techniques:
  - shelllink_comment_scancopy_pdf_spoofing
  - sw_showminnoactive_7_cmd_certutil
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] XWorm伪装字体Lua加载器与TA584多语种商务钓鱼远控链.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] WinLNK_XWorm_2026Nov_ScancopyPOLNK_d4970278（2026-11-11 XWorm假扫描件采购单OrderPO_LG7658.lnk：描述伪装Scancopy_pdf+最小化cmd/certutil）

> **一句话画像**：2026-11-11 捕获的 `XWorm` 商业采购单快捷方式 `OrderPO_LG7658.lnk`（2.5 KB）：在 ShellLink 注释字段刻意填入 `Scancopy16245847856352_pdf Document` 强化鼠标悬停时的扫描件可信度，图标伪装为 `shell32.dll`，双击即以 `ShowCommand=7` 静默借 `cmd + certutil` 部署远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/LNK` / `XWorm` |
| 样本来源池 | `MalwareBazaar_Live`（实样与归档均已永久落盘） |
| 原始文件名 / 首次捕获 / 体积 | `OrderPO_LG7658.lnk` / `2026-11-11` / `2,504` 字节 |
| ShellLink 结构特征 | `ShowCommand=7` (`7=SW_SHOWMINNOACTIVE`) / `LOLBins=cmd.exe, certutil` / `padding=0` |
| 本地 LNK 实体路径 | [d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d497027812a58777/d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d497027812a58777\d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.lnk`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d497027812a5877711b678936be2c99585cda5640688199314ecb87712598915.zip`) |
| 挂载主事件档案 | [[[事件] XWorm伪装字体Lua加载器与TA584多语种商务钓鱼远控链]] |

## 2. 实际攻击手法与静态逆向实证

- **ShellLink 悬停注释（Description）社工伪装实证**：连文件属性悬浮提示文本均精细构造为扫描 PDF，体现现代企业鱼叉 LNK 的细节拟真度。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_lnk_fake_pdf_scan_dropper, windows_lolbin_cmd_certutil`
  - 诱导/胁迫机制：`b2b_order_po_and_scancopy_pdf_description_lure`
  - 规避与对抗特征：`shelllink_comment_scancopy_pdf_spoofing, sw_showminnoactive_7_cmd_certutil`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
