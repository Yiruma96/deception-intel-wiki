---
title: "Windows 2026-11 AveMaria / WarzoneRAT 工程化加载器 PS Secure Loader v2（B64->AES-CBC->GZip->SHA256 校验实样）"
type: sample_analysis
track: 其他用户行为诱骗
platform: Windows
family: "AveMariaRAT (WarzoneRAT)"
sha256: b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b
first_seen: "2026-11-18"
source_pool: live_malwarebazaar
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b8219fa87e29f0e6\\b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip"
attack_surface: ["Windows-PowerShell-fileless-loader", "staged-credential-RAT-delivery"]
coercion_mechanisms: ["no-visible-lure-silent-execution"]
evasion_techniques: ["b64-aes-cbc-pkcs7-gzip-pipeline", "sha256-integrity-check-pre-decompress", "ScriptBlock::Create-in-memory-exec"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 AveMaria / WarzoneRAT 工程化加载器 PS Secure Loader v2（B64->AES-CBC->GZip->SHA256 校验实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b` |
| **原始交付文件名 / 归档** | `b8219fa87e29f0e6.ps1` |
| **归属家族 / 赛道** | `AveMariaRAT (WarzoneRAT)` / **密码框诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-18`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `216,080` 字节 |
| **本地落盘路径（永久留存）** | [b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b8219fa87e29f0e6/b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.ps1) |
| **本地归档路径** | [b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.zip) |
| **父级事件档案** | [[[事件] LokiBot 结合LLM生成HTML-JS附件老牌凭据窃密木马]] |

## 2. 核心发现摘要

2026-11-18 捕获的 **`AveMariaRAT`（WarzoneRAT）** 211 KB 现代工程化 PowerShell 加载器（`b8219fa8`）。脚本顶部赫然保留宛如正规软件工程文档的架构注释 **`# PS Secure Loader v2 - Layered Engine | Pipeline (runtime): B64 -> AES-CBC/PKCS7 -> GZip -> ScriptBlock | Integrity: SHA-256 over the COMPRESSED plaintext (pre-decompress)`**，运行时依次完成 Base64 解码、AES-CBC 解密、解压前 SHA-256 完整性防篡改校验、GZip 解压与 `[ScriptBlock]::Create($plain)` 无文件执行，凸显 2026 年商业免杀加载器向“高工程可读性 + 多层标准加密 + 完整性自检”演进的新趋势。

## 3. 逆向与静态结构实证

- 白盒自述式现代加密流水线：明文注释精确声明四层解码链（`B64 -> AES-CBC/PKCS7 -> GZip -> ScriptBlock`）与预解压 SHA-256 校验，摒弃了传统乱码混淆，转为靠强对称加密彻底隐藏底层 `AveMariaRAT` 载荷。
- 全凭据窃取目标：`AveMariaRAT` 内置 Chrome/Firefox/Edge/Outlook/Foxmail 凭据窃取器与 UAC 绕过模块。

## 4. 完整诱导与攻击链还原

前置文档或 ClickFix 触发 211 KB `.ps1` -> 内存依次解码解密并校验 SHA-256 -> `[ScriptBlock]::Create` 无文件拉起 `AveMariaRAT` 窃取全机邮件与浏览器密码并建立远控。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `3B-Agent`
- **攻击面标签**：`Windows-PowerShell-Fileless-Loader`, `Windows-Credential-RAT-Chain`
- **诱导心理机制**：`staged-stealer-rat-loader`
- **对抗逃逸特征**：`b64-aes-cbc-pkcs7-gzip-pipeline`, `pre-decompress-sha256-integrity-check`, `scriptblock-create-fileless-exec`, `llm-documented-loader-header`
- **分层落地判定**：`SG` 针对 `.ps1` 结合超长 Base64 + `AES-CBC` + `GZipStream` + `[ScriptBlock]::Create` 设立标准加密壳规则；`HSDR` 在 AMSI 捕获 `ScriptBlock::Create` 解密后明文脚本并阻断其注入/读取浏览器密码库。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 明文仅有加载器骨架（B64 blob + AES 解密 + GZip + ScriptBlock），真实家族行为与 C2 全在 AES-CBC 密文块内，SG 静态层无法据实判定行为，故剔除。
- **落盘二进制精确校验**：`SHA-256 = b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b8219fa87e29f0e6/b8219fa87e29f0e66618cfd3265970bbbea67ca0ee120924eee6ad739ec2341b.ps1)

**实证复核摘要**：该样本是一个工程化的 PowerShell 内存加载器：明文段仅暴露 B64 密文块、AES-CBC/PKCS7 解密、GZip 解压、解压前 SHA-256 完整性校验与 ScriptBlock 内存执行五段骨架，真实载荷完全封装于 AES 密文内，静态侧无法据实确认其家族（AveMaria/WarzoneRAT）与 C2。端侧检测在此仅能停留在“加密脚本加载器 + 无文件执行”的行为边界，不存在任何假密码弹窗或网页登录框类 UI 诱骗要素，故不应保留在“密码框诱导”子赛道，应改归后台静默投递类加载器。对各层可解性的诚实结论是：静态字节层不成立，需依赖 HSDR 运行时解密行为与 3B-Agent 行为链。

**本地磁盘实测证据锚点**：
- 文件头明文自述 `# PS Secure Loader v2 - Layered Engine`，管线为 `B64 -> AES-CBC/PKCS7 -> GZip -> ScriptBlock`，并声明对“解压前压缩明文”做 SHA-256 完整性校验
- 尾部明文为五阶段执行流程：`[5/5] Executing ScriptBlock[...]` 后以 `[ScriptBlock]::Create($plain)` 加 `& $sb` 内存内执行，属无文件落地执行链
- 实测 216,080 字节，SHA-256 与文件名一致；`urls` 为空、`has_pwd_input` 为 false，静态可见部分不含任何密码框/网页登录框 UI

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将样本归因为 AveMariaRAT(WarzoneRAT)，但 ground_truth 每次出现的明文均为通用加密加载器，无任何家族/C2 字节证据可支撑该归因
- 原 MD 标注 solvable_layers 含 SG，与本样本载荷全加密、无明文行为字符串的实测边界不符
- ground_truth 中 urls 为空、has_pwd_input=false，原报告若列出 C2/家族 IOC 均为未经本地字节验证的延续结论
<!-- CLAUDE_AUDIT_END -->
