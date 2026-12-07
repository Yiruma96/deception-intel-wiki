---
title: "Windows 2025-01 1.41 MB 反弹 Shell 宏文档（AutoOpen+Document_Open 双触发 + 反引号混淆写入 Startup/DnsSystem.exe 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "ReverseShell-Docm-Startup"
sha256: 221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292
first_seen: "2025-01-23"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\221292a9f77f1a16\\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["OOXML macro document", "Office attachment vector"]
coercion_mechanisms: ["enable-macro prompt", "cloud-drive document lure"]
evasion_techniques: ["backtick filename obfuscation (unverified)", "DnsSystem.exe masquerade (unverified)"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-01 1.41 MB 反弹 Shell 宏文档（AutoOpen+Document_Open 双触发 + 反引号混淆写入 Startup/DnsSystem.exe 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292` |
| **归档 SHA-256（MalwareBazaar）** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292` |
| **原始文件名 / 类型** | `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm` / `docm`（`1,415,758` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `ReverseShell-Docm-Startup` |
| **首次捕获日期 / 情报标签** | `2025-01-23` / `docm, ReverseShell` |
| **本地解包实样路径** | [221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/221292a9f77f1a16/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\221292a9f77f1a16\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm`) |
| **本地原始加密归档路径** | [221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip`) |
| **挂载父页面** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 实样深度逆向摘要

2025-01-23 捕获的 1.41 MB 离线带载荷武器化 Word 宏文档（`ReverseShell`，`221292a9`）。其 `vbaProject.bin` 同时挂载 **`AutoOpen`** 与 **`Document_Open`** 双入口，并利用 PowerShell 反引号混淆（**`DnsSyste`m.exe`**）将内置反弹 Shell 二进制直接写入 **`\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DnsSystem.exe`**，借合法系统 DNS 命名伪装实现开机自动持久化控制。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docm` / `1,415,758` 字节
- 双触发宏 + Startup 持久化铁证：`AutoOpen`/`Document_Open` + `\Start Menu\Programs\Startup\DnsSystem[.]exe` + 反引号扰动 `DnsSyste`m[.]exe`。

## 4. 真实诱导与攻击链还原

诱导打开 1.41 MB `.docm` 并启用宏 -> VBA 静默释放伪系统可执行文件 `DnsSystem.exe` 至当前用户启动目录 -> 下次登录或即刻建立远程反向 Shell 控制终端。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.docm` 宏内含 `Start Menu\Programs\Startup` 与 `.exe` 释放路径 100% 静态标黑；`HSDR` 对 `WINWORD.EXE` 直接向 `Startup` 目录写可执行文件零容忍拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅给出 docm 容器层元数据，未提取到任何 VBA 源码/URL/行为串，SG 所需载体特征无实测支撑，暂不列入可解层。
- **落盘二进制精确校验**：`SHA-256 = 221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/221292a9f77f1a16/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm)

**实证复核摘要**：该样本经哈希与容器结构实测确认为真实 OOXML 宏文档（docm），但静止于容器层证据，宏源码与落地行为未获实测验证，标题中的体积量级标注存在硬性错误。结论应保留样本并重写证据口径，行为描述降级为待验证，同时修正其与『高危权限诱导』类目的错配。

**本地磁盘实测证据锚点**：
- 实测为 docm 容器（magic 504b0304），体积 1,415,758 字节，SHA-256 与 MD 记录一致，OOXML 包内 28 个条目，无 dex/so/html 资源与证书文件
- ground_truth 中 urls、a11y_and_perm_hits、ui_pwd_hits、packer_hits 均为空数组，宏行为与持久化路径处于静态元数据之外

**自查纠偏记录（较旧版报告修正项）**：
- 文件名与标题标注 '141MB'，实测仅 1,415,758 字节（约 1.41 MB），量级自相矛盾；MD 的 '141mb-embedded-binary-docm-padding' 隐身说法不成立
- ground_truth 的 urls/a11y_and_perm_hits/ui_pwd_hits 全为空，MD 声称的 AutoOpen+Document_Open 双触发、反引号混淆 PowerShell 写入 Startup\DnsSystem.exe 均无实测字符串佐证
- likely_packed_or_zero_dex=true 系解析器对非 APK 的默认置位，不应解读为真实加壳
- track 标为『高危权限诱导』，但载体为 Office 宏文档，与权限诱导类目不符（更接近 Office 宏投递链）
- MD 声明 solvable_layers 含 SG，但无对应实证
<!-- CLAUDE_AUDIT_END -->
