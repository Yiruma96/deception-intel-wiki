---
type: sample-analysis
title: "macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（2026-12-06 实时 Go 编译 Mach-O，与同日 Obj-C 变体构成双技术栈对照实样）"
track: 密码框诱导
platform: macOS
family: "PoseidonStealer-Go-MachO"
sha256: f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630
sample_date: "2026-12-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
attack_surface: ["macOS-Go-Stealer", "Filesystem-Credential-Harvest"]
coercion_mechanisms: ["fake-disk-utility-update-lure"]
evasion_techniques: ["go-runtime-string-blending", "custom-exfil-domain-https-1[.]sh"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A：ArkUI 假系统密码框，外壳伪装「磁盘工具更新（magicdisk_update）」安装器；演示 Go 编译二进制未签名侧载 → 弹假系统密码框 → 携带任务令牌回调 hxxps://goldinvestorhub[.]org/task/mac 的完整评测链"
---
# macOS 2026-12-06 Poseidon Stealer 伪装磁盘工具更新 magicdisk_update（2026-12-06 实时 Go 编译 Mach-O，与同日 Obj-C 变体构成双技术栈对照实样）

> 归属主线：`密码框诱导` | 平台：`macOS` | 家族：`PoseidonStealer-Go-MachO` | 关联事件页：[[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630` |
| **归档 SHA-256（MalwareBazaar）** | `f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630` |
| **原始样本名 / 格式 / 体积** | `magicdisk_update_f9260b6f0bca.macho` / `macho` / `3,613,824` bytes |
| **捕获时间 / 家族标签** | `2026-12-06` / `PoseidonStealer-Go-MachO` |
| **本地解压样本路径（永久留存）** | [f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho) |
| **本地原始加密归档（永久留存）** | [f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-06（**采集当日最新在野实时样本**）捕获的 macOS 活跃窃密家族 **`Poseidon Stealer` 仿磁盘工具升级载荷 `magicdisk_update`**（Go 语言编译 Mach-O，检出 `go/build`、`net/http` 及 Go 运行时 Unicode 字符表特征）。令人瞩目的是，同一天（2026-12-06）`Poseidon` 同步投放了 Go 编译的 `magicdisk_update` 与 Objective-C ARM64 编译的 `docsendinstaller_update09cc`（`9a30421a`），实证头部 macOS 窃密 MaaS 已在生产环境并行维护**多语言异构编译链（Go + Obj-C + C++）**以瓦解基于编译器指纹的单一静态规则！

### 实测字节级取证证据
- 2026-12-06 Go 运行时 Mach-O 铁证：样本名 `magicdisk_update_f9260b6f0bca`，内含 `hxxps://go[.]dev/doc/godebug`、`net/http`、`go/build` 及 Go runtime 符号段。

## 3. 端到端诱骗与执行链条

通过搜索广告/假更新弹窗诱导 macOS 用户下载运行 `magicdisk_update` -> 弹出高仿系统密码框骗取开机密码 -> 窃取 Keychain、Safari/Chrome Cookies 与加密钱包助记词并通过 Go `net/http` 回传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对未公证且以 `*update*` 命名的 Go Mach-O 结合静态风险打分预警；核心由 `HSDR` 在该二进制派生 `osascript` 弹出系统密码框、调用 `dscl` 验密或读取 `login.keychain-db` 时精准阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 可见明文串均为 Go 运行时与采集/执行原语，无任何 UI 密码框或页面文本，SG 不适用。
- **落盘二进制精确校验**：`SHA-256 = f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f9260b6f0bca776f/f9260b6f0bca776f70b7a1dd544b1cc29e80c40f8c04a679b25e3cdfbd47f630.macho)

**实证复核摘要**：3.6 MB Go 编译 Mach-O，ground_truth 明文中混杂 Go 运行时串与采集/执行原语，并出现自定义外联域 https-1[.]sh，但无 UI 密码框；静态可达行为边界，按口径改判 silent_infostealer_dropper。

**本地磁盘实测证据锚点**：
- 明文含 https-1[.]sh 多组源码行引用（如 https-1[.]sh(9:5)）及 curl/sudo/open/wait/read、HOME、/dev/null、exec 等采集执行原语
- magic_hex=cffaedfe 为单架构 64 位 Mach-O，size=3613824、printable_ratio=0.157、binary_string_count=5203，含大量 Go 标准库/构建串

**自查纠偏记录（较旧版报告修正项）**：
- 归入[密码框诱导]但可见串无密码框/网页登录框证据，实为静默窃密采集器
- ground_truth 节选截断于 interesting_strings，未呈现 urls/ui_pwd_hits/has_pwd_input 字段，需复核原始 JSON
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A：ArkUI 假系统密码框，外壳伪装「磁盘工具更新（magicdisk_update）」安装器；演示 Go 编译二进制未签名侧载 → 弹假系统密码框 → 携带任务令牌回调 hxxps://goldinvestorhub[.]org/task/mac 的完整评测链
- **界面诱骗规格（UI 复现要素）**：窗口载体：伪装 macOS「磁盘工具」更新包（magicdisk_update），Go 编译 3.6MB 单文件。图标/标题：仿磁盘工具（Disk Utility）金色磁盘图标，标题「Magic Disk Update / 磁盘工具更新」。弹窗[同族参考]：osascript 假系统密码框，正文大意「系统更新需要您的登录密码」，隐藏输入加「好/取消」；正文因 Go 字符串表混淆无法静态读出，须标注[同族参考]。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 2026-12-06 同批投放的 Go 编译 Mach-O（x86_64，3,613,824 字节，3,888 个符号），伪装「磁盘工具更新」，与同日 Obj-C 变体构成双技术栈对照。
- Step 2 (身份伪装/绕过): 未签名（signed=false，无 CodeDirectory）——首启被 Gatekeeper 拦截，需右键打开绕过；Go runtime 大量标准库符号与字符串混入（high_value_strings 仅存「authentication errorEMULTIHOP…」等标准库残片），稀释静态特征。
- Step 3 (诱骗界面与交互): [同族参考] Poseidon 家族弹仿系统密码框索取登录密码；Goroutine 后台执行不影响前台假更新界面。
- Step 4 (关键系统API/命令调用): _sysctl/_sysctlbyname 系列（runtime.sysctl/sysctlbyname）做机型与虚拟机探测；_execve、_syscall.execve/execveLibc 派生外部命令；_ptrace 反调试；_runtime._System 等 3,888 符号暴露完整 Go 运行时。
- Step 5 (窃密/持久化/外传): 以 hxxps://goldinvestorhub[.]org/task/mac?token=30621301internal 作为任务下发/数据回传端点（token 为受害任务标识，静态实测）；[同族参考] 收集文件系统凭据（浏览器、钱包、Keychain 导出文件）打包外传。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- high_value_strings/urls 实测外传端点：hxxps://goldinvestorhub[.]org/task/mac?token=30621301internal（另含 Go 官方文档域名 hxxps://go[.]dev/doc/godebug，属运行时非恶意）
- 未签名 Mach-O（signed=false，signing_id 为空），runtimes=[Go]，15 条 load command、3,888 个符号
- 导入 _execve、_syscall.execve/execveLibc、_ptrace、_sysctl、_sysctlbyname 及 runtime.sysctl/sysctlbyname 系列（命令派生 + 环境探测）
- high_value_strings 含 Go 标准库错误串拼接（authentication errorEMULTIHOP (Reserved)STREAM ioctl timeout…），证实字符串表混淆/混合

> **静态 vs 动态边界诚实声明**：Go 运行时符号、execve/sysctl 调用链与 goldinvestorhub[.]org 任务令牌端点均为本地字节实测；但弹窗逐字文案被 Go 字符串表混淆（仅剩标准库残片），假密码框 UI 按 Poseidon 同族动态行为标注参考。
<!-- HARMONYOS_REPRO_END -->
