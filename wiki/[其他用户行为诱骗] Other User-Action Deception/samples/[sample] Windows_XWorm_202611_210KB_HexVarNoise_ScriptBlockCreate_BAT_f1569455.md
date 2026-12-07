---
title: "Windows 2026-11 XWorm 210KB 十六进制变量混淆批处理（ScriptBlock::Create 无文件执行 + stub_ran.txt 调试残迹实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "XWorm"
sha256: f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b
first_seen: "2026-11-25"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f1569455e60aa562\\f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip"
attack_surface: ["windows-batch-fileless-loader", "scriptblock-create-execution"]
coercion_mechanisms: ["unverified-archive-delivery-lure"]
evasion_techniques: ["hex-env-var-noise-obfuscation", "scriptblock-create-fileless-execution", "string-split-type-name-evasion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 XWorm 210KB 十六进制变量混淆批处理（ScriptBlock::Create 无文件执行 + stub_ran.txt 调试残迹实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b` |
| **原始交付文件名 / 归档** | `f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bin` |
| **归属家族 / 赛道** | `XWorm` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `215,967` 字节 |
| **本地落盘路径（永久留存）** | [f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f1569455e60aa562/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat) |
| **本地归档路径** | [f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-11-25 捕获的 210 KB **`XWorm`**（集远控与凭据窃密于一体）批处理加载器（`f1569455`）。脚本在头部堆砌大量伪随机十六进制环境变量赋值（`set _bfyEWqzEpFSC=D680EF19...`）与静默回显（`echo ... >nul 2>&1`）干扰静态分析，尾部则摒弃易被拦截的 `IEX` / `Invoke-Expression`，改用反射拼接类型 **`[type]('System.Management.Automation.Scr'+'iptBlock')::Create($s)`** 在内存直接编译执行解密载荷，并遗留开发者测试期调试日志写入 `$env:USERPROFILE\stub_ran.txt`。

## 3. 逆向与静态结构实证

- 绕过 `IEX` 关键字监控：通过 `& ([type]('System.Management.Automation.Scr'+'iptBlock')::Create($s))` 实现与 `Invoke-Expression` 等价的无文件内存执行。
- 开发者调试日志泄露：尾部显式向 `$env:USERPROFILE\stub_ran.txt` 追加 `stub decoded len=...` 与 `create_err: ...`，反映出地下免杀壳（Crypter）开发测试阶段直接流出投入实战。

## 4. 完整诱导与攻击链还原

通过钓鱼压缩包诱导运行 `.bat` -> 跳过海量十六进制变量噪音并在 PowerShell 中解码主载荷 -> 借 `ScriptBlock::Create` 无文件内存执行 `XWorm` 窃取浏览器密码、剪贴板、Discord/Telegram 令牌并建立远控。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-Batch-PowerShell-Fileless`, `Windows-RAT-Stealer-Chain`
- **诱导心理机制**：`archive-delivered-batch-loader`
- **对抗逃逸特征**：`210kb-hex-env-var-obfuscation`, `scriptblock-create-iex-alternative`, `string-split-automation-type`
- **分层落地判定**：`SG` 针对 `.bat` 出现高频 `set _*=十六进制串` + `'System.Management.Automation.Scr'+'iptBlock'` 反射拼接设立强特征；`HSDR` 通过 AMSI 拦截 `ScriptBlock::Create` 动态编译并阻断 `XWorm` 凭据目录扫描；`3B-Agent` 综合定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 批处理头部与尾部 PowerShell 解密、执行逻辑均为明文可读（`ScriptBlock::Create`、`stub_ran.txt` 调试写入），静态层可直接命中，故保留 SG；但中间十六进制噪声体所承载的解码后载荷未提取，后续行为不可静态证实。
- **落盘二进制精确校验**：`SHA-256 = f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f1569455e60aa562/f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat)

**实证复核摘要**：本地实测为 215,967 字节 ASCII 批处理，首部以大量十六进制伪随机环境变量与条件跳转制造噪声，尾部 PowerShell 用 `-bxor` 循环解密字节数组、经 UTF-8 还原后由 `System.Management.Automation.ScriptBlock::Create` 直接执行，并向 `%USERPROFILE%\stub_ran.txt` 写入 `stub decoded len=`/`create_err` 调试日志。该调试桩提示样本可能为受控复现或合成样本，而非原始在野 XWorm；可见字节中无任何 XWorm 特征或 C2，家族归属不可验证。样本不存在密码框诱导 UI，应重归类为静默脚本加载器子赛道。

**本地磁盘实测证据锚点**：
- 实测 215,967 字节 ASCII 批处理（magic 40 65 63 68 6f 20 6f 66，即 `@echo of`），首部堆积 `set _VWUDNJYLLW6390=powershell` 等大量十六进制伪随机环境变量与 `set /a` 算术噪声。
- 尾部 PowerShell 以 `$b[$i]=$d[$i]-bxor$k[$i%$k.Length]` 解密字节数组，经 `[Text.Encoding]::UTF8.GetString($b)` 还原后由 `[type]('System.Management.Automation.Scr'+'iptBlock')` 调用 `::Create($s)` 实现无文件执行。
- 同一段 PowerShell 向 `%USERPROFILE%\stub_ran.txt` 追加 `stub decoded len=` 与 `create_err:` 调试日志，属测试桩残留；全文可见字节中无 URL、无密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言样本为 XWorm 家族，但可见字节中无任何 XWorm 标识或 C2；尾部 `stub_ran.txt`（`stub decoded len=`/`create_err:`）调试桩更像受控复现或合成样本，与 MD『真实在野样本』表述冲突。
- MD 台账称原始交付文件名为 `*.bin`，而本地实测为 `.bat` 且首字节为 `@echo off`，原始扩展名无法从字节层确认。
<!-- CLAUDE_AUDIT_END -->
