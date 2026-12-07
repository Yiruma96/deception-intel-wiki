---
type: sample-analysis
title: "Windows 2026-10 Amadey（首次入库高产 Botnet 加载器）仿 Adobe 更新器 adobe-updater.hta（net session 权限探测分流 + sslip.io 裸 IP 域名拉取载荷实样）"
track: "高危权限诱导"
platform: "Windows"
family: "Amadey-AdminCheck-HTA"
sha256: "7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa"
sample_date: "2026-10-20"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7c0706ae79f3245a/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip"
parent_page: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-HTA-MSHTA-Execution", "Botnet-Loader-Delivery"]
coercion_mechanisms: ["fake-adobe-software-updater-windows-setup-lure"]
evasion_techniques: ["net-session-admin-privilege-branching", "sslip-io-dynamic-ip-dns-hosting", "minimized-windows-setup-hta"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-10 Amadey（首次入库高产 Botnet 加载器）仿 Adobe 更新器 adobe-updater.hta（net session 权限探测分流 + sslip.io 裸 IP 域名拉取载荷实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`Amadey-AdminCheck-HTA` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa` |
| **归档 SHA-256（MalwareBazaar）** | `7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa` |
| **原始样本名 / 格式 / 体积** | `adobe-updater.hta` / `hta` / `3,579` bytes |
| **捕获时间 / 家族标签** | `2026-10-20` / `Amadey` |
| **本地解压样本路径（永久留存）** | [7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7c0706ae79f3245a/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta) |
| **本地原始加密归档（永久留存）** | [7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-20 实时捕获的 **全库首例高产僵尸网络分发器 `Amadey`（广泛为 StealC/Lumma/勒索软件提供二级投放）武器化 HTA 实样 `adobe-updater.hta`**（3,479 字节，窗口伪装为最小化 `Windows Setup`）。脚本采用结构清晰的 JScript `hasAdmin()` 函数，运行 `cmd.exe /c net session >nul 2>&1` 零噪音探测当前进程是否具备本地管理员权限并据此分流提权/落地策略，随后从通配 DNS 服务 **`hxxps://31[.]56[.]209[.]167[.]sslip[.]io/ben`** 拉取 `Amadey` 主体建立持久僵尸节点。

### 实测字节级取证证据
- `net session` 权限探针 + `sslip.io` 动态域铁证：`APPLICATIONNAME='Windows Setup' WINDOWSTATE='minimize'`、`shA.Run('cmd[.]exe /c net session >nul 2>&1', 0, true) === 0`、`hxxps://31[.]56[.]209[.]167[.]sslip[.]io/ben`。

## 3. 端到端诱骗与执行链条

通过假 Adobe 更新下载页或 ClickFix 启动 `adobe-updater.hta` -> 静默 `net session` 判断管理员权限 -> 从 `sslip.io` 下载落地 `Amadey` 并持续接收二级窃密/远控任务。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.hta` 含 `net session` 权限探测与 `*.sslip.io` 外链 100% 静态判黑；`HSDR` 阻断 `mshta.exe` 执行 `net session` 后向陌生裸 IP/通配 DNS 下载载荷。
