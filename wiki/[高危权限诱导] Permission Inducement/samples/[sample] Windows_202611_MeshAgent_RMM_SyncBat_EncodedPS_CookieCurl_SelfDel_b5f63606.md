---
title: "Windows 2026-11 MeshAgent Sync.bat（Base64 隐藏 PowerShell + 定制 Cookie/UA curl 拉取 + 240 秒延时自毁实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "MeshAgent-RMM-Abuse"
sha256: "b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6"
first_seen: "2026-11-15"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b5f636069e9fdffb\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-OpenSource-RMM-Abuse", "Windows-Batch-EncodedPowerShell"]
coercion_mechanisms: ["generic-sync-utility-masquerade"]
evasion_techniques: ["utf16le-base64-encodedcommand", "anti-scanner-custom-ua-referer-cookie-gate", "system32-curl-lolbin-download", "240s-delayed-ping-self-deletion"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 MeshAgent Sync.bat（Base64 隐藏 PowerShell + 定制 Cookie/UA curl 拉取 + 240 秒延时自毁实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6` |
| **归档 SHA-256（MalwareBazaar）** | `b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6` |
| **原始文件名 / 类型** | `Sync.bat` / `bat`（`3,791` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `MeshAgent-RMM-Abuse` |
| **首次捕获日期 / 情报标签** | `2026-11-15` / `bat, MeshAgent` |
| **本地解包实样路径** | [b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b5f636069e9fdffb/b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\b5f636069e9fdffb\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat`) |
| **本地原始加密归档路径** | [b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2026-11-15 捕获的另一支工业化 **`MeshAgent` 投放链 `Sync.bat`**（3,791 字节）。解码其 `-EncodedCommand`（UTF-16LE Base64）可见，攻击者为规避自动化沙箱与爬虫探测，调用系统内置 `System32\curl.exe` 并强制携带特定 **`User-Agent: RelaySetup/1.0 (Windows; x64)`**、**`Referer: hxxps://deskrelay[.]net/downloads`** 及 **`Cookie: dr_dl=82f6a1267e29834c86691186ee1841a6`** 校验令牌，从双备中继 `deskrelay[.]net` / `relay[.]deskrelay[.]net` 拉取 `install[.]ps1` 至随机 GUID 临时名，并启动后台 `ping -n 240 127.0.0.1 >nul & del /f /q` 在 4 分钟后擦除落盘脚本。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`bat` / `3,791` 字节
- **关键脚本/指令命中**：`powershell`
- 完整 Base64 解码实证：目标 URL `@('hxxps://deskrelay[.]net/downloads/install[.]ps1','hxxps://relay[.]deskrelay[.]net/downloads/install[.]ps1')`，强绑定 `UA`/`Referer`/`Cookie` 三重反爬虫门控。
- 延时无痕自毁：以隐藏 `cmd.exe /c ping -n 240 127.0.0.1 >nul & del /f /q` 延迟清除随机命名临时 `.ps1`，对抗事后取证。

## 4. 真实诱导与攻击链还原

诱骗运行伪装同步工具 `Sync.bat` -> 隐藏窗口解码运行 PowerShell -> 携定制 UA/Cookie 通过 `curl.exe` 下载并部署 MeshAgent -> 240 秒后自动删除临时安装脚本。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解码 `-EncodedCommand` 后直接命中“系统 `curl.exe` 携静态 Cookie 下载 `.ps1` 至 `%TEMP%` + 延时自删”；`HSDR` 阻断由未知 `.bat` 派生隐藏 PowerShell 落地远控服务。
