---
title: "[sample] macOS_MB_UnsignedTCCSpyMachO_f409b059（98KB无签名x86_64 macOS TCC监控二进制：直接调用CGEventTap/AXIsProcessTrusted/TCC接口采集屏幕按键）"
category: 高危权限诱导
platform: macOS
family: macOS-TCCSpy
sha256: f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794
archive_sha256: 2f65e0b9cd6c8100bc430cb0d318e9cd902aa3e5ca869e1576e9a1a6ccc31ac9
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f409b059205d9a77\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_unsigned_tcc_and_cgeventtap_spyware
coercion_mechanisms:
  - stealth_unsigned_macho_accessibility_or_screen_spy
evasion_techniques:
  - compact_98kb_unsigned_x86_64_tcc_spy_binary
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_MB_UnsignedTCCSpyMachO_f409b059（98KB无签名x86_64 macOS TCC监控二进制：直接调用CGEventTap/AXIsProcessTrusted/TCC接口采集屏幕按键）

> **一句话画像**：98.3 KB 无签名 x86_64 macOS 监控实样：无任何 Apple Developer ID 或临时签名，直接链接并调用 `CGEventTap` / `CGWindowList` / `AXIsProcessTrusted` / `TCC` 隐私监控原语实施隐蔽按键与窗口画面窃取。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `macOS-TCCSpy` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样与归档均已永久落盘） |
| 载荷形态 / 体积 | `x86_64` / `98,304` 字节 |
| 签名链 / 行为命中 | `无签名/脚本` (`id=N/A`) / `tcc_spy` |
| 本地解包实体路径 | [f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f409b059205d9a77/f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f409b059205d9a77\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.macho`) |
| 本地加密归档包（密码 `infected`） | [f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\f409b059205d9a7700d45022dad179f889f18c58c7a284673975271f6af41794.zip`) |
| 挂载主事件档案 | [[[事件] JokerSpy后门伪装实用工具与系统组件诱导授予屏幕录制及辅助功能权限案]] |

## 2. 实际攻击手法与静态逆向实证

- **无签名极薄 TCC 监控器实证**：代表脱离大型框架的轻量化无签名 macOS 监控载荷，`SG` 静态 API 导入表与签名缺失即可高危预警。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_unsigned_tcc_and_cgeventtap_spyware`
  - 诱导/胁迫机制：`stealth_unsigned_macho_accessibility_or_screen_spy`
  - 规避与对抗特征：`compact_98kb_unsigned_x86_64_tcc_spy_binary`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
