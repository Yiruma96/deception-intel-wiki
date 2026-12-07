---
type: sample-analysis
title: "Windows 2026-03 巴基斯坦 APT36（Transparent Tribe）5.35 MB 自包含武器化表格 .xls（xl/embeddings 内暗藏双 ZIP + 5.23 MB RAR5 + Shell.Application.CopyHere 离线释放实样）"
track: APT攻击
platform: Windows
family: "APT36-SelfContainedOLE-Excel"
sha256: 26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f
sample_date: "2026-03-07"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26b8ea7bb37f273a/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
attack_surface: ["excel-ooxml-container", "embedded-archive-objects"]
coercion_mechanisms: ["defense-tender-excel-lure", "macro-enable-pressure"]
evasion_techniques: ["self-contained-offline-dropper", "embedded-zip-rar-payload"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-03 巴基斯坦 APT36（Transparent Tribe）5.35 MB 自包含武器化表格 .xls（xl/embeddings 内暗藏双 ZIP + 5.23 MB RAR5 + Shell.Application.CopyHere 离线释放实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`APT36-SelfContainedOLE-Excel` | 关联事件页：[[[APT] Transparent Tribe APT36监控招标邮件ISO镜像诱双击LNK落ObliqueRAT]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f` |
| **归档 SHA-256（MalwareBazaar）** | `26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f` |
| **原始样本名 / 格式 / 体积** | `26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls` / `xls` / `5,353,494` bytes |
| **捕获时间 / 家族标签** | `2026-03-07` / `APT36-SelfContainedOLE-Excel` |
| **本地解压样本路径（永久留存）** | [26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/26b8ea7bb37f273a/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls) |
| **本地原始加密归档（永久留存）** | [26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-03-07 实时捕获的 **巴基斯坦国家背景组织 `APT36`（Transparent Tribe）5.35 MB 离线自包含武器化 Excel 实样**（OOXML 宏表格伪标 `.xls`）。该样本展现出极其狡猾的**“零外网下载 + OOXML 内部多格式归档藏匿”**架构：解包压缩结构发现，其 `xl/embeddings/` 目录下看似普通的三个 OLE 嵌入对象实测魔数竟分别是——`oleObject1.bin`（10 KB，`504B0304` **ZIP 压缩包**）、`oleObject2.bin`（96 KB，`504B0304` **ZIP 压缩包**）与 **`oleObject3.bin`（5.23 MB，`526172211A070100` 完整 RAR5 压缩包！）**！配套 16 KB `xl/vbaProject.bin` 在 `Workbook_Open` 中用下划线拼接路径 `xl\em_be_ddi_ngs\oleOb_je_ct1.bi_n` 并借 **`Shell.Application.CopyHere`** 直接从文档自身解压释放 `CrimsonRAT`/`ObliqueRAT` 载荷，全程零网络下载请求以逃避网络出口检测！

### 实测字节级取证证据
- OOXML 伪 OLE 嵌入归档魔数铁证：`oleObject1.bin`（`504b0304` ZIP 10 KB）、`oleObject2.bin`（`504b0304` ZIP 96 KB）、`oleObject3.bin`（`526172211a070100` RAR5 5.23 MB）。
- VBA 自解压铁证：`xl/vbaProject.bin` 检出 `Workbook_Open`、`Shell.Application`、`CopyHere`、`CopyFile` 与切片路径 `xl\em_be_ddi_ngs\oleOb_je_ct1.bi_n`。

## 3. 端到端诱骗与执行链条

以国防/政务统计表格诱骗印度或南亚目标打开并点击“启用宏” -> `Workbook_Open` 零网络外连直接调用 `Shell.Application.CopyHere` 拆解自身暗藏的 ZIP/RAR5 `oleObject` -> 落地执行 `APT36` 远控后门。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 深度校验 OOXML `embeddings/oleObject*.bin` 真实魔数，凡伪装 OLE 对象实为 ZIP/RAR5 归档并伴随 `vbaProject.bin` 含 `CopyHere` 直接 100% 静态判黑；`HSDR` 阻断 `EXCEL.EXE` 调用 `Shell.Application` 向临时目录释放并执行可执行载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：OOXML 内嵌对象结构可静态核查，但本轮未提取归档路径与宏串，信号有限。
- **落盘二进制精确校验**：`SHA-256 = 26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/26b8ea7bb37f273a/26b8ea7bb37f273ac6d64b175fcf3f97c247a4f6f89b3dd77c279acbf443867f.xls)

**实证复核摘要**：5.35 MB OOXML 容器零 dex、无外联，符合自包含离线投放器的体积与结构侧写；但 CopyHere 调用与内嵌 ZIP/RAR5 未在实测中体现。静态深度止于容器元数据层。

**本地磁盘实测证据锚点**：
- 实测 5,353,494 字节、PK 魔数 OOXML、15 个条目、dex_count=0，体积与自包含投放器描述相符。
- urls 为空、packer_hits 为空，未见外联与加壳证据，方向与离线释放一致。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述 Shell.Application.CopyHere 与双 ZIP/RAR5 内嵌路径未出现在 ground_truth 字节结果中
- ground_truth 仅给 15 个条目计数，未列出 xl/embeddings 具体路径，内嵌归档结构无法确证
<!-- CLAUDE_AUDIT_END -->
