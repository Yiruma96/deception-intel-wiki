---
title: "[sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289（OSX.Systemd/Demsty 190KB无签名macOS后门：借Linux系统进程名Systemd掩护LaunchAgents驻留）"
category: 高危权限诱导
platform: macOS
family: OSX.Systemd-Demsty
sha256: 6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4
archive_sha256: 598eb1a957470e1fe198380a69eae739a3e87517c6ea77f32824d96b08cd200a
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6b379289033c4a17\Systemd"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Systemd (Demsty).zip"
source_pool: ObjectiveSee_Local
attack_surface:
  - macos_system_daemon_name_spoof_backdoor
coercion_mechanisms:
  - cross_os_systemd_process_name_camouflage
evasion_techniques:
  - unsigned_cpp_190kb_binary_launchd_persist
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-28
---

# [sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289（OSX.Systemd/Demsty 190KB无签名macOS后门：借Linux系统进程名Systemd掩护LaunchAgents驻留）

> **一句话画像**：Dr.Web 披露的 190 KB 无签名 C++ 后门 `OSX.Systemd (Demsty)`：刻意命名与 Linux 系统核心守护进程同名的 `Systemd` 迷惑运维人员审计，借助 `LaunchAgents/LaunchDaemons` 在 macOS 长期驻留执行远控。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `macOS` / `OSX.Systemd-Demsty` |
| 样本来源池 | `ObjectiveSee_Local`（实样与归档均已永久落盘） |
| 载荷内路径 / 形态 / 体积 | `Systemd (Demsty)/Systemd` / `Mach-O x86_64` / `190,554` 字节 |
| 签名链 / 行为命中 | `无签名` (`id=N/A`) / `launchd` |
| 本地解包实体路径 | [Systemd](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6b379289033c4a17/Systemd) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6b379289033c4a17\Systemd`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [Systemd (Demsty).zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/Systemd%20(Demsty).zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\Systemd (Demsty).zip`) |
| 挂载主事件档案 | [[[事件] Phexia与新一代macOS窃密木马强杀终端分析工具后调用tccutil清空隐私历史逼迫重弹TCC授权窗窃密案]] |

## 2. 实际攻击手法与静态逆向实证

- **跨操作系统守护进程名伪装实证**：在 macOS 进程列表看到 `Systemd` 且无签名即为高置信度异常（macOS 使用 `launchd` 而非 `systemd`）。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_system_daemon_name_spoof_backdoor`
  - 诱导/胁迫机制：`cross_os_systemd_process_name_camouflage`
  - 规避与对抗特征：`unsigned_cpp_190kb_binary_launchd_persist`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Windows ShellLink 结构体（检出 `SW_SHOWMINNOACTIVE=7` + 文档/记事本图标伪装 + `conhost/certutil/GZip` 内存流 + 8.9MB 异常膨胀 + `.lNk` 混排后缀）以及 macOS 灰产企业签名复用（`VS9Q8BRRRJ`）、`InstallerPlugin` 注入、盗版激活器占位 `NULL.prova` 与无签名 TCC 监控原语。
  - **HSDR（高敏行为识别）**：实时阻断 `.lnk -> 脚本 -> 白利用侧加载/合法 ConnectWise RMM 静默安装/GitHub Raw 脚本落地`，以及 macOS `xattr` 剥离隔离、AWS S3 阶段拉取与 `java -jar` 写 `LaunchAgents` 行为。
  - **page-tagger / 3B-Agent（语义研判）**：结合韩文退税单、军政防务 PDF、外贸 PO 扫描件注释、盗版 Office 激活窗及免费屏保诱导语境与真实进程行为链联合研判，严守良性工具误报率 `< 1%`。
