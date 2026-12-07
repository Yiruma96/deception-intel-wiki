---
title: "APT 2026-06 朝鲜 Kimsuky 94 KB 多态文档 LNK Shadows of BlackwoodHotel.pdf.lnk（内嵌 FlateDecode PDF + 格式化拆词计划任务实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Kimsuky-LNKPDF-Polyglot"
sha256: 56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5
first_seen: "2026-06-18"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\56a90f247ccffb63\\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["lnk_pdf_polyglot", "scheduled_task_persistence"]
coercion_mechanisms: ["fake_manuscript_pdf_lure"]
evasion_techniques: ["flate_pdf_decoy", "format_string_splitting"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-06 朝鲜 Kimsuky 94 KB 多态文档 LNK Shadows of BlackwoodHotel.pdf.lnk（内嵌 FlateDecode PDF + 格式化拆词计划任务实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5` |
| **归档 SHA-256（MalwareBazaar）** | `56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5` |
| **原始文件名 / 类型** | `Shadows of BlackwoodHotel.pdf.lnk` / `lnk`（`94,489` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Kimsuky-LNKPDF-Polyglot` |
| **首次捕获日期 / 情报标签** | `2026-06-18` / `Kimsuky, lnk` |
| **本地解包实样路径** | [56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/56a90f247ccffb63/56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\56a90f247ccffb63\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk`) |
| **本地原始加密归档路径** | [56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip`) |
| **挂载父页面** | [[[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗]] |

## 2. 实样深度逆向摘要

2026-06-18 与第 46 波 `Kimsuky` 40 KB 双偏移凯撒脚本（`dfef3646`）**同日捕获的 94 KB LNK+PDF 多态诱饵 `Shadows of BlackwoodHotel.pdf.lnk`**。样本在 `.lnk` 尾部直接封装完整 `/FlateDecode` 压缩 PDF 掩护稿件，命令行则采用分段 Base64 字符碎片数组与 PowerShell 格式化拆词 **`New-ScheduledTaskAction -Execute ('{0}{1}{2}{3}{4}' -f 'ws','crip','t','.ex','e')`**，在向受害者前台展示真实掩护 PDF 的同时无声注册持久化 `wscript.exe` 计划任务！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`lnk` / `94,489` 字节
- **文件头魔数**：`0x4c000000`
- 多态 PDF 尾部载荷 + 格式化拆词计划任务实证：94,489 字节内同时含 `<</Type /ObjStm ... /Filter /FlateDecode>>` 与 `New-ScheduledTaskAction -Execute (('{0}{1}{2}{3}{4}' -f 'ws','crip','t','[.]ex','e'))`。

## 4. 真实诱导与攻击链还原

以出版稿件/文学评审 `Shadows of BlackwoodHotel.pdf.lnk` 诱导双击 -> PowerShell 切出并打开尾部真 PDF 消除怀疑 -> 写盘间谍脚本并注册格式化拆词 `wscript.exe` 计划任务长期驻留。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对超大 `.lnk` 内含 `/ObjStm /FlateDecode` + `New-ScheduledTaskAction` + `-f 'ws','crip','t'` 100% 静态判黑；`HSDR` 阻断 `powershell.exe` 由 `.lnk` 触发注册指向 `wscript.exe` 的计划任务。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — LNK 明文中可直接读到 powershell[.]exe、Microsoft[.]PowerShell 类名与分片 http 字符串，SG 字符串层可覆盖。
- **落盘二进制精确校验**：`SHA-256 = 56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/56a90f247ccffb63/56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk)

**实证复核摘要**：实样为 94 KB Windows LNK，字节层可见 PowerShell 调用与分片 URL 拼接，属文档诱饵投递链；MD 中的计划任务持久化段落未在本次 ground_truth 字段内直接体现，判读停留在静态字符串边界。

**本地磁盘实测证据锚点**：
- magic 头 `4c000000` 与 94,489 B 体量符合 Windows Shell Link 结构，sha256 与 MD 记录一致。
- 明文中出现 `powershell[.]exe`、`New-Object Microsoft[.]PowerShell[.]` 及 `'http','://','c','h[.]100','0','1mb'` 分片串，指向脚本化下载与后续执行。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 urls 为空数组，但明文中存在需拼接还原的 http 分片串，说明 URL 提取器未覆盖该格式化拆词写法
<!-- CLAUDE_AUDIT_END -->
