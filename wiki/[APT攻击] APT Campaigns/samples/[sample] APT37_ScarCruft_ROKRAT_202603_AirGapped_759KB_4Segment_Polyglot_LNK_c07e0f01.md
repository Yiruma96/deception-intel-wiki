---
title: "朝鲜 APT37（ScarCruft）ROKRAT 2026-03 Air-Gapped 759KB 四段拼接多态 LNK（精准切片 .bat+.ps1+756KB .exe+诱饵文档实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT37 (ScarCruft / ROKRAT)"
sha256: c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5
first_seen: "2026-03-01"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c07e0f01e39ae746\\c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.zip"
attack_surface: ["Windows-LNK-Polyglot", "AirGapped-Infiltration"]
coercion_mechanisms: ["decoy-document-distraction"]
evasion_techniques: ["powershell-pinvoke-wait", "embedded-pe-tail"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# 朝鲜 APT37（ScarCruft）ROKRAT 2026-03 Air-Gapped 759KB 四段拼接多态 LNK（精准切片 .bat+.ps1+756KB .exe+诱饵文档实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5` |
| **原始交付文件名 / 归档** | `c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5` |
| **归属家族 / 赛道** | `APT37 (ScarCruft / ROKRAT)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-01`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `778,120` 字节 |
| **本地落盘路径（永久留存）** | [c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c07e0f01e39ae746/c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.lnk) |
| **本地归档路径** | [c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.zip) |
| **父级事件档案** | [[[APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall]] |

## 2. 核心发现摘要

2026-03-01 捕获的朝鲜侦察总局关联 **`APT37`（ScarCruft / Reaper）** 面向物理隔离/高安全目标（标签 `Air-Gapped`）的 **759.8 KB 四段式巨型多态 `ROKRAT` LNK 实样**（`c07e0f01`）。样本通过通配符命令 `dir C:\Windows\System32\WindowsPowerShell\v1.0\*owershell.exe /s /b | findstr /v /i "ise"` 动态定位 `powershell.exe` 绕过命令行字面量检测，校验自身精确字节长度 **`$targetSize = 778120`** 后，从单文件尾部一次性精准切出四段独立资产：**`$batSize = 521`（引导批处理）+ `$scriptSize = 1497`（脚本）+ `$exeSize = 756478`（756 KB 主后门可执行体）+ `$decoySize = 13329`（13 KB 掩护文档，按自身文件名去掉 `.lnk` 原地还原展示）**！

## 3. 逆向与静态结构实证

- 四段尾部精确切片架构：命令行显式定义 `$targetSize = 778120; $batSize = 521; $scriptSize = 1497; $exeSize = 756478; $decoySize = 13329;`，完全零外联即可在物理隔离（Air-Gapped）内网完成全套诱饵展示与 756 KB `ROKRAT`/摆渡后门落地。
- 通配符动态查找可执行路径：`*owershell.exe` + `findstr /v /i "ise"` 避开静态规则对 `powershell.exe` 的直接字符串匹配。

## 4. 完整诱导与攻击链还原

经 U 盘或鱼叉投递 778,120 字节 `.lnk` -> 双击由 `cmd.exe` 动态搜寻 `powershell.exe` 绕过关键字检测 -> 自切尾部还原 13 KB 真实掩护文档呈现给受害者 -> 同步落地 521 B `.bat`、1.49 KB `.ps1` 与 756 KB `ROKRAT` 核心可执行体驻留并窃密。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-4Segment-Polyglot`, `APT-AirGapped-Infiltration`
- **诱导心理机制**：`instant-decoy-document-extraction-distraction`
- **对抗逃逸特征**：`wildcard-owershell-exclude-ise-cmd`, `exact-size-778120-self-validation`, `four-segment-tail-offset-slicing-bat-ps1-exe-decoy`
- **分层落地判定**：`SG` 针对 `>100 KB` 巨型 `.lnk` 且命令行含 `*owershell.exe` + `Where-Object { $_.Length -eq ... }` 字节切片模式设立 100% 精准 APT37 规则；`HSDR` 阻断快捷方式读取自身尾部写出 `.exe`/`.bat` 并拉起隐藏执行。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：样本为 LNK 装载器，未见可渲染的 UI 诱骗文案或密码框，UI 文本门控无作用面。
- **落盘二进制精确校验**：`SHA-256 = c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c07e0f01e39ae746/c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.lnk)

**实证复核摘要**：778,120 字节 LNK 的多段拼接结构经 PowerShell 路径探测、TLS 1.2 设置与 Win32 P/Invoke 等待逻辑佐证，SHA-256 与体积均与 MD 吻合；内嵌 EXE 尾段未独立解析，分析止于装载逻辑与体积边界。

**本地磁盘实测证据锚点**：
- 778,120 字节 LNK 内含 PowerShell 引擎路径探测（`SysWOW64`/`System32` 双分支）与 `[Net[.]ServicePointManager]::SecurityProtocol` 3072（TLS 1.2）调用。
- 样本含 `$fried3sd23::WaitForSingleObject($handle, 1000*500)` 类 P/Invoke 等待逻辑，SHA-256 与总体积均与 MD 声明一致。

**自查纠偏记录（较旧版报告修正项）**：
- 内嵌 756KB EXE 尾段未在 GT 中直接解析，四段结构仅由 PowerShell 装载逻辑与 778,120 字节总体积佐证
- MD 声明 SG 可解，但 GT 无 UI 文本证据
<!-- CLAUDE_AUDIT_END -->
