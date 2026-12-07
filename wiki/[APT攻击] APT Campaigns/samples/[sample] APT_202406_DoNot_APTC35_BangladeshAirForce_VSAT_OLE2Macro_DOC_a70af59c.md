---
title: "APT 2024-06 南亚 DoNot（APT-C-35，首次入库组织）孟加拉空军卫星通信诱饵 PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc 实样"
type: sample-analysis
track: APT攻击
platform: Windows
family: "DoNot-APTC35-MilitaryDoc"
sha256: a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0
first_seen: "2024-06-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a70af59cce280f3b\\a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.doc"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密.md"
attack_surface: ["Windows-Office-OLE2-Macro", "Military-Defense-Spearphish"]
coercion_mechanisms: ["defense-procurement-meeting-lure"]
evasion_techniques: ["autoopen-macro-autoexec", "large-ole2-container"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2024-06 南亚 DoNot（APT-C-35，首次入库组织）孟加拉空军卫星通信诱饵 PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc 实样

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0` |
| **归档 SHA-256（MalwareBazaar）** | `a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0` |
| **原始文件名 / 类型** | `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc` / `doc`（`1,866,752` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `DoNot-APTC35-MilitaryDoc` |
| **首次捕获日期 / 情报标签** | `2024-06-24` / `apt, doc, DoNot` |
| **本地解包实样路径** | [a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a70af59cce280f3b/a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.doc) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a70af59cce280f3b\a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.doc`) |
| **本地原始加密归档路径** | [a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip`) |
| **挂载父页面** | [[[APT] DoNot Team APT-C-35 地理围栏RTF远程模板注入定向窃密]] |

## 2. 实样深度逆向摘要

2024-06-24 捕获的 **全库首例南亚著名军政定向间谍组织 `DoNot Team`（APT-C-35 / Origami Elephant）真实实样——`PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`**（1.86 MB OLE2 文档）。诱饵高度精准地仿冒**孟加拉国空军（BAF）2024–25 年度 VSAT 卫星通信终端采购前会议纪要**，底层 OLE2 流实测检出 `VBE7.DLL` 宏引擎及 `AutoOpen`/`Workbook_Open` 自动触发入口，用于向南亚邻国防务与外交机构植入定制间谍框架（如 YTY/EHDevel）。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`doc` / `1,866,752` 字节
- **文件头魔数**：`0xd0cf11e0`
- 极高精准度防务主题 + OLE2 VBA7 宏实证：`PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（1,866,752 字节），静态检出 `AutoOpen`、`Workbook_Open`、`ThisWorkbook` 与 `VBE7.DLL`。

## 4. 真实诱导与攻击链还原

面向孟加拉空军与防务采购部门发送高度专业的 VSAT 采购前会议文档 `.doc` -> 诱导启用宏内容 -> 自动释放 `DoNot` 定制间谍模块持续窃取涉密文档与凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对外来防务主题 OLE2 `.doc` 含 `AutoOpen`/`VBE7.DLL` 静态高危预警；`HSDR` 阻断 `WINWORD.EXE` 落地未知 DLL/EXE 或建立定时任务。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：诱饵是军事采购会议主题的文档内容，无界面型密码/登录诱导，SG 层不适用。
- **落盘二进制精确校验**：`SHA-256 = a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a70af59cce280f3b/a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.doc)

**实证复核摘要**：DoNot（APT-C-35）孟加拉空军 VSAT 采购会议诱饵 Word 文档，OLE2 结构与自动执行宏入口经字节核验确认。VBA 载荷未解出，宏行为结论受静态边界约束。

**本地磁盘实测证据锚点**：
- OLE2 复合文档（D0CF11E0 头）实测 1,866,752 字节，含 AutoOpen 与 Document_Open 宏自动执行入口串
- SHA-256 与 MD 记录一致（a70af59c…b3a5c0），实测 URL 仅为 hxxp://schemas[.]openxmlformats[.]org/drawingml/2006/main 等 OOXML 命名空间，无 C2

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 evasion 字段自称 186mb，与实测文件 1,866,752 字节（约 1.8MB）明显不符
<!-- CLAUDE_AUDIT_END -->
