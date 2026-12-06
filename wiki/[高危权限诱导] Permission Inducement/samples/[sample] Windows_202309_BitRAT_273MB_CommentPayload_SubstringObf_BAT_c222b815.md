---
title: "Windows 2023-09 BitRAT 2.73 MB 自携带批处理壳 Stub_SC.bat（:: 注释藏载荷 + 变量子串替换混淆实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "BitRAT-BatCrypt"
sha256: "c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e"
first_seen: "2023-09-23"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c222b81571013219\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c222b81571013219fd99f7ca5fefa350d6aabd28b03bbc819048a67570db274e.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Batch-SelfExtracting-Crypter", "Windows-RAT-Delivery"]
coercion_mechanisms: ["standalone-batch-stub-execution"]
evasion_techniques: ["273mb-batch-colon-comment-base64-payload", "cmd-env-substring-replacement-obfuscation", "self-copy-renamed-interpreter-evasion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
