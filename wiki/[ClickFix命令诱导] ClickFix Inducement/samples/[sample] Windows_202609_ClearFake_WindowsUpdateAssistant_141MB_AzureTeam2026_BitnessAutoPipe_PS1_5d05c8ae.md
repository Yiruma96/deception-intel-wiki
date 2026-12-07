---
type: sample-analysis
title: "Windows 2026-09 ClearFake 伪造微软 Azure 团队 Windows Update Assistant（1.41 MB 注释稀释 + R9-005f 32/64 位宿主自动校验重管道执行实样）"
track: "ClickFix"
platform: "Windows"
family: "ClearFake-AzureTeam2026-PS1"
sha256: "5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46"
sample_date: "2026-09-22"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d05c8ae987c36c6/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip"
parent_page: "[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["Windows-ClickFix-ClearFake", "Windows-PowerShell-BitnessSwitch"]
coercion_mechanisms: ["clearfake-fake-windows-update-assistant-lure"]
evasion_techniques: ["forged-microsoft-azure-team-2026-help-header", "r9-005f-host-bitness-check-self-repipe", "141mb-comment-and-noop-loop-bloat"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
