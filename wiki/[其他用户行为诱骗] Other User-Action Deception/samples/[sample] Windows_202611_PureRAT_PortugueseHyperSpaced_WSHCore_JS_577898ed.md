---
title: "Windows 2026-11 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js（UTF-16LE 字符插空 + 伪分布式内核头实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "PureRAT-Portuguese-WSH-JS"
sha256: 577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03
first_seen: "2026-11-10"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\577898ede66159f9\\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["wsh-jscript-loader"]
coercion_mechanisms: ["archive-script-execution"]
evasion_techniques: ["utf16le-encoding", "character-spacing-obfuscation"]
solvable_layers: ["HSDR"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js（UTF-16LE 字符插空 + 伪分布式内核头实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03` |
| **归档 SHA-256（MalwareBazaar）** | `577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03` |
| **原始文件名 / 类型** | `meerda507312.js` / `js`（`712,626` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `PureRAT-Portuguese-WSH-JS` |
| **首次捕获日期 / 情报标签** | `2026-11-10` / `js, PureRAT` |
| **本地解包实样路径** | [577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/577898ede66159f9/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\577898ede66159f9\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js`) |
| **本地原始加密归档路径** | [577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-11-10 实时捕获的巴西/葡语黑产圈 **`PureRAT`（PureHVNC 家族）** JScript 加载器 `meerda507312.js`。样本采用 UTF-16LE 宽字符编码，并在顶部用葡萄牙语高调宣称 **`MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPACADO (WSH / CORE) Versao: 9.2.1-H`**（“超间距分布式处理模块 WSH 内核 v9.2.1-H”），借宽字符与超额空白符拉大脚本结构间距规避固定窗口字节特征，释放具备隐蔽桌面的 `PureRAT`。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`js` / `712,626` 字节
- 葡语定制 WSH 混淆框架版本指纹：明文暴露 `MODULO DE PROCESSAMENTO DISTRIBUIDO E HIPER-ESPACADO (WSH / CORE) Versao: 9.2.1-H`，说明为面向拉美/巴西团伙持续迭代至 9.2.1 的专用免杀框架。

## 4. 真实诱导与攻击链还原

经拉美钓鱼邮件或假文档归档诱导双击 `meerda507312.js` -> `wscript.exe` 解析 UTF-16LE 超间距脚本 -> 内存加载 `PureRAT` 实现远程桌面接管与凭据盗取。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 归一化 UTF-16 编码并压缩冗余空白后提取真实 WSH 执行流静态判黑；`HSDR` 阻断 `wscript.exe` 注入远程线程与落地远控体。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 脚本经 UTF-16LE 双字节与字符插空混淆，未提取到任何可读文案或行为串，SG 语义层不可用。
- **落盘二进制精确校验**：`SHA-256 = 577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/577898ede66159f9/577898ede66159f93121efdb7883a25fa982a99ce690a8ab6d1aaf737eb3fb03.js)

**实证复核摘要**：确认该文件为 712 KB 的 UTF-16LE JavaScript，采用逐字符插空的超间距混淆，属可解码但不可直读的文本载荷。在未做编码归一化与去插空前，其 RAT 加载行为与家族归属均为待验证假设，静态证据止于编码与混淆层。

**本地磁盘实测证据锚点**：
- 实测 712,626 B，BOM 为 FF FE，正文以 UTF-16LE 存储，`/*` 注释头与回车换行均呈双字节（2f00 2a00 2a00 0d00 0a00），导致可打印率仅 0.497。
- 字符间插入空格（20 00）形成超间距混淆，自动提取器未得到任何 URL、API 或行为串。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 urls、interesting_strings 与 binary_string_count 均为 0，MD 所述 PureRAT 加载行为与葡语分布式内核头无法由实测字节确认。
- printable_ratio 0.497 系 UTF-16LE 双字节编码与 20 00 插空所致，文件实为文本脚本而非不透明二进制，但编码未归一化前行为串不可见。
- 已确认的仅是超间距混淆手法，家族归属（PureRAT）属待验证假设。
<!-- CLAUDE_AUDIT_END -->
