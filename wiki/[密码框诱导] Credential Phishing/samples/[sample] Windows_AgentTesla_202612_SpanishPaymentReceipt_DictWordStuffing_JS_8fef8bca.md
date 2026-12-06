---
title: "Windows 2026-12 AgentTesla 西语付款回单 Recibo de pago.js（230KB 生僻词典单词填充混淆实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla"
sha256: "8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d"
first_seen: "2026-12-05"
source_pool: "live_malwarebazaar"
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8fef8bcab79d443c\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip"
attack_surface: ["Windows-JScript-PowerShell-Loader", "Windows-Credential-Keylogger-Chain"]
coercion_mechanisms: ["spanish-payment-receipt-attachment-lure"]
evasion_techniques: ["rare-english-dictionary-word-stuffing", "230kb-dead-variable-dilution", "delimited-token-payload-slicing"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 AgentTesla 西语付款回单 Recibo de pago.js（230KB 生僻词典单词填充混淆实样）

> **实测定位**：Wave 40 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d` |
| **原始交付文件名 / 归档** | `Recibo de pago.js` |
| **归属家族 / 赛道** | `AgentTesla` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-05`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `235,534` 字节 |
| **本地落盘路径（永久留存）** | [8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8fef8bcab79d443c/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.js) |
| **本地归档路径** | [8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8fef8bcab79d443ce430caf4a798450b5f8233f4dd5b677e62ea8d5092b2603d.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

2026-12-05 最新捕获的经典凭据窃密木马 **`AgentTesla`** 西语付款回单脚本 `Recibo de pago.js`（230 KB）。样本通篇采用**生僻英语词典词汇填充对抗**（变量名与注释堆满 `fluorindine`、`hydrargyrum`、`decellularize`、`spellbindingly`、`halieutic`、`cyrenian` 等 GRE/化学词典词，并用 `[<+|->...]` 自定义分隔符藏匿真实解码指令），在 230 KB 伪词典赋值中包裹 `ActiveXObject` / `WScript.Shell` 拉起 PowerShell 释放 `AgentTesla` 窃密载荷。

## 3. 逆向与静态结构实证

- 生僻词典低熵稀释：区别于高熵随机字母与十六进制数组，全部变量名取自真实英语大词典（`var crumenal = "spellbindingly"; var nierembergia = "halfpennyworth hydrargyrum";`），企图骗过基于字符频率与词表合法性的静态检测器。
- 自定义定界符切片解码：以 `[<+|->...]` 特殊标记串分段隐藏载荷，运行期正则提取并交由 `WScript.Shell` 调用 PowerShell 落地执行。

## 4. 完整诱导与攻击链还原

以西语财务付款回单邮件投递 `Recibo de pago.js` -> 双击由 Windows Script Host (`wscript.exe`) 解析执行 -> 还原并拉起隐藏 PowerShell 注入 `AgentTesla` -> 横扫本机浏览器、Outlook/Thunderbird、FTP/VPN 客户端保存密码并经 SMTP/Telegram 外传。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-JScript-PowerShell-Loader`, `Windows-Credential-Keylogger-Chain`
- **诱导心理机制**：`spanish-payment-receipt-attachment-lure`
- **对抗逃逸特征**：`rare-english-dictionary-word-stuffing`, `230kb-dead-variable-dilution`, `delimited-token-payload-slicing`
- **分层落地判定**：`SG` 针对 `>100 KB` 邮件附件 `.js` 出现极高死赋值变量密度且同时调用 `WScript.Shell`/`ActiveXObject` 拉起 PowerShell 设立语义规则；`HSDR` 在 `wscript.exe` 派生隐藏 `powershell` 读取浏览器 Login Data 或注入 `.NET` 宿主进程时立即阻断；`3B-Agent` 结合财务回单诱饵定性。
