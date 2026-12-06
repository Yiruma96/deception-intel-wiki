---
title: "Windows 2026-11 XWorm 210KB 十六进制变量混淆批处理（ScriptBlock::Create 无文件执行 + stub_ran.txt 调试残迹实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "XWorm"
sha256: "f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b"
first_seen: "2026-11-25"
source_pool: "live_malwarebazaar"
parent_event: "[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f1569455e60aa562\f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f1569455e60aa5629f3095c6755cc8a01c7c079ff260824e411fae2ee532206b.zip"
attack_surface: ["Windows-Batch-PowerShell-Fileless", "Windows-RAT-Stealer-Chain"]
coercion_mechanisms: ["archive-delivered-batch-loader"]
evasion_techniques: ["210kb-hex-env-var-obfuscation", "scriptblock-create-iex-alternative", "string-split-automation-type"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
