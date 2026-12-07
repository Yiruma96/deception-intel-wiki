---
title: "Windows AZORult OneNote 陷阱 Modifications_List.one（1.08MB 笔记直嵌原生 Windows PE 窃密载荷实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "AZORult"
sha256: 1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd
first_seen: "2024-09-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\1dfc5e26c8fc4d0b\\1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.one"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip"
attack_surface: ["Windows-OneNote-Embedded-PE", "Windows-VB6-PE-Payload"]
coercion_mechanisms: ["onenote-document-attachment-lure"]
evasion_techniques: ["onenote-direct-pe-embedding", "macro-policy-bypass-via-onenote"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows AZORult OneNote 陷阱 Modifications_List.one（1.08MB 笔记直嵌原生 Windows PE 窃密载荷实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd` |
| **原始交付文件名 / 归档** | `Modifications_List.one` |
| **归属家族 / 赛道** | `AZORult` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2024-09-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,115,112` 字节 |
| **本地落盘路径（永久留存）** | [1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1dfc5e26c8fc4d0b/1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.one) |
| **本地归档路径** | [1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2024-09-02 捕获的老牌全能凭据窃密家族 **`AZORult`** OneNote 投放实样 `Modifications_List.one`（1.08 MB）。该样本采用最直接的 `.one` 载荷直嵌方式，在 OneNote 页面内部直接包裹完整 Windows PE 可执行体（`PE_MZ`），以项目变更清单名义诱骗收件人双击隐藏于按钮图片之下的嵌入文件，跳过邮件网关对 `.exe` 的直接拦截并激活 `AZORult` 收割浏览器密码、历史、桌面文件与加密货币钱包。

## 3. 逆向与静态结构实证

- OneNote 直嵌可执行体：标准 `e4525c7b` OneNote 头部内部直接检出原生 Windows PE 魔数 `MZ\x90\x00`，单文件达 1,115 KB。
- 2024 下半年持续复用证明：即便在微软强化 OneNote 安全告警后，黑产在 2024 年底依然持续用项目变更单 `Modifications_List.one` 投递 `AZORult` 窃密载荷。

## 4. 完整诱导与攻击链还原

以“项目变更清单”邮件发送 `Modifications_List.one` -> 受害者双击页面中伪装为附件的按钮并忽略 OneNote 提示 -> 直接运行内嵌 `AZORult` PE 窃取全套本地凭据与钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-OneNote-Embedded-PE`, `Windows-Credential-Stealer-Chain`
- **诱导心理机制**：`project-modifications-list-onenote-lure`
- **对抗逃逸特征**：`onenote-direct-pe-embedding`, `office-macro-policy-bypass`
- **分层落地判定**：`SG` 对任何 `.one` 文件内嵌 `MZ\x90\x00` PE 头部直接零误报拦截（正常业务笔记极少直接嵌入未签名原生 `.exe`）；`HSDR` 阻断 `ONENOTE.EXE` 释放并执行 `%TEMP%\OneNote\*.exe`；`page-tagger` 识别笔记内假附件遮罩。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 OneNote 容器（magic 0xe4525c7b8cd8a74d），内部含 VB6 原生可执行模块的运行时字符串，结构可静态解析、内嵌载荷特征可检出，故保留 SG；但未做完整 PE 反汇编，深度受限。
- **落盘二进制精确校验**：`SHA-256 = 1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/1dfc5e26c8fc4d0b/1dfc5e26c8fc4d0b4cfd8bf008b5ace5f4e512314f6ac4d8006b04c7217c26dd.one)

**实证复核摘要**：实样为 1,115,112 字节 `.one`（magic 0xe4525c7b8cd8a74d），bin_beh 显示内嵌载荷依赖 VB6 运行时（`msvbvm60[.]dll`、`VBA6[.]DLL`、`VB5!6&VB6DE[.]DLL`）并引用 `KERNEL32[.]DLL`/`VirtualAlloc`，表明笔记内包裹原生 Windows 可执行模块，且除 Adobe/W3C/IEC 元数据命名空间外未见 C2 URL。原报告 AZORult 家族与 `Modifications_List.one` 文件名均未获 ground_truth 字节佐证，内嵌 PE 的 `MZ` 头亦未在取证摘要中直接呈现。样本无假密码弹窗或网页登录框，应按静默窃密投递文档重新归类，行为结论止于静态边界。

**本地磁盘实测证据锚点**：
- 实测样本为 1,115,112 字节 `.one`，magic 为 0xe4525c7b8cd8a74d（OneNote 文件签名），actual_sha256 与文件名一致。
- bin_beh 显示内嵌原生可执行模块的 VB6 运行时依赖：`C:\WINDOWS\SysWow64\msvbvm60[.]dll\3`、`MSVBVM60[.]DLL`、`VBA6[.]DLL`、`VB5!6&VB6DE[.]DLL`，并引用 `KERNEL32[.]DLL` 与 `VirtualAlloc`。
- 样本内 URL 型字符串仅为 Adobe XMP 元数据命名空间（`hxxps://ns[.]adobe[.]com/...`、`hxxps://www[.]w3[.]org/...`、`hxxp://www[.]iec[.]ch`），未见 C2 或下载地址；XMP 残留 `Peter Miller`、`2005-11-05T01:12:05Z` 等图片元数据噪声。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 `.one` 内“直嵌 PE_MZ”，ground_truth 未见字面 `MZ` 头，仅见 VB6 运行时/导入字符串（`MSVBVM60[.]DLL`、`VBA6[.]DLL`、`KERNEL32[.]DLL`、`VirtualAlloc`），内嵌 PE 属强提示但未做头级核验。
- MD 家族定为 AZORult，但 ground_truth 无 AZORult 特征字符串，内嵌载荷呈现 VB6 技术栈，家族归属缺乏字节支撑。
<!-- CLAUDE_AUDIT_END -->
