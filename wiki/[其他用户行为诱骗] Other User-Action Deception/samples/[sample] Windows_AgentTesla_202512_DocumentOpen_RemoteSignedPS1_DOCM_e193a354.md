---
title: "Windows 2025-12 AgentTesla 宏文档 122220253214.docm（Document_Open + XMLHTTP 拉取 77[.]83[.]39[.]207/RAY/Y1.ps1 实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla"
sha256: e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0
first_seen: "2025-12-23"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\e193a354d9f74a6f\\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip"
attack_surface: ["Windows-Office-DOCM-Macro", "Remote-PowerShell-Stager"]
coercion_mechanisms: ["office-enable-macros-prompt"]
evasion_techniques: ["vba-document-open-autoexec", "xmlhttp-direct-ip-ps1-fetch", "remotesigned-powershell-file-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — VBA 中明文可见 MSXML2[.]XMLHTTP 直连 IP 与完整 PowerShell 命令行，SG 静态层有明确字符串抓手；但远端 Y1.ps1 主体不在本地字节内，执行侧仍需 HSDR/3B-Agent 兜底。
- **落盘二进制精确校验**：`SHA-256 = e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/e193a354d9f74a6f/e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm)

**实证复核摘要**：本地 74,768 字节 DOCM 为 OOXML 容器，解包确认 VBA 存在 Document_Open 自动执行入口，经 MSXML2[.]XMLHTTP 从 hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1 直连拉取脚本，并以 PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File 执行，属典型宏下载器。样本本身未见任何假密码弹窗、网页登录框或银行覆盖层 UI，原 MD 所载 AgentTesla 键盘记录/凭据窃取链在本地字节中未得到验证。远端 Y1.ps1 主体不在取证范围内，静态分析边界止于投递链首段。

**本地磁盘实测证据锚点**：
- 本地 74,768 字节 DOCM（magic 504b030414000600，OOXML 容器）解包出 VBA 关键字：Document_Open、CreateObject、WScript[.]Shell、shellV
- VBA 使用 MSXML2[.]XMLHTTP 从 hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1 直连 IP 拉取第二阶段脚本
- 拉取后以 PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File 及 Execute PowerShell 落地执行

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将攻击面与家族标为 AgentTesla 凭据键盘记录链，但本地 DOCM 仅验证到宏下载器（XMLHTTP 拉取 Y1.ps1），无任何凭据窃取/键盘记录代码证据
- 原交付名 122220253214.docm 未出现在本地取证 file_name 中（本地为 SHA-256 命名），该名称无法从字节复核
- MD 将 page-tagger 列为可解层，但样本为本地 DOCM 文档、不存在网页 UI 文本打标对象，该层适用性不成立
<!-- CLAUDE_AUDIT_END -->
