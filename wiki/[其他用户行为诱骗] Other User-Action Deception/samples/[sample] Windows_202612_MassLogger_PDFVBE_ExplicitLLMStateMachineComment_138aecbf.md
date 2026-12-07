---
title: "Windows 2026-12 MassLogger 221 KB moo890234.pdf.VBE（显式残留 LLM 架构注释 REGISTRY-DRIVEN STATE MACHINE 铁证）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "MassLogger-LLM-VBE"
sha256: 138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75
first_seen: "2026-12-03"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\138aecbfa74a2132\\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-wsh-vbscript-loader", "decode-write-invoke-pipeline", "registry-driven-loader-scaffold"]
coercion_mechanisms: ["double-extension-pdf-vbe-lure"]
evasion_techniques: ["plaintext-vbe-extension-mismatch", "explicit-scaffold-comments", "stage-table-indirection"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本虽以 `.vbe` 命名，实为 `Option Explicit` 开头的明文 VBScript，静态可解析性高于预期，SG 层应保留。
- **落盘二进制精确校验**：`SHA-256 = 138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/138aecbfa74a2132/138aecbfa74a2132c4183773e659856b24d86f1915f443d418ca886d0d686f75.vbe)

**实证复核摘要**：该样本表面为 221,937 字节的 `.vbe` 文件，但魔术字节 `4f7074696f6e2045` 证明其为 `Option Explicit` 开头的明文 VBScript，静态可见的仅是显式注释的 REGISTRY-DRIVEN STATE MACHINE 加载管线（prepare → decode/write → invoke → cleanup）与 WScript.Echo 错误汇，未见窃密模块、C2 URL 或密码输入 UI。由此『密码框诱导』不成立，应重归类为静默窃密投递脚本；『MassLogger 家族』与『LLM 生成』均属未经字节证实的推断，静态分析边界止于脚手架结构与注释内容。

**本地磁盘实测证据锚点**：
- 落盘实样 221,937 字节，魔术字节 `4f7074696f6e2045`（`Option E`），说明该 `.vbe` 文件实为 `Option Explicit` 开头的明文 VBScript，而非 `#@~^` 编码容器。
- 首段实存显式注释『REGISTRY-DRIVEN STATE MACHINE (prototype-object style, VBScript-safe)』与 `prepare -> decode/write -> invoke -> cleanup` 阶段表，使用 Scripting.Dictionary 状态袋与 Array() 管线定义。
- 尾部为 `Sub Emit(tag, detail)` / `WScript.Echo` 错误汇与 `Main` 入口；ground_truth 中 `urls` 为空、`has_pwd_input=false`，未见窃密模块或密码输入 UI。

**自查纠偏记录（较旧版报告修正项）**：
- 文件扩展名为 `.vbe`，但魔术字节 `4f7074696f6e2045`（`Option E`）表明内容为明文 VBScript，并非 `#@~^` 开头的 VBScript.Encode 编码容器，原 MD 的 VBE 编码前提需修正。
- 原 MD 的『MassLogger 窃密家族』归属在 ground_truth 中无对应窃密模块、URL 或凭据采集字符串，`urls` 为空，仅见通用 prepare/decode/write/invoke 管线脚手架，家族与行为定性不可字节复核。
- 『显式残留 LLM 架构注释』中的 REGISTRY-DRIVEN STATE MACHINE 注释确为实存字节，但据此推断 LLM 生成属解释性判断，注释本身不能证明生成来源。
- `has_pwd_input=false`，无假密码弹窗、网页登录框或覆盖层，『密码框诱导』分类不成立。
<!-- CLAUDE_AUDIT_END -->
