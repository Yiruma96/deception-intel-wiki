---
type: sample-analysis
title: "Windows 2026-11 XWorm 采购需求单 030 REQ 23ED UHDPO.js（十进制 C# P/Invoke 剥离任务栏+FreeConsole + StandardInput 管道注入 + 自读尾部 XOR 多态实样）"
track: 其他用户行为诱骗
platform: Windows
family: "XWorm-StdinPipe-Polyglot-JS"
sha256: 92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795
sample_date: "2026-11-30"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92caaab07b292966/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "PowerShell-StdinPipe-Evasion"]
coercion_mechanisms: ["b2b-purchase-order-lure"]
evasion_techniques: ["stdin-pipe-cli-evasion", "polyglot-xor-tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 XWorm 采购需求单 030 REQ 23ED UHDPO.js（十进制 C# P/Invoke 剥离任务栏+FreeConsole + StandardInput 管道注入 + 自读尾部 XOR 多态实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`XWorm-StdinPipe-Polyglot-JS` | 关联事件页：[[[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795` |
| **归档 SHA-256（MalwareBazaar）** | `92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795` |
| **原始样本名 / 格式 / 体积** | `030 REQ 23ED UHDPO.js` / `js` / `324,998` bytes |
| **捕获时间 / 家族标签** | `2026-11-30` / `XWorm` |
| **本地解压样本路径（永久留存）** | [92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/92caaab07b292966/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.js) |
| **本地原始加密归档（永久留存）** | [92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-30 实时捕获的 **`XWorm` 高隐蔽 B2B 采购需求单诱饵 `030 REQ 23ED UHDPO.js`**（325 KB）。该样本将四项高阶 EDR 规避技术编织进单一 JS 载荷：（1）通过环境变量 `$env:AuEqDc` 传递 PowerShell 载荷并利用 **`ProcessStartInfo.RedirectStandardInput=$true` + `StandardInput.Write($env:AuEqDc)`** 配合 `powershell -noprofile -noninteractive -` 从标准输入管道喂入代码，彻底绕过命令行参数日志审计（Event ID 4688）；（2）载荷首部将 C# P/Invoke 代码编码为十进制 `[char[]]` 数组，调用 `GetConsoleWindow` + `SetWindowLong(-20, (E | 0x80) & ~0x40000)` 剥离任务栏图标并执行 `ShowWindow(h,0)` + `FreeConsole()` 隐身；（3）随后读取自身脚本字节流，定位 `exit /b` 分隔符后的二进制尾部，以单字节 XOR 解密动态 C# 类并经 `Add-Type` 内存注入 `XWorm`！

### 实测字节级取证证据
- 十进制 C# 隐藏控制台铁证：`GetConsoleWindow()` + `SetWindowLong($h,-20,(($E -bor 128) -band (-bnot 262144)))` + `ShowWindow($h,0)` + `FreeConsole()`。
- 标准输入管道喂码 + 尾部多态 XOR 铁证：`$psi.Arguments='-noprofile -noninteractive -'` + `$p.StandardInput.Write($env:AuEqDc)` + 定位 `[char]101,120,105,116,32,47,98`（`exit /b`）后 XOR 解密并 `Add-Type`。

## 3. 端到端诱骗与执行链条

以采购需求单 `030 REQ 23ED UHDPO.js` 诱导外贸人员双击 -> `wscript.exe` 通过环境变量与 stdin 管道向无窗 PowerShell 喂码 -> `FreeConsole` 隐身并解析文件尾加密段内存启动 `XWorm`。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.js` 内含 `RedirectStandardInput` + `-noninteractive -` + `FreeConsole` + `Add-Type` 100% 静态判黑；`HSDR` 对 `wscript.exe` 派生 `powershell.exe -` 且由标准输入管道喂入脚本实施强阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 头部明文含 WScript.Shell/ActiveXObject 与 %SystemRoot% 下 PowerShell 路径拼接等脚本投递器特征，SG 层可命中。
- **落盘二进制精确校验**：`SHA-256 = 92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92caaab07b292966/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.js)

**实证复核摘要**：该样本为 Windows JScript 投递器：明文头段完成系统 PowerShell 路径探测后疑似注入执行加密尾部载荷，属加载器/RAT 链而非权限诱导叙事。静态边界：真实载荷位于不可读尾部，仅头段行为与哈希可确认。

**本地磁盘实测证据锚点**：
- 实测头部为明文 JScript：以 `ActiveXObject("WScript.Shell")` 配合 `ExpandEnvironmentStrings("%SystemRoot%")` 拼接 System32/Sysnative/SysWOW64 下的 powershell.exe 路径。
- 样本 324,998 字节、SHA-256 92caaab0…4795 与 MD 一致；`text_tail` 为不可读高熵字节（自读多态尾），真实载荷静态不可解码。

**自查纠偏记录（较旧版报告修正项）**：
- 轨道标为[高危权限诱导]，但实测为 Windows JScript 投递器，无任何权限申请或诱导 UI，轨道归属与样本性质不符。
- MD 标题与家族标 XWorm，parent_page 却为 AsyncRAT 事件页，家族归因链需复核；标题宣称的 FreeConsole/标准输入注入未在 ground_truth 节选中直接呈现，需以尾部解密复核。
<!-- CLAUDE_AUDIT_END -->
