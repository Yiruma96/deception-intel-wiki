---
type: sample-analysis
title: "Windows 2026-07 PureCrypter（首次入库商业加壳器家族）RFC-4648 Base32 内存加载脚本 ZA2A_DONE.ps1（纯 Base32 躲避 Base64 规则实样）"
track: "高危权限诱导"
platform: "Windows"
family: "PureCrypter-Base32-PS1"
sha256: "81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c"
sample_date: "2026-07-12"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/81e6bc9a79e4234f/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/81e6bc9a79e4234febec3a7aeea430d57c9edf46c670d26997e61bb3ef5aa32c.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-PowerShell-Crypter", "Commercial-Crypter-MaaS"]
coercion_mechanisms: ["staged-loader-or-clickfix-powershell-exec"]
evasion_techniques: ["rfc4648-base32-alphabet-base64-rule-bypass", "memory-staged-purecrypter-loader"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
