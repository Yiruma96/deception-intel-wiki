---
title: "Windows 2026-12 HijackLoader（首次入库家族）延时沙箱规避脚本 script.ps1（Start-Sleep 20 + ProcessStartInfo 无窗派生实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "HijackLoader-PS1"
sha256: "714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402"
first_seen: "2026-12-06"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\714dfa736549c813\714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-PowerShell-ModularLoader", "Windows-Sandbox-Delay-Evasion"]
coercion_mechanisms: ["clickfix-or-lure-script-execution"]
evasion_techniques: ["ticks-randomized-temp-ps1-drop", "20s-start-sleep-sandbox-timeout-evasion", "dotnet-processstartinfo-createnowindow"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 HijackLoader（首次入库家族）延时沙箱规避脚本 script.ps1（Start-Sleep 20 + ProcessStartInfo 无窗派生实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402` |
| **归档 SHA-256（MalwareBazaar）** | `714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402` |
| **原始文件名 / 类型** | `script.ps1` / `ps1`（`2,149` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `HijackLoader-PS1` |
| **首次捕获日期 / 情报标签** | `2026-12-06` / `HIjackLoader, Loader, ps1, SnappyClient` |
| **本地解包实样路径** | [714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/714dfa736549c813/714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\714dfa736549c813\714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.ps1`) |
| **本地原始加密归档路径** | [714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\714dfa736549c813ac31dce2bf4e5607fd7d21bfe8920b0be4aa93418b9de402.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-06 实时捕获的 **全库首例知名模块化加载器 `HijackLoader`（IDAT Loader）** 2.1 KB 入口脚本 `script.ps1`（`714dfa73`）。脚本将内嵌 Base64 二阶段载荷落地为带时间戳 Ticks 的临时脚本 `$env:TEMP\$([DateTime]::Now.Ticks).ps1`（内含 `Start-Sleep -Seconds 20` 延时规避短周期动态沙箱并拉取随机 Ticks `.zip`），随后借助 `.NET Diagnostics.ProcessStartInfo` 设置 **`UseShellExecute=$false` + `CreateNoWindow=$true`** 彻底无闪烁拉起隐藏 PowerShell 投放下游远控/窃密器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `2,149` 字节
- **文件头魔数**：`0x24663d22`
- 完整 Base64 解码与无窗派生铁证：内层含 `Tls12` + `Start-Sleep -Seconds 20` + `$env:TEMP\$([DateTime]::Now.Ticks).zip`，外层通过 `ProcessStartInfo` 静默无窗派生。

## 4. 真实诱导与攻击链还原

由钓鱼或 ClickFix 触发 `script.ps1` -> 落地随机 Ticks `.ps1` 并用 `CreateNoWindow=$true` 隐藏拉起 -> 休眠 20 秒躲过沙箱 -> 下载解压 `HijackLoader` 模块并注入白进程加载窃密/远控载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 静态命中 Base64 解码写入 `$env:TEMP\*Ticks*.ps1` + `CreateNoWindow=$true` + `-nop -w hidden -ep bypass`；`HSDR` 阻断 `powershell.exe` 派生隐藏子 PowerShell 拉取解压 `%TEMP%\*.zip`。
