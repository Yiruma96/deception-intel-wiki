---
type: sample-analysis
title: "Windows 2025-11 南亚 Bitter（T-APT-17）Word 全局模板持久化实样 Normal.dotm（vbaData.xml eventDocOpen 劫持所有新建/打开 Word 文档触发 Call Shell 实样）"
track: "APT攻击"
platform: "Windows"
family: "Bitter-NormalDotm-Persistence"
sha256: "a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4"
sample_date: "2025-11-07"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a39a26838e6bc265/a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.zip"
parent_page: "[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵.md"
attack_surface: ["Windows-Office-GlobalTemplate-Persistence", "APT-Persistent-Macro-Backdoor"]
coercion_mechanisms: ["office-normal-dotm-silent-template-replacement"]
evasion_techniques: ["normal-dotm-global-template-hijack", "vbadata-eventdocopen-universal-trigger"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2025-11 南亚 Bitter（T-APT-17）Word 全局模板持久化实样 Normal.dotm（vbaData.xml eventDocOpen 劫持所有新建/打开 Word 文档触发 Call Shell 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Bitter-NormalDotm-Persistence` | 关联事件页：[[[APT] Bitter（T-APT-17）假驻华使馆邀请RAR内嵌CHM与Excel漏洞诱饵]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4` |
| **归档 SHA-256（MalwareBazaar）** | `a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4` |
| **原始样本名 / 格式 / 体积** | `Normal.dotm` / `doc` / `20,403` bytes |
| **捕获时间 / 家族标签** | `2025-11-07` / `Bitter` |
| **本地解压样本路径（永久留存）** | [a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a39a26838e6bc265/a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.doc) |
| **本地原始加密归档（永久留存）** | [a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a39a26838e6bc26502ff0b562a3a098d55c5ad5b6daf4405469ce5e11f2192a4.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-11-07 实时捕获的 **南亚国家背景组织 `Bitter`（T-APT-17）高隐蔽 Office 全局模板持久化武器 `Normal.dotm`**（补齐常规计划任务/注册表之外的 MITRE `T1137.001` Office 模板持久化实样）。解包 OOXML 结构可见其内嵌 `word/vbaProject.bin`（直接检出 `Document_Open`、`Call Shell`、`objShell`）与 `word/vbaData.xml`（显式注册 `<wne:docEvents><wne:eventDocOpen/></wne:docEvents>`）：一旦被初始载荷写入 `%APPDATA%\Microsoft\Templates\Normal.dotm`，此后受害者**每打开任意一份完全正常的 Word 文档，都会在受信任模板上下文下静默触发 `Bitter` 宏后门复活！**

### 实测字节级取证证据
- `Normal.dotm` 全局触发事件与宏铁证：`word/vbaData.xml` 注册 `<wne:docEvents><wne:eventDocOpen/></wne:docEvents>`，`word/vbaProject.bin` 检出 `Document_Open`、`Call Shell(`、`objShell`。

## 3. 端到端诱骗与执行链条

初始鱼叉（CHM/Excel/LNK）入侵后静默替换受害者 `%APPDATA%\Microsoft\Templates\Normal.dotm` -> 用户日常打开任何良性 Word 文件均自动激活 `eventDocOpen` -> 经 `Call Shell` 持续拉起 `Bitter` 间谍载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 校验 `%APPDATA%\Microsoft\Templates\Normal.dotm` 完整性，凡新植入 `vbaProject.bin` 含 `Call Shell`+`eventDocOpen` 立即告警；`HSDR` 对非 `WINWORD.EXE` 进程覆写 `Normal.dotm` 以及 `Normal.dotm` 宏派生子进程零容忍阻断。
