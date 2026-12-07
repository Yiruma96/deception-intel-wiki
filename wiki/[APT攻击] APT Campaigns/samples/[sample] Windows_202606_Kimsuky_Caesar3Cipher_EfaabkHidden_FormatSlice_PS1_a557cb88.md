---
type: sample-analysis
title: "Windows 2026-06 朝鲜 Kimsuky 内联凯撒位移 +3 加密 PowerShell 载荷（运行时将 Efaabk 解密为 Hidden + 格式化切片拼装 -WindowStyle/-EncodedCommand 实样）"
track: "APT攻击"
platform: "Windows"
family: "Kimsuky-Caesar3-PS1"
sha256: "a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590"
sample_date: "2026-06-16"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a557cb8873871881/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.zip"
parent_page: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["Windows-PowerShell-APT-Loader", "APT-Script-Obfuscation"]
coercion_mechanisms: ["kimsuky-spearphish-chm-or-lnk-stage2-ps1"]
evasion_techniques: ["inline-caesar-shift-plus3-efaabk-to-hidden", "powershell-format-operator-flag-slicing", "random-8char-artifact-name-generator"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-06 朝鲜 Kimsuky 内联凯撒位移 +3 加密 PowerShell 载荷（运行时将 Efaabk 解密为 Hidden + 格式化切片拼装 -WindowStyle/-EncodedCommand 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Kimsuky-Caesar3-PS1` | 关联事件页：[[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590` |
| **归档 SHA-256（MalwareBazaar）** | `a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590` |
| **原始样本名 / 格式 / 体积** | `a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1` / `ps1` / `4,322` bytes |
| **捕获时间 / 家族标签** | `2026-06-16` / `Kimsuky` |
| **本地解压样本路径（永久留存）** | [a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a557cb8873871881/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1) |
| **本地原始加密归档（永久留存）** | [a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-06-16 实时捕获的 **朝鲜国家级组织 `Kimsuky`（Emerald Sleet）4.3 KB 轻量级反静态扫描 PowerShell 投递脚本**。为躲避安全产品对 `-WindowStyle Hidden -EncodedCommand` 明文参数的拦截，脚本独创性地采用**内联凯撒加密（位移 +3）**现场解密关键标志词——将 `'Efaabk'` 逐字符加 3 实时还原为 **`'Hidden'`**，同时用格式化操作符 `'{0}{1}{2}{3}{4}' -f '-Win','do','wSty','l','e'` 与 `'-','Encod','edCo','mman','d'` 拼装隐藏命令行，并调用 `Get-RandomName` 动态生成 8 位随机文件名落盘驻留！

### 实测字节级取证证据
- 内联凯撒 +3 与格式化切片铁证：`('Efaabk'.ToCharArray()|%{...($c-65+3)%26...})`（精确解密为 `Hidden`）+ `'{0}{1}{2}{3}{4}' -f '-Win','do','wSty','l','e'` + `'-','Encod','edCo','mman','d'`。

## 3. 端到端诱骗与执行链条

由 `Kimsuky` CHM/LNK/HWP 鱼叉文档拉起 -> 运行期凯撒 +3 解密隐藏窗口参数并动态生成随机文件名 -> 拉起加密二阶段 PowerShell 窃密后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 PowerShell 同时出现 `-f` 拼接 `-WindowStyle`/`-EncodedCommand` 与字符模 26 位移解码循环 100% 静态判黑；`HSDR` 在子进程实际创建阶段还原真实命令行拦截隐藏 `-EncodedCommand` 执行。
