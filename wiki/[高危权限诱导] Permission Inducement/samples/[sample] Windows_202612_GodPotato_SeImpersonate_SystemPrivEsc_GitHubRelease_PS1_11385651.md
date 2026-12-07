---
type: sample-analysis
title: "Windows 2026-12 GodPotato（首次入库权限提升载荷）一键提权至 SYSTEM 脚本 gp_mem2.ps1（直连 GitHub 拉取 GodPotato-NET4.exe 滥用 SeImpersonatePrivilege 实样）"
track: "高危权限诱导"
platform: "Windows"
family: "GodPotato-PrivEsc-PS1"
sha256: "11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb"
sample_date: "2026-12-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/11385651008504dc/11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Local-Privilege-Escalation", "Windows-PowerShell-PostExploit"]
coercion_mechanisms: ["post-initial-access-service-account-token-impersonation"]
evasion_techniques: ["legitimate-github-releases-binary-fetch", "seimpersonateprivilege-rpcss-system-escalation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-12 GodPotato（首次入库权限提升载荷）一键提权至 SYSTEM 脚本 gp_mem2.ps1（直连 GitHub 拉取 GodPotato-NET4.exe 滥用 SeImpersonatePrivilege 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`GodPotato-PrivEsc-PS1` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb` |
| **归档 SHA-256（MalwareBazaar）** | `11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb` |
| **原始样本名 / 格式 / 体积** | `gp_mem2.ps1` / `ps1` / `1,476` bytes |
| **捕获时间 / 家族标签** | `2026-12-05` / `GodPotato` |
| **本地解压样本路径（永久留存）** | [11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/11385651008504dc/11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.ps1) |
| **本地原始加密归档（永久留存）** | [11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/11385651008504dcea1a61e2db1f921702b33ce41d054a756e9d4b94badbfceb.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-12-05 实时捕获的 **全库首例本地权限提升武器化脚本 `gp_mem2.ps1`**（1,476 字节，补齐初始权限诱骗后的后渗透提权闭环）。脚本先将当前身份与时间戳记录到 `C:\ProgramData\gp2.log`（`who=$(whoami)`），随即直接从官方 GitHub Releases **`hxxps://github[.]com/BeichenDream/GodPotato/releases/download/V1[.]20/GodPotato-NET4[.]exe`** 下载知名 `GodPotato` 提权工具，滥用 Windows 服务账户的 `SeImpersonatePrivilege` 特权经 RPCSS 模拟令牌瞬间由普通服务/受限账户跃升至最高 **`NT AUTHORITY\SYSTEM`** 权限！

### 实测字节级取证证据
- GitHub 直连拉取 `GodPotato` 提权铁证：`$log='C:\ProgramData\gp2[.]log'`、`who=$(whoami)`、`hxxps://github[.]com/BeichenDream/GodPotato/releases/download/V1[.]20/GodPotato-NET4[.]exe`（1,476 字节）。

## 3. 端到端诱骗与执行链条

初始入侵获取受限/服务账户执行权 -> 运行 `gp_mem2.ps1` 借合法 `github.com` 域名拉取 `GodPotato-NET4.exe` -> 滥用 `SeImpersonatePrivilege` 提权至 SYSTEM 以彻底关闭终端安全软件并横向移动。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对脚本引用 `GodPotato`/`JuicyPotato`/`SweetPotato` 等提权工具 Release 链接 100% 静态判黑；`HSDR` 对非系统进程异常滥用 `SeImpersonatePrivilege` 创建 `NT AUTHORITY\SYSTEM` 令牌子进程秒级阻断。
