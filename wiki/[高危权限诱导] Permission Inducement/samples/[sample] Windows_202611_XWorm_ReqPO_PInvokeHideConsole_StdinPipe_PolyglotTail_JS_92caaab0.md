---
type: sample-analysis
title: "Windows 2026-11 XWorm 采购需求单 030 REQ 23ED UHDPO.js（十进制 C# P/Invoke 剥离任务栏+FreeConsole + StandardInput 管道注入 + 自读尾部 XOR 多态实样）"
track: "高危权限诱导"
platform: "Windows"
family: "XWorm-StdinPipe-Polyglot-JS"
sha256: "92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795"
sample_date: "2026-11-30"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92caaab07b292966/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/92caaab07b2929666becab1cc585c7872e17eae08f95ae2862f2c622a0854795.zip"
parent_page: "[事件] AsyncRAT滥用TryCloudflare临时隧道与假税务发票远控窃密.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Windows-PowerShell-StdinPipe-Evasion"]
coercion_mechanisms: ["b2b-purchase-requisition-po-lure"]
evasion_techniques: ["decimal-char-array-csharp-freeconsole-stealth", "powershell-stdin-pipe-cli-evasion", "self-read-exit-b-polyglot-xor-tail"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
