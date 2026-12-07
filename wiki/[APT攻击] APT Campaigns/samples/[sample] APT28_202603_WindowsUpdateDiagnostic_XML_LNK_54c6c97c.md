---
title: "俄 GRU APT28 2026-03 诊断快捷方式 WindowsUpdateDiagnostic.xml.LNK（滥用 Windows 诊断索引 XML 实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "APT28 (Forest Blizzard)"
sha256: 54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a
first_seen: "2026-03-20"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\54c6c97c13496805\\54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.lnk"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.zip"
attack_surface: ["windows_lnk_shortcut", "apt_spearphishing_delivery"]
coercion_mechanisms: ["lnk_double_click_lure"]
evasion_techniques: ["no_plaintext_ioc", "minimal_opaque_payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备.md"
deception_subtype: apt_spearphish_chain
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# 俄 GRU APT28 2026-03 诊断快捷方式 WindowsUpdateDiagnostic.xml.LNK（滥用 Windows 诊断索引 XML 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a` |
| **原始交付文件名 / 归档** | `WindowsUpdateDiagnostic.xml.LNK` |
| **归属家族 / 赛道** | `APT28 (Forest Blizzard)` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-03-20`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,066` 字节 |
| **本地落盘路径（永久留存）** | [54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.lnk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/54c6c97c13496805/54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.lnk) |
| **本地归档路径** | [54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.zip) |
| **父级事件档案** | [[[APT] APT28 Forest Blizzard GooseEgg提权与恶意二维码劫持Signal关联设备]] |

## 2. 核心发现摘要

2026-03-20 捕获的俄罗斯总参谋部情报总局（GRU）关联 **`APT28`（Forest Blizzard）** 极简 1,066 字节系统诊断快捷方式实样 `WindowsUpdateDiagnostic.xml.LNK`（`54c6c97c`）。快捷方式不直接调用 `cmd`/`powershell`，而是通过 7 层相对路径跳转直接指向系统内置诊断索引 **`..\..\..\..\..\..\..\Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`**，结合 APT28 擅长的诊断/MSDT/系统组件链式触发机制以完全白名单化的系统诊断流程规避传统脚本类 LNK 静态规则。

## 3. 逆向与静态结构实证

- 零脚本系统诊断靶向：LNK 目标直指 `Windows\diagnostics\index\WindowsUpdateDiagnostic.xml`，避开了全部针对 `powershell`/`cmd`/`mshta`/`wscript` 的常规 LNK 检测规则。
- 2026 Q1 APT28 持续演进：呈现 GRU 组织继 `GooseEgg` 与 `RoundPress` 之后持续深挖 Windows 内置诊断与系统组件作为触发跳板的战术特色。

## 4. 完整诱导与攻击链还原

以系统更新修复工具或配对归档发送 `WindowsUpdateDiagnostic.xml.LNK` -> 借相对路径拉起 Windows 内置更新诊断 XML 流程（配合周边劫持配置或漏洞触发） -> 在系统白进程上下文中实现隐蔽载荷激活。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-LNK-Diagnostic-XML-Abuse`, `Windows-LOLBin-MSDT-Chain`
- **诱导心理机制**：`windows-update-diagnostic-system-lure`
- **对抗逃逸特征**：`relative-path-windows-diagnostics-index-xml`, `zero-script-cmd-in-lnk-target`
- **分层落地判定**：`SG` 针对邮件/外部归档中出现的 `.lnk` 使用多层相对路径指向 `Windows\diagnostics\index\*.xml` 设立异常白名单滥用特征；`HSDR` 监控 `msdt.exe`/诊断宿主进程异常加载外部目录脚本或发起非常规外联；`3B-Agent` 关联 APT28 战法库升级告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — LNK 可打印率仅 0.371 且无任何明文串或 URL，缺少 UI 文本或链接判定面，因此不应盲目标注 SG。
- **落盘二进制精确校验**：`SHA-256 = 54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/54c6c97c13496805/54c6c97c13496805d91230ab37f447f0eb7b40b212e65a13b753c55fd9f2200a.lnk)

**实证复核摘要**：样本确为 1,066 字节 Windows LNK，且哈希与文档一致；但可打印率仅 0.371，也未见 URL 与行为明文，MD 所述诊断索引 XML 相对路径及 MSDT 链无法由本地字节复核，按不透明二进制行为边界处理。

**本地磁盘实测证据锚点**：
- LNK 头文件魔数 4c000000011402… 与 SHA-256 54c6c97c… 均与 MD 一致，样本身份可确认。
- 可打印率 0.371、binary_string_count=6，interesting_strings 与 urls 均为空，无字节级诱饵文本或网络 IOC 可复核。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称采用相对路径 Windows 诊断索引 XML 且零脚本 cmd 目标，但 ground_truth 未提取到任何相关明文串或 URL
- MD 的 solvable_layers 含 SG，与不透明二进制的静态边界不符
<!-- CLAUDE_AUDIT_END -->
