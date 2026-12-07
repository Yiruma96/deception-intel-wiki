---
type: sample-analysis
title: "Windows 2026-10 朝鲜 Konni（首次入库国家级 APT 分支）韩国区块链周 KBW 首尔定向后门 SANC_Nine_KBW_Seoul.ps1（44 KB 模块化反沙箱自退 + 互斥锁 + 120±20 秒抖动 C2 实样）"
track: APT攻击
platform: Windows
family: "Konni-KBWSeoul-Backdoor-PS1"
sha256: 805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094
sample_date: "2026-10-11"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/805e6e6c170e6a35/805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.ps1"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Konni APT Discord假项目ZIP含PDF与LNK诱双击释放PowerShell后门.md"
attack_surface: ["powershell_backdoor", "apt_espionage"]
coercion_mechanisms: ["event_invitation_lure"]
evasion_techniques: ["sandbox_environment_check", "jittered_beacon_loop"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Konni APT Discord假项目ZIP含PDF与LNK诱双击释放PowerShell后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2026-10 朝鲜 Konni（首次入库国家级 APT 分支）韩国区块链周 KBW 首尔定向后门 SANC_Nine_KBW_Seoul.ps1（44 KB 模块化反沙箱自退 + 互斥锁 + 120±20 秒抖动 C2 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Konni-KBWSeoul-Backdoor-PS1` | 关联事件页：[[[APT] Konni APT Discord假项目ZIP含PDF与LNK诱双击释放PowerShell后门]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094` |
| **归档 SHA-256（MalwareBazaar）** | `805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094` |
| **原始样本名 / 格式 / 体积** | `SANC_Nine_KBW_Seoul_backdoor_decrypted.ps1` / `ps1` / `44,185` bytes |
| **捕获时间 / 家族标签** | `2026-10-11` / `Konni` |
| **本地解压样本路径（永久留存）** | [805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/805e6e6c170e6a35/805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.ps1) |
| **本地原始加密归档（永久留存）** | [805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-10-11 实时捕获的 **全库首例朝鲜国家背景组织 `Konni`（与 Kimsuky/APT37 生态高度交织，长期专攻涉韩/加密金融与外交目标）44.1 KB 完整解密 PowerShell 远控后门 `SANC_Nine_KBW_Seoul_backdoor_decrypted.ps1`**（直击首尔韩国区块链周 Korea Blockchain Week 参会者与 Web3 机构！）。源码展现高度成熟的国家级后门工程架构：通过 `$global:gServerURL` / `$script:sAuthToken` / `$script:sCookieValue` 维护持久化 WebSession，启动先以全局 `Mutex` 防多开，进入循环前调用 `Invoke-EnvironmentCheck -Quiet` 检测沙箱与分析环境（若 `IsEnvironmentSuspicious` 为真即刻 `Exit` 自退！），随后按 **`$sSleepSecs = 120` ± `$sSleepJitter = 20`** 随机抖动节奏通过 `api.ipify.org` 核验出口并经 `Invoke-Login` / `Process-TaskCommands` 接收交互式窃密与控机指令。

### 实测字节级取证证据
- 44 KB `Konni` 后门核心框架铁证：`Invoke-EnvironmentCheck`、`if ((Invoke-EnvironmentCheck -Quiet).IsEnvironmentSuspicious) { Exit }`、`$script:sSleepSecs = 120`、`$script:sSleepJitter = 20`、`Invoke-Login`、`Process-TaskCommands`、`api[.]ipify[.]org`。

## 3. 端到端诱骗与执行链条

以韩国区块链周（KBW Seoul）项目合作/议程诱饵触发解密并运行 44 KB `Konni` PowerShell 后门 -> 互斥锁与反沙箱环境自检 -> 120±20 秒抖动长连接 C2 实施 Web3 钱包与机密情报窃取。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 PowerShell 含 `Invoke-EnvironmentCheck` + `IsEnvironmentSuspicious` + `Process-TaskCommands` + `Sleep-Jitter` 特征图谱 100% 静态判黑；`HSDR` 阻断无签名长驻 PowerShell 进程周期性心跳通信并读取敏感凭证。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为纯后台信标后门，无 UI 文本或页面元素，SG 层无输入可判。
- **落盘二进制精确校验**：`SHA-256 = 805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/805e6e6c170e6a35/805e6e6c170e6a35e062ea85d1a5f63b3b022359d27fa55537a54eb376db8094.ps1)

**实证复核摘要**：样本为约 44 KB 全明文可读的 Konni 模块化 PowerShell 后门，具备反沙箱进程检测、互斥体单实例与抖动信标，已做字节级核验。其攻击面完全位于脚本静态特征与主机行为链，不涉及界面交互。

**本地磁盘实测证据锚点**：
- ground_truth 实测 44,185 字节、printable_ratio=1.0、sha256 与 MD 一致；text_head 含 vmwaretray/vboxservice/vboxtray 与 x64dbg/ollydbg/ida/dnspy 等反沙箱与反调试进程名单。
- urls 实测含 hxxps://api[.]ipify[.]org 与 hxxps://checkip[.]amazonaws[.]com 等出口 IP 探测端点；tail 显示 Global 互斥体单实例锁与 120 秒 ±20 秒抖动休眠循环。

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 solvable_layers 含 SG，但实测脚本无任何面向用户的界面文本，SG 层不成立
- C2 主机字段在脚本头部为空串（$global:gServerURL = ""），与 MD 所述可运行后门存在待填充字段的差异
<!-- CLAUDE_AUDIT_END -->
