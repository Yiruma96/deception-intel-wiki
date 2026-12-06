---
title: "Windows 2025-12 AgentTesla 宏文档 122220253214.docm（Document_Open + XMLHTTP 拉取 77[.]83[.]39[.]207/RAY/Y1.ps1 实样）"
type: sample_analysis
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla"
sha256: "e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0"
first_seen: "2025-12-23"
source_pool: "live_malwarebazaar"
parent_event: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e193a354d9f74a6f\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip"
attack_surface: ["Windows-Office-DOCM-VBA-Macro", "Windows-Credential-Keylogger-Chain"]
coercion_mechanisms: ["invoice-serial-number-word-lure", "office-enable-macros-prompt"]
evasion_techniques: ["vba-document-open-xmlhttp-fetch", "powershell-remotesigned-file-exec", "direct-ip-ps1-staging"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Windows 2025-12 AgentTesla 宏文档 122220253214.docm（Document_Open + XMLHTTP 拉取 77[.]83[.]39[.]207/RAY/Y1.ps1 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0` |
| **原始交付文件名 / 归档** | `122220253214.docm` |
| **归属家族 / 赛道** | `AgentTesla` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-12-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `74,768` 字节 |
| **本地落盘路径（永久留存）** | [e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/e193a354d9f74a6f/e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm) |
| **本地归档路径** | [e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip) |
| **父级事件档案** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 核心发现摘要

2025-12-23 捕获的 **`AgentTesla`** 编号式商业单据宏文档 `122220253214.docm`（73 KB，16 个成员，与五日前指向 `cloud-storage[.]art/doc/Y1[.]ps1` 的 `8c491ff7` 共享完全相同的 `Y1.ps1` 自动化投递模板）。解剖 `word/vbaProject.bin` 直接明文还原其完整两阶段链：`Document_Open` 调用 `MSXML2.XMLHTTP` 从 **`hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1`** 下载脚本，随后由 `WScript.Shell` 以 **`PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File`** 拉起执行，最终植入 `AgentTesla` 收割邮箱与浏览器密码。

## 3. 逆向与静态结构实证

- 明文 VBA 执行链与跨周 C2 轮换铁证：`word/vbaProject.bin` 直接提取 `Document_Open`、`MSXML2.XMLHTTP`、`hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1` 与 `PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File`（比常规 `-ExecutionPolicy Bypass` 更刻意贴近运维策略词 `RemoteSigned`）。
- 同模板多波次印证：对比 12-18 `8c491ff7`（`cloud-storage[.]art/doc/Y1[.]ps1`）与 12-23 `e193a354`（`77[.]83[.]39[.]207/RAY/Y1[.]ps1`），证实团伙仅轮换托管地址即持续复用同一 Word 宏母版。

## 4. 完整诱导与攻击链还原

以日期流水单号 `122220253214.docm` 发送财务邮件 -> 诱导点击 Word “启用内容” -> `Document_Open` 拉取 `Y1.ps1` 落盘并以 PowerShell `RemoteSigned` 执行 -> 注入 `AgentTesla` 窃取邮箱、浏览器与 VPN 凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-Office-DOCM-VBA-Macro`, `Windows-Credential-Keylogger-Chain`
- **诱导心理机制**：`invoice-serial-number-word-lure`, `office-enable-macros-prompt`
- **对抗逃逸特征**：`vba-document-open-xmlhttp-fetch`, `powershell-remotesigned-file-exec`, `direct-ip-ps1-staging`
- **分层落地判定**：`SG` 针对 `vbaProject.bin` 出现 `Document_Open + MSXML2.XMLHTTP + PowerShell -ExecutionPolicy` + 裸 IP `.ps1` 直接秒级判黑；`HSDR` 阻断 `WINWORD.EXE` 派生 `powershell.exe -File`；`page-tagger` 拦截启用宏诱导提示。
