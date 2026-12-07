---
title: "Windows 2026-11 MeshAgent Sync.bat（Base64 隐藏 PowerShell + 定制 Cookie/UA curl 拉取 + 240 秒延时自毁实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "MeshAgent-RMM-Abuse"
sha256: b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6
first_seen: "2026-11-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b5f636069e9fdffb\\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["encoded-powershell-loader", "lolbin-curl-download"]
coercion_mechanisms: ["sync-utility-masquerade"]
evasion_techniques: ["base64-encodedcommand", "delayed-self-deletion"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 整条链静默执行，无任何交互文案、权限弹窗或用户可见提示，SG 语义层无输入。
- **落盘二进制精确校验**：`SHA-256 = b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b5f636069e9fdffb/b5f636069e9fdffbd31fe0a2327126bd1f3ba0e7f67b58c8c29c8a648d0a65e6.bat)

**实证复核摘要**：明文批处理加 UTF-16LE Base64 EncodedCommand 构成两级隐藏加载，解码可见 deskrelay[.]net 拉取 install.ps1 及 240 秒 ping 延时自删。样本无任何权限诱导或 UI 交互，仅为静默 RMM 投递器，建议改挂投递器子轨道；UA/Cookie 门控与最终载荷性质止于待验证。

**本地磁盘实测证据锚点**：
- 首行 `start "" powershell -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -EncodedCommand`，Base64 解码后可见 $ErrorActionPreference='SilentlyContinue' 与 hxxps://deskrelay[.]net/downloads/install[.]ps1。
- 尾部以 `cmd.exe /c ping -n 240 127.0.0.1 >nul & del /f /q` 实现 240 秒延时自删，全部进程窗口隐藏。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 urls 为空：下载地址以 UTF-16LE Base64 藏于 -EncodedCommand 内，解码后才出现 hxxps://deskrelay[.]net/downloads/install[.]ps1，自动提取器漏检。
- MD 所述定制 UA/Referer/Cookie 反扫描门控在现有字节片段中无法直接核验，仅确认隐藏执行与延时自删。
- 样本为纯静默投递器，无任何权限诱导或提权环节，与 [高危权限诱导] 归类不符。
<!-- CLAUDE_AUDIT_END -->
