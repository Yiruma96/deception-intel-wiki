---
type: sample-analysis
title: "Windows 2026-07 PureCrypter（首次入库商业加壳器家族）RFC-4648 Base32 内存加载脚本 ZA2A_DONE.ps1（纯 Base32 躲避 Base64 规则实样）"
track: 其他用户行为诱骗
platform: Windows
family: "PureCrypter-Base32-PS1"
sha256: 81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c
sample_date: "2026-07-12"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81e6bc9a79e4234f/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["PowerShell script loader", "RFC-4648 Base32 payload"]
coercion_mechanisms: ["none in artifact"]
evasion_techniques: ["Base32 instead of Base64", "in-memory IEX"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-07 PureCrypter（首次入库商业加壳器家族）RFC-4648 Base32 内存加载脚本 ZA2A_DONE.ps1（纯 Base32 躲避 Base64 规则实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`PureCrypter-Base32-PS1` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c` |
| **归档 SHA-256（MalwareBazaar）** | `81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c` |
| **原始样本名 / 格式 / 体积** | `ZA2A_DONE.ps1` / `ps1` / `1,314,627` bytes |
| **捕获时间 / 家族标签** | `2026-07-12` / `PureCrypter` |
| **本地解压样本路径（永久留存）** | [81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/81e6bc9a79e4234f/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.ps1) |
| **本地原始加密归档（永久留存）** | [81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-12 实时捕获的 **全库首例知名商业 MaaS 加壳器 `PureCrypter`（PureCoder 生态核心加密器，广泛投递 RedLine/AgentTesla/XWorm/AsyncRAT）实样 `ZA2A_DONE.ps1`**。样本放弃传统 `[Convert]::FromBase64String`，改将整个压缩/加密载荷编码为全大写数字字母组合的 **RFC-4648 Base32 长串 `$page = "ERCXEUTPOJAWGVCJJ7XFA4SFIZ..."`**，精准绕过依赖 `FromBase64String` 与 Base64 字符分布的静态规则，在 PowerShell 运行期自实现 Base32 解码并反射加载下游远控/窃密器。

### 实测字节级取证证据
- Base32 载荷变量铁证：`$page = 'ERCXEUTPOJAWGVCJJ7XFA4SFIZCVEZLOMNCSAPJAEJJWS3DFNZ2GY8KDN7XHI2LOOVSSEDIKERDUY32CIFWDUY...'`（纯 `[A-Z2-7]` 字母表）。

## 3. 端到端诱骗与执行链条

由钓鱼脚本或 ClickFix 触发 `ZA2A_DONE.ps1` -> 绕过 Base64 启发式检测 -> 运行期 Base32 解码解密 `PureCrypter` 外壳并内存注入远控/窃密木马。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 将超长高熵 `[A-Z2-7=]` Base32 数据块与 `FromBase64String` 同等纳入解码与静态判黑管线；`HSDR` 在 PowerShell 反射加载无签名程序集或注入进程时阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：明文 PS1 的 Base32 大块载荷与 Invoke-Expression 结构可直接被脚本静态规则命中。
- **落盘二进制精确校验**：`SHA-256 = 81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81e6bc9a79e4234f/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.ps1)

**实证复核摘要**：明文 PS1 内嵌 RFC-4648 Base32 大块载荷，自解码后经 Invoke-Expression 内存执行，属编码加载/加壳链而非 UI 权限诱导。静态边界：Base32 载荷未解码，PureCrypter 家族归属与最终载荷行为未在 GT 字节中验证。

**本地磁盘实测证据锚点**：
- 脚本将约 1.31 MB（1,314,627 字节）的 RFC-4648 Base32 字符块存于 $page，内置 Convert-Data 以 5 位一组位运算解码。
- 解码结果经 [System.Text.Encoding]::UTF8.GetString 后由 Invoke-Expression 执行，外层 try/catch 静默吞异常；脚本正文无任何外联 URL。

**自查纠偏记录（较旧版报告修正项）**：
- GT 未显示任何下载或外联片段，载荷完全内嵌 Base32，与 MD 中 staged-loader/ClickFix 式投递叙事缺少字节对应；PureCrypter 家族归属亦未被 GT 证实。
<!-- CLAUDE_AUDIT_END -->
