---
title: "Windows 2026-12 GuLoader 假 SWIFT 汇款通知 VBS（伪造 '' SIG '' 数字签名块 + 丹麦语散文注释 + Caps 密码替换实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "GuLoader (CloudEye)"
sha256: "d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
parent_event: "[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d2d23db49682fbe1\d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.vbs"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.zip"
attack_surface: ["Windows-VBS-PowerShell-Shellcode-Loader", "Windows-SWIFT-Finance-Phish"]
coercion_mechanisms: ["swift-wire-transfer-advice-lure"]
evasion_techniques: ["forged-vbs-authenticode-sig-block", "danish-dictionary-prose-comments", "caps-substring-substitution-cipher", "dead-code-math-predicates"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 GuLoader 假 SWIFT 汇款通知 VBS（伪造 '' SIG '' 数字签名块 + 丹麦语散文注释 + Caps 密码替换实样）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7` |
| **原始交付文件名 / 归档** | `50200060334576-SwiftAdvice.vbs` |
| **归属家族 / 赛道** | `GuLoader (CloudEye)` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-03`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `58,002` 字节 |
| **本地落盘路径（永久留存）** | [d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.vbs](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d2d23db49682fbe1/d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.vbs) |
| **本地归档路径** | [d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d2d23db49682fbe1e6fac6a6e7cca759a09ca1f788b5753e6a9d1f6a2077f6c7.zip) |
| **父级事件档案** | [[[事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马]] |

## 2. 核心发现摘要

2026-12-03 捕获的 56 KB 商业银行汇款回单诱饵 **`GuLoader`** 加载脚本 `50200060334576-SwiftAdvice.vbs`（`d2d23db4`，同日配对 `RFQ1100221-03122621.vbs`）。该样本集成三大极具迷惑性的 2026 脚本对抗手法：（1）尾部刻意伪造逼真的 Windows 脚本数字签名块 **`'' SIG '' ... '' End signature block`** 欺骗人工与弱校验引擎；（2）通篇插入丹麦语无意义词典散文注释（`'Underlegenheden moggan burettes merinould...`）与永假死代码（`if ($true -and (6812 -gt 6896))`）稀释静态特征；（3）用 `Caps` 替换字符 `o`（如 `functiCapsn` -> `function`、`GetTypeCCapsde`）规避 PowerShell 关键字静态规则。

## 3. 逆向与静态结构实证

- 伪造脚本数字签名块：文件末尾附加完整 `'' SIG '' <Base64> ... '' End signature block` 结构（非合法信任链签名），企图绕过仅检查签名块存在性而未调系统 WinVerifyTrust 验证的检测工具。
- 丹麦语词典散文 + 永假谓词混淆：混合丹麦语名词串、无意义 `[Math]::Abs(-26391)` 与永假判断 `(6812 -gt 6896)`，将核心 `GuLoader` 载荷稀释至 56 KB。
- 简单单token替换对抗：在拼接的 PowerShell 字符串中以 `Caps` 替代字母 `o`，执行前一键 `.Replace('Caps','o')` 还原完整拉取并注入 `AgentTesla`/`FormBook`/`Remcos` 窃密载荷。

## 4. 完整诱导与攻击链还原

外贸财务邮件发送 `50200060334576-SwiftAdvice.vbs` -> 诱导双击经 `wscript.exe` 解替换 `Caps` 并拉起 PowerShell -> 下载加载加密 `GuLoader` Shellcode 内存注入下游凭据窃密木马（如 FormBook/AgentTesla/SnakeKeylogger）。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-VBS-PowerShell-Shellcode-Loader`, `Windows-SWIFT-Finance-Phish`
- **诱导心理机制**：`swift-wire-transfer-advice-lure`
- **对抗逃逸特征**：`forged-vbs-authenticode-sig-block`, `danish-dictionary-prose-comments`, `caps-substring-substitution-cipher`, `dead-code-math-predicates`
- **分层落地判定**：`SG` 针对 `.vbs` 出现高密度伪 `'' SIG ''` 块（且验签失败）+ 永假数值判断 + 异常多语种随机散文注释直接标黑；`HSDR` 在 `wscript.exe` 派生 `powershell`/`curl` 并向合法系统进程执行内存注入时立即阻断；`3B-Agent` 结合 SWIFT 汇款诱饵定性。
