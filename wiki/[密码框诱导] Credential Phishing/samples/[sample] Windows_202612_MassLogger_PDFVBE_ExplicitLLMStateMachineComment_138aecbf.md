---
title: "Windows 2026-12 MassLogger 221 KB moo890234.pdf.VBE（显式残留 LLM 架构注释 REGISTRY-DRIVEN STATE MACHINE 铁证）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "MassLogger-LLM-VBE"
sha256: "138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75"
first_seen: "2026-12-03"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\138aecbfa74a2132\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip"
parent_page: "[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马.md"
attack_surface: ["Windows-WSH-VBE-Stealer", "AI-LLM-Polymorphic-Malware-Generation"]
coercion_mechanisms: ["double-extension-pdf-vbe-document-masquerade"]
evasion_techniques: ["explicit-llm-architecture-comment-state-machine", "221kb-clean-vbscript-safe-prototype-pattern"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 MassLogger 221 KB moo890234.pdf.VBE（显式残留 LLM 架构注释 REGISTRY-DRIVEN STATE MACHINE 铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75` |
| **归档 SHA-256（MalwareBazaar）** | `138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75` |
| **原始文件名 / 类型** | `moo890234.pdf.VBE` / `vbe`（`221,937` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `MassLogger-LLM-VBE` |
| **首次捕获日期 / 情报标签** | `2026-12-03` / `MassLogger, vbe` |
| **本地解包实样路径** | [138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/138aecbfa74a2132/138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\138aecbfa74a2132\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe`) |
| **本地原始加密归档路径** | [138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip`) |
| **挂载父页面** | [[[事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马]] |

## 2. 实样深度逆向摘要

2026-12-03 实时捕获的 **继第 44 波 `RemcosRAT` 之后全库第 2 例显式残留 LLM 架构设计注释的实战在野样本——`moo890234.pdf.VBE`**（221 KB，`MassLogger`）。脚本顶部完整保留大语言模型按提示词重构免杀模板时的技术设计文档注释：**`' REGISTRY-DRIVEN STATE MACHINE (prototype-object style, VBScript-safe)` / `' Flow: prepare -> decode/write -> invoke -> cleanup` / `' ----- Shared state bag (single source of truth) -----`**！直接证明 2026 年底不仅远控（`RemcosRAT`）连商业凭据窃密器（`MassLogger`）的投递脚本也已普及由 LLM 实时生成多态架构代码。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`vbe` / `221,937` 字节
- **文件头魔数**：`0x4f707469`
- LLM 架构设计注释原话实证：`' REGISTRY-DRIVEN STATE MACHINE (prototype-object style, VBScript-safe)` + `' Shared state bag (single source of truth)` + `Flow: prepare -> decode/write -> invoke -> cleanup`。

## 4. 真实诱导与攻击链还原

以 `.pdf.VBE` 双扩展名投递 221 KB LLM 生成状态机脚本 -> 绕过传统混淆特征与 `.vbs` 规则 -> 依次执行 `prepare -> decode/write -> invoke -> cleanup` 释放 `MassLogger` 窃取全机账号密码。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对双扩展名 `.pdf.vbe` 内含超大编码块 + 写入执行清理四段流静态标黑；`HSDR` 与 `3B-Agent` 结合行为拦截（免疫 LLM 任意重构表面语法）。
