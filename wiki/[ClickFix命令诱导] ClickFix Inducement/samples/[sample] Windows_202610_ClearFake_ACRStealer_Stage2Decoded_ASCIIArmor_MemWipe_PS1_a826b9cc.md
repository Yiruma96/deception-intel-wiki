---
type: sample-analysis
title: "Windows 2026-10 ClearFake 投递 ACRStealer 无文件壳脚本 stage2_decoded.ps1（370 KB ASCII 编码块内存注入 + Array.Clear 痕迹擦除实样）"
track: ClickFix命令诱导
platform: Windows
family: "ClearFake-ACRStealer-PS1"
sha256: a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f
sample_date: "2026-10-06"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a826b9cc584bd8c9/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["powershell-shellcode-loader", "process-injection"]
coercion_mechanisms: ["silent-no-ui-execution"]
evasion_techniques: ["ascii-armored-shellcode", "array-clear-memory-wipe"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-10 ClearFake 投递 ACRStealer 无文件壳脚本 stage2_decoded.ps1（370 KB ASCII 编码块内存注入 + Array.Clear 痕迹擦除实样）

> 归属主线：`ClickFix` | 平台：`Windows` | 家族：`ClearFake-ACRStealer-PS1` | 关联事件页：[[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f` |
| **归档 SHA-256（MalwareBazaar）** | `a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f` |
| **原始样本名 / 格式 / 体积** | `stage2_decoded.ps1` / `ps1` / `370,708` bytes |
| **捕获时间 / 家族标签** | `2026-10-06` / `ACRStealer` |
| **本地解压样本路径（永久留存）** | [a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a826b9cc584bd8c9/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1) |
| **本地原始加密归档（永久留存）** | [a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-06 捕获的 **ClearFake 投递 `ACRStealer` 同日双链组件之一 `stage2_decoded.ps1`**（370 KB，与同日 `app2.asar` 形成同一波次的多引擎载荷组合）。样本将 360+ KB 恶意载荷编码为非标准 ASCII 可打印字符 Here-String 块（`$dullhead = @"..."@`）躲避标准 Base64 特征扫描；解码后通过动态委托句柄 `$f6/$f7` 实施跨进程/内存注入，执行完毕立刻调用 `$md::FreeHGlobal($sb)`、`$md::FreeHGlobal($qbuf)` 与 **`[Array]::Clear($sc, 0, $sc.Length)`** 清零内存中的 Shellcode 字节数组，专门对抗内存取证与事后 EDR 扫描。

### 实测字节级取证证据
- 非标准 ASCII 编码载荷与内存清零铁证：首部 `$dullhead = @"pixOp!!#MX!)C7Q!..."@`（370,708 字节），尾部显式执行 `$md::FreeHGlobal($sb); [Array]::Clear($sc, 0, $sc.Length)`。

## 3. 端到端诱骗与执行链条

ClearFake 链上合约动态下发假 Turnstile 诱骗粘贴命令 -> 内存中解码运行 `stage2_decoded.ps1` -> 解码 `$dullhead` 注入 `ACRStealer` 并即时 `Array::Clear` 抹除内存痕迹。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 对超长高熵非 Base64 Here-String + `FreeHGlobal` + `Array::Clear` 内存注入模板静态判黑；`HSDR` 在 PowerShell 实施无模块内存执行或跨进程写内存阶段阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — stage2 为编码 shellcode 装载器，无诱骗交互文本、假验证页面或密码框，不含 SG。
- **落盘二进制精确校验**：`SHA-256 = a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a826b9cc584bd8c9/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.ps1)

**实证复核摘要**：该 370KB PS1 是无文件 shellcode 装载器：自定义 ASCII 装甲编码块、动态委托调用与 Array.Clear 清痕；与 ClearFake 投递链相符，但内嵌 shellcode 未解码，且样本不具备 UI 密码框诱导特征。

**本地磁盘实测证据锚点**：
- 370,708 字节脚本以 $ErrorActionPreference='SilentlyContinue' 起始，主体为 @"..."@ 自定义 ASCII 装甲 here-string 编码块。
- 尾部通过动态委托 $f5/$f6/$f7.Invoke 执行内存操作并释放句柄，finally 中以 [Array]::Clear 擦除 shellcode 缓冲区，具有执行后清痕特征。

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 命中 "cvv" 但 has_pwd_input=false，该命中来自编码数据而非真实密码输入 UI，不能据此标密码框诱导。
- 内嵌 shellcode 为自定义 ASCII 装甲，最终注入目标与 ACRStealer 载荷未在节选中直接证实。
<!-- CLAUDE_AUDIT_END -->
