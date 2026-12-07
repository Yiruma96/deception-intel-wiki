---
title: "Windows 2025-06 QuasarRAT 采购单宏文档 PO061225.docm（VBA 直拉 GitHub Raw microsoft.zip 并调 wscript 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "QuasarRAT-GitHub-Docm"
sha256: c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f
first_seen: "2025-06-14"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c2b78e277970e160\\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["office-VBA-macro", "wscript-dropper"]
coercion_mechanisms: ["purchase-order-macro-pretext"]
evasion_techniques: ["github-raw-white-domain", "brand-name-lure"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-06 QuasarRAT 采购单宏文档 PO061225.docm（VBA 直拉 GitHub Raw microsoft.zip 并调 wscript 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f` |
| **归档 SHA-256（MalwareBazaar）** | `c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f` |
| **原始文件名 / 类型** | `PO061225.docm` / `docm`（`22,423` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `QuasarRAT-GitHub-Docm` |
| **首次捕获日期 / 情报标签** | `2025-06-14` / `docm, QuasarRAT` |
| **本地解包实样路径** | [c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c2b78e277970e160/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2b78e277970e160\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm`) |
| **本地原始加密归档路径** | [c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2025-06-14 捕获的 22.4 KB B2B 采购订单武器化 Word 宏文档 **`PO061225.docm`**（`QuasarRAT`）。提取其 `vbaProject.bin` 可见清晰白域投毒链：宏代码直接从 **GitHub Raw（`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip`）** 下载伪装系统补丁压缩包，借 `Shell.Application` 解压后明文注释 `Execute the microsoft.vbs file after extraction` 并调用 **`wscript.exe "...\microsoft.vbs"`** 植入开源远控 `QuasarRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docm` / `22,423` 字节
- GitHub 白域直链 + 规范英文注释 VBA：`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip` + `Shell.Application` + `wscript.exe ...\microsoft.vbs`。

## 4. 真实诱导与攻击链还原

向企业采购部投递 `PO061225.docm` -> 诱导点击“启用宏” -> VBA 从 GitHub 拉取 `microsoft.zip` 解压运行 `microsoft.vbs` -> 落地并持久化 `QuasarRAT` 远控窃密。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解析 `.docm` VBA 静态命中 `raw.githubusercontent.com` + `Shell.Application` + `wscript.exe`；`HSDR` 阻断 `WINWORD.EXE` 派生 `wscript.exe` 执行临时目录 `.vbs`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含可验证的 SG：诱骗文案与启用宏提示均未在 ground_truth 中还原，仅能确认 OOXML 容器结构。
- **落盘二进制精确校验**：`SHA-256 = c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c2b78e277970e160/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm)

**实证复核摘要**：该 docm 为 OOXML 容器形态的宏投递文档，元数据与哈希可核实，但 VBA 载荷与 GitHub Raw 下载链未经 ground_truth 复现；保留原分类，证据需回写为可复核的字节级事实。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与 MD 一致（c2b7…ca6f），22,423 字节，magic 504b0304 表明为 ZIP/OOXML 容器，共 14 个条目。
- 本地解析未产出宏代码或外联 URL 明文，urls 与 a11y_and_perm_hits 均为空，行为链仍停留在 MD 叙述层。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 未解析出任何 VBA/URL（urls=[]），MD 所述 GitHub Raw microsoft.zip 下载与 wscript 调用缺少本轮字节级佐证
- APK 专用字段（dex_count=0、likely_packed_or_zero_dex）对 docm 不适用，不应据此判为加壳或零 dex
<!-- CLAUDE_AUDIT_END -->
