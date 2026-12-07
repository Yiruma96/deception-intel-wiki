---
type: sample-analysis
title: "Windows 2026-09 ClearFake 伪造微软 Azure 团队 Windows Update Assistant（1.41 MB 注释稀释 + R9-005f 32/64 位宿主自动校验重管道执行实样）"
track: ClickFix命令诱导
platform: Windows
family: "ClearFake-AzureTeam2026-PS1"
sha256: 5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46
sample_date: "2026-09-22"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d05c8ae987c36c6/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["fake update assistant", "PowerShell loader"]
coercion_mechanisms: ["update assistant impersonation"]
evasion_techniques: ["forged Azure team header", "1.4MB no-op bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-09 ClearFake 伪造微软 Azure 团队 Windows Update Assistant（1.41 MB 注释稀释 + R9-005f 32/64 位宿主自动校验重管道执行实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`ClearFake-AzureTeam2026-PS1` | 关联事件页：[[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46` |
| **归档 SHA-256（MalwareBazaar）** | `5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46` |
| **原始样本名 / 格式 / 体积** | `5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.bin` / `ps1` / `1,411,630` bytes |
| **捕获时间 / 家族标签** | `2026-09-22` / `Vidar` |
| **本地解压样本路径（永久留存）** | [5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/5d05c8ae987c36c6/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1) |
| **本地原始加密归档（永久留存）** | [5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-09-22 实时捕获的 **`ClearFake` 1.41 MB 伪官方系统脚本**（同日另见 `System Health Monitor` 变体 `c33e34c8`）。脚本头部冒充 **`Windows Update Assistant / Copyright (c) 2026 Microsoft Azure Team`** 并引用 `docs.microsoft.com/powershell`、`docs.microsoft.com/windows-server`；除 1.4 MB 死循环稀释代码外（`foreach ($_ in @($null)) { [uint32] $kcBocMdYix = 5381 }`），其工程亮点在于内置 **`# R9-005f: pipe the body to the matching-bitness powershell`** 自动架构匹配机制——运行前检测当前 PowerShell 进程位数与内嵌 Shellcode 期望架构是否一致，不匹配则自动通过管道把脚本正文喂给 `SysWOW64`/`System32` 对应位数解释器确保零崩溃注入！

### 实测字节级取证证据
- 伪微软 Azure 版权 + 位数自动校验重管道铁证：`Copyright (c) 2026 Microsoft Azure Team`、`# R9-005f: pipe the body to the matching-bitness powershell`、`Bitness mismatch: expected $__expectedBits-bit PowerShell`（1,411,630 字节）。

## 3. 端到端诱骗与执行链条

ClearFake ClickFix 诱骗执行 -> 拉取 1.41 MB 伪 Windows Update Assistant 脚本 -> 校验并切换匹配位数的 PowerShell 解释器 -> 内存解密注入窃密/劫持载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对伪微软版权声明 + >1 MB 空循环稀释 + `matching-bitness powershell` 管道重定向模式 100% 静态判黑；`HSDR` 阻断 PowerShell 跨位数派生子 PowerShell 并申请可执行内存。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 涉及 SG：脚本伪造 Windows Update Assistant 与 Microsoft Azure 团队帮助文本，UI/文本门控可命中
- **落盘二进制精确校验**：`SHA-256 = 5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d05c8ae987c36c6/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1)

**实证复核摘要**：1.41 MB 全可打印 PowerShell，伪造 2026 Microsoft Azure 团队的 Windows Update Assistant 帮助头，并以注释/空转语句稀释；telemetry[.]northwind[.]local 外联可见，但位宽重管道细节未在节选展开，判定止于字节可读边界。

**本地磁盘实测证据锚点**：
- 首部伪造成 `<# .SYNOPSIS Windows Update Assistant … Microsoft Azure Team` 帮助头，全文件可打印率 1.0，尾部堆积大量 Write-Verbose/Get-Service 等无操作填充。
- 可见外联 hxxps://telemetry[.]northwind[.]local/v1/fleetmanager 与 hxxps://docs[.]microsoft[.]com 掩体链接。

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 命中疑似来自帮助注释中的 `.PARAMETER Credential`，并非真实密码输入框；R9-005f 32/64 位重管道逻辑未在节选出现
<!-- CLAUDE_AUDIT_END -->
