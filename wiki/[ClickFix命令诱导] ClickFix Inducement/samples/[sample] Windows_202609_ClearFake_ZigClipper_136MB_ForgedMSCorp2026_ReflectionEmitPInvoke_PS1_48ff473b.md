---
type: sample-analysis
title: "Windows 2026-09 ClearFake 投递 ZigClipper（首次入库剪贴板劫持家族）1.36 MB .ps1（伪造微软 2026 官方帮助文档 + Reflection.Emit 零盘 P/Invoke 实样）"
track: "ClickFix"
platform: "Windows"
family: "ClearFake-ZigClipper-PS1"
sha256: "48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be"
sample_date: "2026-09-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/48ff473b3f8ec097/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip"
parent_page: "[事件] ClearFake滥用BSC智能合约托管ClickFix假验证盗取24类加密钱包.md"
attack_surface: ["Windows-ClickFix-ClearFake", "Crypto-Clipboard-Hijacker"]
coercion_mechanisms: ["clearfake-fake-verification-clipboard-hijack"]
evasion_techniques: ["forged-microsoft-wmf-2026-comment-help", "136mb-benign-telemetry-bloat", "reflection-emit-definepinvokemethod-diskless-api"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-09 ClearFake 投递 ZigClipper（首次入库剪贴板劫持家族）1.36 MB .ps1（伪造微软 2026 官方帮助文档 + Reflection.Emit 零盘 P/Invoke 实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`ClearFake-ZigClipper-PS1` | 关联事件页：[[[事件] ClearFake滥用BSC智能合约托管ClickFix假验证盗取24类加密钱包]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be` |
| **归档 SHA-256（MalwareBazaar）** | `48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be` |
| **原始样本名 / 格式 / 体积** | `48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.bin` / `ps1` / `1,361,111` bytes |
| **捕获时间 / 家族标签** | `2026-09-23` / `ZigClipper` |
| **本地解压样本路径（永久留存）** | [48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/48ff473b3f8ec097/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.ps1) |
| **本地原始加密归档（永久留存）** | [48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/48ff473b3f8ec097950aab70dd93d51c274591efd786005de73a4c24ac6545be.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-09-23 实时捕获的 **全库首例 `ZigClipper` 加密货币剪贴板劫持器** ClearFake 投递脚本（1.36 MB `.ps1`）。样本不仅在文件头伪造了极度逼真的微软官方 PowerShell 帮助文档（`.SYNOPSIS Deployment Configuration Tool`、`Windows Management Framework`、`Copyright (c) 2026 Microsoft Corporation`、`.LINK https://docs.microsoft.com/powershell`）并通篇掺杂伪装 Office Click-To-Run 与服务查询的 1.3 MB 垃圾代码以稀释静态/LLM 检测注意力，更在核心加载段弃用会触发 `csc.exe` 落盘的 `Add-Type`，改用 **`Reflection.Emit.TypeBuilder.DefinePInvokeMethod` + `PreserveSig`** 实现 100% 零落盘动态声明 Win32 API，加载剪贴板劫持体静默替换受害者复制的加密钱包地址！

### 实测字节级取证证据
- 伪微软 2026 官方帮助头与 1.36 MB 语义稀释：`Copyright (c) 2026 Microsoft Corporation` + 末尾伪装 `Get-Service -Name @('Themes','RemoteRegistry','LanmanWorkstation')` + `# Compiling Office Click-To-Run channel manifest`。
- 零 `csc.exe` 动态反射 P/Invoke 实证：`DefinePInvokeMethod(..., 'Public, Static, PinvokeImpl', ..., CallingConvention::Winapi, CharSet::Unicode)` + `MethodImplAttributes::PreserveSig`。

## 3. 端到端诱骗与执行链条

ClearFake 诱导受害者通过 Win+R 执行 ClickFix 命令 -> 拉取并运行 1.36 MB 伪微软运维脚本 -> 通过 `Reflection.Emit` 无文件调用 Win32 API 注入 `ZigClipper` -> 持续监控并篡改系统剪贴板中的钱包转账地址。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对伪微软版权声明 + >1 MB 超大脚本内嵌 `DefinePInvokeMethod` 直接高危判黑；`HSDR` 监控未签名 PowerShell 使用反射 Emit 动态解析底层内存注入 API 及非前台进程高频读写系统剪贴板。
