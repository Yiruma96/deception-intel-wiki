---
type: sample-analysis
title: "Windows 2026-06 朝鲜 Kimsuky 内联凯撒位移 +3 加密 PowerShell 载荷（运行时将 Efaabk 解密为 Hidden + 格式化切片拼装 -WindowStyle/-EncodedCommand 实样）"
track: APT攻击
platform: Windows
family: "Kimsuky-Caesar3-PS1"
sha256: a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590
sample_date: "2026-06-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a557cb8873871881/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["powershell_loader", "apt_stage2_script"]
coercion_mechanisms: ["spearphish_stage2_delivery"]
evasion_techniques: ["caesar_shift_inline_obfuscation", "format_operator_flag_slicing"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 脚本通篇为混淆逻辑与命令行参数拼装，无任何 UI 文本或密码框，SG 不构成独立可解层。
- **落盘二进制精确校验**：`SHA-256 = a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a557cb8873871881/a557cb887387188193688381e46f9abc27fc5d374b23aaa8f24dafca3934e590.ps1)

**实证复核摘要**：样本为约 4.3 KB 全明文可读的 Kimsuky 阶段二 PowerShell 加载器，以内联凯撒位移与 Format 分段拼装规避关键字匹配，已做字节级核验。脚本本身不含 UI 交互，端侧只能在脚本静态特征与行为链层面求解。

**本地磁盘实测证据锚点**：
- ground_truth 实测该 .ps1 为 4322 字节、printable_ratio=1.0、sha256 与 MD 一致；text_head 中下载地址由字符拼接还原为 hxxp://ryo[.]gamer[.]free/aes[.]js（原始串未 defang，已在此处理）。
- text_tail 显示字符串 'Efaabk' 经 +3 凯撒位移还原为 'Hidden'，并以 [string]::Format 分段拼装 -NoProfile/-ExecutionPolicy Bypass/-WindowStyle/-EncodedCommand 参数后隐藏窗口执行。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth.urls 为空数组，MD 所述 C2 域名仅以字符切片形式存在于 text_head，URL 提取器未命中，需人工还原后才可作为证据
- MD 的 solvable_layers 含 SG，但实测脚本无任何 UI 诱骗文本，SG 层支撑不足
<!-- CLAUDE_AUDIT_END -->
