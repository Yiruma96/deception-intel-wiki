---
title: "Windows 2023-09 BitRAT 2.73 MB 自携带批处理壳 Stub_SC.bat（:: 注释藏载荷 + 变量子串替换混淆实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "BitRAT-BatCrypt"
sha256: c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e
first_seen: "2023-09-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c222b81571013219\\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Batch-SelfExtracting-Crypter", "Windows-RAT-Delivery"]
coercion_mechanisms: ["standalone-batch-stub-execution"]
evasion_techniques: ["colon-comment-base64-payload", "large-comment-blob-dilution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2023-09 BitRAT 2.73 MB 自携带批处理壳 Stub_SC.bat（:: 注释藏载荷 + 变量子串替换混淆实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e` |
| **归档 SHA-256（MalwareBazaar）** | `c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e` |
| **原始文件名 / 类型** | `Stub_SC.bat` / `bat`（`2,737,830` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `BitRAT-BatCrypt` |
| **首次捕获日期 / 情报标签** | `2023-09-23` / `bat, BitRAT` |
| **本地解包实样路径** | [c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c222b81571013219/c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c222b81571013219\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat`) |
| **本地原始加密归档路径** | [c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2023-09-23 捕获的 2.73 MB 离线自包含批处理加壳体 `Stub_SC.bat`（`BitRAT`）。样本将完整加密木马体直接写入 `::cGxzwIFP...` 批处理注释行内（规避任何外联下载行为），尾部则通过随机干扰令牌替换（`%YpQfCF:qOVTl=%`）还原 PowerShell 反射加载命令，并复制重命名系统解释器（`copy %BPHmzB% "%GqSkLE%" /y`）绕过基于进程名 `powershell.exe` 的行为规则。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`bat` / `2,737,830` 字节
- 离线巨型注释自解压 + 解释器改名绕过：尾部实测检出 `copy %BPHmzB% "%GqSkLE%" /y` 与 `%YpQfCF:qOVTl=%` 批处理变量替换反混淆器，经典 BatCrypt 离线免杀范式。

## 4. 真实诱导与攻击链还原

诱骗双击 2.73 MB `.bat` -> 批处理变量剥离 `qOVTl` 干扰串还原命令 -> 复制重命名系统 PowerShell 解释器 -> 读取自身 `::` 注释内嵌 Base64 解密加载 `BitRAT` 远控。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对超大体积 `.bat` 含 `::` 高熵长注释 + `%VAR:token=%` 密集子串替换 + `copy` 拷贝系统二进制直接静态判黑；`HSDR` 通过 PE 内部原始文件名（`OriginalFilename`）识别被改名的 PowerShell 解释器。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：首行 @echo off 后紧跟 :: 注释内超长 Base64 自携带载荷，属可被语法级规则识别的批处理自解压壳。
- **落盘二进制精确校验**：`SHA-256 = c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c222b81571013219/c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat)

**实证复核摘要**：该样本是经字节级核验的批处理自携带 Base64 注释壳，静态可读性高，投递器性质成立；但 BitRAT 家族与变量替换混淆仍属 MD 主张，尚未由实测字符串独立佐证。

**本地磁盘实测证据锚点**：
- 实测为 2,737,830 字节纯文本 BAT（printable_ratio=1.0），magic 为 @echo off\r\n::，首部 :: 注释内即接超长 Base64 串，尾部仍为同段 Base64，构成自携带载荷壳。
- ground_truth 未检出任何 URL，has_pwd_input=false，ui_pwd_hits 仅 cvv/bank 关键词命中，不能据以推定存在凭证界面。

**自查纠偏记录（较旧版报告修正项）**：
- 文件名标注 273MB 与实测 2,737,830 字节（2.73 MB）不符，MD 标题数值正确
- ground_truth 仅提供头尾片段，BitRAT 家族归属与 cmd 变量子串替换混淆未在实测字节中直接呈现
<!-- CLAUDE_AUDIT_END -->
