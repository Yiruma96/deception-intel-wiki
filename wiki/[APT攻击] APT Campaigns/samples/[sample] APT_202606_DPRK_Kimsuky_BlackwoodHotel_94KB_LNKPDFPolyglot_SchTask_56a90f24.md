---
title: "APT 2026-06 朝鲜 Kimsuky 94 KB 多态文档 LNK Shadows of BlackwoodHotel.pdf.lnk（内嵌 FlateDecode PDF + 格式化拆词计划任务实样）"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "Kimsuky-LNKPDF-Polyglot"
sha256: "56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5"
first_seen: "2026-06-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\56a90f247ccffb63\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.lnk"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip"
parent_page: "[APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗.md"
attack_surface: ["Windows-LNK-PDF-Polyglot", "Windows-ScheduledTask-WScript-Persistence"]
coercion_mechanisms: ["novel-manuscript-blackwood-hotel-pdf-double-ext-lure"]
evasion_techniques: ["94kb-lnk-embedded-flatedecode-pdf-decoy", "powershell-format-string-wscript-exe-splitting", "new-scheduledtaskaction-persistence"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
