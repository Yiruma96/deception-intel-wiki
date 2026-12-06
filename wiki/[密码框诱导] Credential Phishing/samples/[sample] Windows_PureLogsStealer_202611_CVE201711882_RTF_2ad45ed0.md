---
title: "Windows 2026-11 PureLogsStealer 12KB CVE-2017-11882 窃密 RTF 实样（2ad45ed0）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer"
sha256: "2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875"
first_seen: "2026-11-25"
source_pool: "live_malwarebazaar"
parent_event: "[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2ad45ed0cef22039\2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip"
attack_surface: ["Windows-RTF-EquationEditor-Exploit", "Windows-Credential-Stealer-Chain"]
coercion_mechanisms: ["office-document-exploit-delivery"]
evasion_techniques: ["12kb-minimal-rtf-objdata", "cve-2017-11882-zero-macro-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 PureLogsStealer 12KB CVE-2017-11882 窃密 RTF 实样（2ad45ed0）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875` |
| **原始交付文件名 / 归档** | `SecuriteInfo.com.Exploit.CVE-2017-11882.123.59741232` |
| **归属家族 / 赛道** | `PureLogsStealer` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-25`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `12,492` 字节 |
| **本地落盘路径（永久留存）** | [2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2ad45ed0cef22039/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.rtf) |
| **本地归档路径** | [2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2ad45ed0cef22039afaa3674ac54eff4eb71f7e35ad8f64bf02c86f1c3621875.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-11-25 捕获的新兴 `.NET` 窃密家族 **`PureLogsStealer`**（与同波 `PureHVNC` 同属 PureCoder 地下兵器库）12 KB 极简 RTF 漏洞投递体（`2ad45ed0`），通过 `\object` + `\objdata` + `\objupdate` 实现免宏弹窗落地 `PureLogsStealer`，针对浏览器密码、Cookie、加密钱包与 Telegram 会话实施一站式窃取。

## 3. 逆向与静态结构实证

- PureCoder 地下生态双载体实证：结合同波 `PureRAT/PureHVNC` WiX v4 MSI（`7df05f3a`）与本例 `PureLogsStealer` RTF，呈现同一黑产开发者套件同时覆盖现代 MSI 与长尾 RTF 漏洞的立体投放。

## 4. 完整诱导与攻击链还原

钓鱼邮件附带 12 KB 伪装业务 RTF -> 触发公式编辑器执行链下载部署 `PureLogsStealer` -> 窃取浏览器与桌面客户端保存凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-RTF-EquationEditor-Exploit`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`office-document-exploit-delivery`
- **对抗逃逸特征**：`12kb-minimal-rtf-objdata`, `cve-2017-11882-zero-macro-exec`
- **分层落地判定**：`SG` 静态拦截含 `\objdata` + `\objupdate` 的 RTF 附件；`HSDR` 拦截异常办公进程子链及浏览器 `Login Data` 非法读取。
