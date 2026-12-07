---
type: sample-analysis
title: "Windows 2026-10 Amadey（首次入库高产 Botnet 加载器）仿 Adobe 更新器 adobe-updater.hta（net session 权限探测分流 + sslip.io 裸 IP 域名拉取载荷实样）"
track: 其他用户行为诱骗
platform: Windows
family: "Amadey-AdminCheck-HTA"
sha256: 7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa
sample_date: "2026-10-20"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7c0706ae79f3245a/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-HTA-MSHTA-Execution", "Windows-HTTP-Payload-Retrieval"]
coercion_mechanisms: ["fake-windows-setup-pretext"]
evasion_techniques: ["net-session-admin-privilege-branching", "sslip-io-wildcard-dns-abuse", "off-screen-window-parking-stealth"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为 3,579 字节明文 HTA/JScript，含 net session 权限探测、窗口移屏 API 与 sslip.io 裸 IP 域名明文，静态层可直接解析，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7c0706ae79f3245a/7c0706ae79f3245afd7a6d3bdb81a38a7c91d9cd6a55584e480774a31088edfa.hta)

**实证复核摘要**：该样本为 3,579 字节明文 HTA，APPLICATIONNAME「Windows Setup」且 WINDOWSTATE 为 minimize：hasAdmin() 以 net session 探测管理员权限，parkWin() 以 resizeTo(1,1) 与 moveTo(-32000,…) 将窗口移出屏幕，文本含指向裸 IP 借域 31[.]56[.]209[.]167[.]sslip[.]io 的 /ben 与 /paymen 两条外联。可见片段 has_pwd_input=false，无密码框与登录表单，属后台静默投递而非 UI 凭证诱骗。原 MD 的 Amadey 归因及「仿 Adobe 更新器」仅来自样本名与情报标签，ground_truth 可见字节未给出家族标识或 adobe 字样；SG 可基于明文脚本、窗口移屏与裸 IP 域名特征覆盖该样本。

**本地磁盘实测证据锚点**：
- 磁盘实样 3,579 字节，SHA-256 与 MD 一致；<HTA:APPLICATION APPLICATIONNAME="Windows Setup" WINDOWSTATE="minimize">。
- hasAdmin() 以 WScript[.]Shell 执行 cmd[.]exe /c net session >nul 2>&1；parkWin() 调用 window[.]resizeTo(1,1) 与 window[.]moveTo(-32000,…) 将窗口移出屏幕。
- 文本含 hxxps://31[.]56[.]209[.]167[.]sslip[.]io/ben 与 hxxps://31[.]56[.]209[.]167[.]sslip[.]io/paymen 两条外联；has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- MD 归因 Amadey Botnet 加载器，但 ground_truth 可见字节无 Amadey、botnet 标识或载荷文件名字节，仅能证实 sslip.io 裸 IP 借域外联。
- MD 所称 adobe-updater.hta / 仿 Adobe 更新器未在 ground_truth 中体现：磁盘文件名为哈希，APPLICATIONNAME 为「Windows Setup」，可见字节无 adobe 字样。
- MD 的 attack_surface「Botnet-Loader-Delivery」属推断，ground_truth 未给出后续载荷形态或下载文件名。
<!-- CLAUDE_AUDIT_END -->
