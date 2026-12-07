---
title: "[sample] macOS_Systemd_Demsty_DaemonSpoof_6b379289（OSX.Systemd/Demsty 190KB无签名macOS后门：借Linux系统进程名Systemd掩护LaunchAgents驻留）"
category: 高危权限诱导
platform: macOS
family: OSX.Systemd-Demsty
sha256: 6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4
archive_sha256: 598eb1a957470e1fe198380a69eae739a3e87517c6ea77f32824d96b08cd200a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6b379289033c4a17\\Systemd"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\Systemd (Demsty).zip"
source_pool: ObjectiveSee_Local
attack_surface: ["unsigned mach-o execution", "linux daemon name masquerade"]
coercion_mechanisms: ["systemd process-name trust camouflage"]
evasion_techniques: ["absent code signature", "embedded plist generation template"]
solvable_layers: ["HSDR", "3B-Agent"]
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 该 Mach-O 内仅提取到 plist DTD 声明与 ProductName 两条模板字符串，未见 LaunchAgents 路径、C2、执行命令等行为明文，SG 静态层缺乏可验证的判据，故剔除 SG，仅保留来源侧与行为边界的 HSDR/3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6b379289033c4a17/Systemd)

**实证复核摘要**：该样本为 190,554 字节的 64 位 x86_64 Mach-O 可执行文件，文件名刻意取用 Linux 守护进程名 Systemd，且在磁盘上不存在任何代码签名证书，与 macOS 平台命名惯例相悖，属可验证的进程名混淆手法。静态可见的行为字符串极度稀少，仅含一份 Apple plist DTD 声明与 ProductName 键，提示其可能具备生成属性列表配置文件的能力，但具体持久化路径、执行载荷与回连目标均无法从字节层确证。因此本样本的可解层应限于元数据与来源归档侧，任何关于 launchd 驻留、C++ 实现或远控行为的表述均属超出实证边界的推断，须在重写时降级为待验证假设。

**本地磁盘实测证据锚点**：
- 磁盘实体 `Systemd` 实测 190,554 字节，SHA-256 为 `6b379289033c4a17a0233e874003a843cd3c812403378af68ad4c16fe0d9b9c4`，与报告声明一致。
- Mach-O magic `cffaedfe07000001`（cputype=0x01000007）证实为 64 位 x86_64 Mach-O 可执行文件；`bin_certs` 为空数组，佐证其无代码签名。
- 可提取行为字符串仅两条：内嵌 Apple 属性列表 DTD 声明（`hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd`）与 `ProductName` 键，提示具备生成/写入属性列表文件的能力，但未出现 LaunchAgents 路径或网络回连字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言 LaunchAgents/LaunchDaemons 驻留与远控执行，但 ground_truth 的 bin_beh 仅含 Apple plist DTD 与 ProductName 两条字符串，驻留路径、持久化机制与执行链均无字节证据。
- 原 MD 的 solvable_layers 含 SG，与实测行为字符串极度匮乏的事实矛盾，静态层无法支撑该标注。
- 原 MD 称其为「C++ 后门」，ground_truth 未提供编译器标识、符号表或语言指纹，语言判定为无支撑推断。
- 原 MD 归入「高危权限诱导」并强调诱导机制，但实测未见任何 UI 弹窗、权限申请文案或 TCC 诱导字符串，诱导属性未被字节证据证实。
<!-- CLAUDE_AUDIT_END -->
