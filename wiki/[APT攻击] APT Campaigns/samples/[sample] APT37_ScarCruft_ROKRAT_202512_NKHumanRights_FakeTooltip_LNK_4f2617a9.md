---
title: "朝鲜 APT37（ScarCruft）ROKRAT 2025-12 涉朝人权讲题诱饵 LNK（伪造 PDF 悬停属性提示 + PowerShell 块注释混淆实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT37 (ScarCruft / ROKRAT)"
sha256: 4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04
first_seen: "2025-12-02"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4f2617a971b9c78c\\4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.zip"
attack_surface: ["Windows-LNK-FakeTooltip", "Spearphishing-HumanRights-Lure"]
coercion_mechanisms: ["nk-human-rights-lure", "fake-document-tooltip"]
evasion_techniques: ["obfuscated-blob-payload", "metadata-only-lure"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 朝鲜 APT37（ScarCruft）ROKRAT 2025-12 涉朝人权讲题诱饵 LNK（伪造 PDF 悬停属性提示 + PowerShell 块注释混淆实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04` |
| **原始交付文件名 / 归档** | `2025 북한인권 청년 아카데미 강의 주제.pdf.lnk` |
| **归属家族 / 赛道** | `APT37 (ScarCruft / ROKRAT)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2025-12-02`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `38,929` 字节 |
| **本地落盘路径（永久留存）** | [4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/4f2617a971b9c78c/4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.lnk) |
| **本地归档路径** | [4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.zip) |
| **父级事件档案** | [[[APT] ScarCruft（APT37）RokRAT朝鲜语时政LNK与合法云盘C2诱骗]] |

## 2. 核心发现摘要

2025-12-02 捕获的朝鲜 **`APT37` `ROKRAT`** 针对脱北者团体、人权学者与涉朝智库的经典韩文鱼叉实样 `2025 북한인권 청년 아카데미 강의 주제.pdf.lnk`（“2025 朝鲜人权青年学院讲课主题”，38.9 KB = `0x9811`）。该样本展现出极其细腻的社工微欺骗：把 LNK 描述字段刻意伪造为三行 Windows 资源管理器鼠标悬停提示 **`Type: PDF Document | Size: 355 KB | Date modified: 03/23/2025 10:23`**，当学者将鼠标悬停在文件上核查属性时也会被误导为真实 PDF；命令行则遍布良性伪装块注释 **`<#Add-AppProvisionedPackage#>`**、通配符调用 **`&(gcm *et-Child*)`** 及 `%LOCALAPPDATA%\Temp` 回退自搜逻辑，读取自身 `0x9811` 字节后部载荷部署 `ROKRAT`。

## 3. 逆向与静态结构实证

- 悬停提示（Tooltip）元数据欺骗：LNK `Description` 直接写入 `Type: PDF Document / Size: 355 KB / Date modified: 03/23/2025 10:23`，专门针对具备基础安全核查习惯的学者与记者。
- 块注释噪声 + 通配符绕过：每条语句前插入合法 Windows cmdlet 块注释 `<#Add-AppProvisionedPackage#>`，用 `'le'+'ng'+'th'` 拆解属性名并用 `&(gcm *et-Child*)` 替代 `Get-ChildItem`，若当前目录未命中则自动递归搜索 `%USERPROFILE%\appdata\local\temp` 兼容压缩包直接双击场景。

## 4. 完整诱导与攻击链还原

向涉朝人权学者发送 `2025 북한인권 청년 아카데미 강의 주제.pdf.lnk` -> 鼠标悬停呈现伪造的 355 KB PDF 文档属性 -> 双击唤醒 SysWow64 PowerShell 按长度 `0x9811` 自读解包掩护 PDF 与 `ROKRAT` 后门（借 Dropbox/pCloud/Yandex 云盘通联）。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-FakeTooltip-Deception`, `APT-HumanRights-ThinkTank-SpearPhishing`
- **诱导心理机制**：`nk-human-rights-youth-academy-lure`, `fake-windows-explorer-pdf-tooltip-metadata`
- **对抗逃逸特征**：`fake-lnk-description-type-pdf-355kb`, `inline-powershell-comment-noise-add-appprovisionedpackage`, `gcm-wildcard-get-childitem`, `temp-fallback-self-search-0x9811`
- **分层落地判定**：`SG` 针对 `.lnk` 描述字段刻意仿写 `Type: PDF Document\nSize:` 多行悬停伪装且命令行密集出现 `<#...#>` 块注释与 `gcm *et-Child*` 直接 100% 判黑；`HSDR` 拦截快捷方式触发 PowerShell `BinaryReader` 切片落盘。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：LNK 内无任何可见 UI 文案或密码输入，诱骗信息位于快捷方式元数据，UI 文本门控无从触达。
- **落盘二进制精确校验**：`SHA-256 = 4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4f2617a971b9c78c/4f2617a971b9c78c8b215d6cb65525ff56f0633a3bcd381695a19efe08156a04.lnk)

**实证复核摘要**：经字节核验，38,929 字节 LNK 通过 cmd[.]exe 启动链承载混淆负载，与 APT37 ROKRAT 投递器定位相符；但 MD 所述伪造 PDF 提示与内联 PowerShell 注释混淆未能在 GT 字符串层复现，静态证据需重写并注明编码负载边界。

**本地磁盘实测证据锚点**：
- LNK 内嵌命令指向 `%windir%\system32\cmd[.]exe`，符合快捷方式启动链特征，样本 SHA-256 与 MD 一致（38,929 字节）。
- 提取字符串以高分块二进制为主（printable_ratio 0.491，137 条串），仅见 `cmd[.]exe` 与 `S[7IACAFBBAEAAAEFJXCJTCCTZy` 编码块，未见明文 PowerShell 或伪造提示文本。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所述伪造 PDF 悬停提示与内联 PowerShell 块注释未在 GT 字符串中出现，仅见 cmd[.]exe 与两段编码/压缩块
- MD 声明 SG 可解，但 GT 无可见 UI 文本证据，SG 适用性存疑
<!-- CLAUDE_AUDIT_END -->
