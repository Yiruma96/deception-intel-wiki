---
title: "Windows 2026-11 GuLoader 47 KB 丹麦语散文混淆 WSF（<job id=Supersized> + VBScript 词典噪声壳实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "GuLoader-WSF"
sha256: "42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c"
first_seen: "2026-11-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\42e0c5dffa7d34b2\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSF-VBScript-Loader", "Windows-Credential-Stealer-Delivery"]
coercion_mechanisms: ["invoice-number-document-pretext"]
evasion_techniques: ["danish-dictionary-prose-identifier-obfuscation", "wsf-xml-vbscript-cdata-container", "dead-code-timer-formatpercent-chaff"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 GuLoader 47 KB 丹麦语散文混淆 WSF（<job id=Supersized> + VBScript 词典噪声壳实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c` |
| **归档 SHA-256（MalwareBazaar）** | `42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c` |
| **原始文件名 / 类型** | `I-MT-3782830074-D00462202_20260615055204.wsf` / `wsf`（`47,049` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `GuLoader-WSF` |
| **首次捕获日期 / 情报标签** | `2026-11-05` / `GuLoader, wsf` |
| **本地解包实样路径** | [42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/42e0c5dffa7d34b2/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\42e0c5dffa7d34b2\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.wsf`) |
| **本地原始加密归档路径** | [42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\42e0c5dffa7d34b2993403fe3725696d337f9754b6640b78f01ccfb8c827889c.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2026-11-05 实时捕获的 47 KB 发票编号伪装 WSF `I-MT-3782830074-D00462202_20260615055204.wsf`（`GuLoader`）。样本通过 `<job id="Supersized"><script language="VBScript">` 封装，通篇采用丹麦语生僻词拼接函数名与整段北欧语散文注释（`Function Identisk`、`Erklringsdele`、`strafprocessen`、`orkanvarsel`）夹杂 `Timer`/`FormatPercent`/`MidB(Time)` 死代码，以低熵自然语言文本绕过基于字符统计与英文关键词的邮件网关检测，最终解码运行 `GuLoader` 壳体投放凭据窃密器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`wsf` / `47,049` 字节
- **关键脚本/指令命中**：`wscript.shell, createobject, <job, <script`
- 多语自然语言词典反统计检测：47,049 字节脚本大量插入丹麦语词表注释与长标识符，同时保留 `WScript.Shell`/`CreateObject` 执行链。
- 跨载体一致性印证：与第 39 波丹麦语散文 `GuLoader` `.vbs` 同源演进至 `.wsf` XML 容器。

## 4. 真实诱导与攻击链还原

以国际财务单据编号 `.wsf` 诱骗双击 -> `wscript.exe` 跳过海量丹麦语死代码与注释 -> 组装并触发 PowerShell/Shellcode 下载 `GuLoader` -> 内存注入 `FormBook`/`AgentTesla` 窃取企业凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.wsf` 容器中超高注释占比 + 无关死代码 + 动态 `CreateObject` 调用流静态标黑；`HSDR` 在 `wscript.exe` 启动隐藏 PowerShell 或执行进程镂空时强制阻断。
