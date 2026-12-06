---
title: "Windows 2026-12 提权载荷脚手架 diag.ps1（冒充诊断日志直拉 GitHub GodPotato V1.20 内存加载 .NET 程序集实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "GodPotato-PrivEsc-PS1"
sha256: "6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810"
first_seen: "2026-12-05"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6acbf599450fdf42\6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-PowerShell-PrivEsc-Loader", "Windows-DotNet-InMemory-AssemblyLoad"]
coercion_mechanisms: ["fake-system-diagnostics-diag-ps1-masquerade"]
evasion_techniques: ["github-releases-white-domain-tool-fetch", "in-memory-clr-assembly-load-test", "programdata-diag-log-staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-12 提权载荷脚手架 diag.ps1（冒充诊断日志直拉 GitHub GodPotato V1.20 内存加载 .NET 程序集实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810` |
| **归档 SHA-256（MalwareBazaar）** | `6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810` |
| **原始文件名 / 类型** | `diag.ps1` / `ps1`（`1,586` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `GodPotato-PrivEsc-PS1` |
| **首次捕获日期 / 情报标签** | `2026-12-05` / `GodPotato, hacktool, opendir, privesc, ps1` |
| **本地解包实样路径** | [6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6acbf599450fdf42/6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6acbf599450fdf42\6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.ps1`) |
| **本地原始加密归档路径** | [6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6acbf599450fdf42d9166e99c7b1dbdd0685e428702c8622cd79f02d7a4ae810.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-12-05 实时捕获的 1,586 字节伪装诊断脚本 **`diag.ps1`**（`GodPotato`）。脚本首先收集 `whoami`、操作系统位数、`PSVersion` 与 `.NET CLR` 版本写入 `C:\ProgramData\diag.log`，随后直接从白域 **GitHub Releases（`hxxps://github[.]com/BeichenDream/GodPotato/releases/download/V1[.]20/`）** 拉取知名 Windows `SeImpersonatePrivilege` 提权工具 **`GodPotato`** 并在内存中探测加载对应 `.NET` 框架版本程序集，展示攻击者在初始落地或诱导执行后借开源白域一键从普通/服务权限跃升至 `NT AUTHORITY\SYSTEM` 的完整衔接。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `1,586` 字节
- **提取网络指标（已去活）**：`hxxps://github[.]com/BeichenDream/GodPotato/releases/download/V1[.]20/`
- GitHub Releases 白域直拉提权工具铁证：`hxxps://github[.]com/BeichenDream/GodPotato/releases/download/V1[.]20/` + 内存加载日志 `sysdll($fw) LOAD_OK`。

## 4. 真实诱导与攻击链还原

取得低权执行或诱导运维执行假诊断脚本 `diag.ps1` -> 探测本机 CLR 版本 -> 从 GitHub 白域拉取 `GodPotato` 内存加载提权至 SYSTEM 全面控制主机。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 对引用 `GodPotato`/`JuicyPotato`/`PrintSpoofer` 等知名提权工具 GitHub Release 链接的 `.ps1` 秒级定黑；`HSDR` 在 PowerShell 反射加载提权程序集并滥用 RPC/DCOM Token 模拟时强阻断。
