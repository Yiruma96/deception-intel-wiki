---
type: sample-analysis
title: "Windows 2026-12 GuLoader 意大利语第四季度预算诱饵 Budgetperlultimotrimestredellanno.js（丹麦语字典变量 + WScript.Sleep 反沙箱 + eval 实样）"
track: "高危权限诱导"
platform: "Windows"
family: "GuLoader-DanishObf-JS"
sha256: "1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f"
sample_date: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1d58e0f729da9755/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Windows-Shellcode-Loader"]
coercion_mechanisms: ["italian-q4-annual-budget-finance-lure"]
evasion_techniques: ["danish-dictionary-identifier-polymorphism", "wscript-sleep-loop-sandbox-delay", "fromcharcode-eval-stage2"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 GuLoader 意大利语第四季度预算诱饵 Budgetperlultimotrimestredellanno.js（丹麦语字典变量 + WScript.Sleep 反沙箱 + eval 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`GuLoader-DanishObf-JS` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f` |
| **归档 SHA-256（MalwareBazaar）** | `1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f` |
| **原始样本名 / 格式 / 体积** | `Budgetperlultimotrimestredellanno..pdf.js` / `js` / `251,087` bytes |
| **捕获时间 / 家族标签** | `2026-12-03` / `GuLoader` |
| **本地解压样本路径（永久留存）** | [1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1d58e0f729da9755/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.js) |
| **本地原始加密归档（永久留存）** | [1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1d58e0f729da9755a6cdfb0a3aee3eb0c7ee816afcae0ff16d2ba5dc49a3d71f.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-03 实时捕获的高频 Shellcode 加载器 **`GuLoader`（CloudEyE）** 年末财务鱼叉实样 **`Budgetperlultimotrimestredellanno.js`**（251 KB，意语“本年度最后季度预算”，同日并见数字伪 PDF 孪生变种 `233517945_4635442453pdf.js`）。脚本保持 `GuLoader` 2026 标识性风格：以丹麦语长复合词随机命名全部数组与函数（`begyndelsestidspunktets`、`Inddataoperationen`、`kvadreringers`、`evalueringstids`），通过散落全篇的 `WScript.Sleep(152)` 累加延迟消磨沙箱运行配额，并经 `String.fromCharCode` 拼接至 `eval(Thebes)` 触发加密 Shellcode 下载与反调试加载。

### 实测字节级取证证据
- 丹麦词典变量 + 睡眠延迟 + `eval` 铁证：`var begyndelsestidspunktets = ['Destructing','Favorably','Choplogical','Inddataoperationen']`、`WScript.Sleep(152)`、`Understes += String.fromCharCode(kvadreringers)`、`eval(Thebes)`。

## 3. 端到端诱骗与执行链条

年末向欧洲企业财务投递意大利语季度预算附件 -> 诱骗双击 `.js` -> `wscript.exe` 经多次 `WScript.Sleep` 与字符拼接调用 `eval()` -> 拉取并无文件加载 `GuLoader` Shellcode 投递 AgentTesla/Remcos/FormBook。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对财务单据命名 `.js` 出现高密度外语词典垃圾文本 + `WScript.Sleep` + `String.fromCharCode` + `eval` 直接判黑；`HSDR` 拦截 `wscript.exe` 派生 PowerShell 下载 NSIS/加密载荷。
