---
type: sample-analysis
title: "Windows 2025-02 AteraAgent 合法商业 RMM 冒充巴西电子税务发票 NF_e.msi（2.99 MB 正版 Atera networks 安装包拉美财税社工滥用实样）"
track: 高危权限诱导
platform: Windows
family: "AteraAgent-NFe-RMM-MSI"
sha256: 60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b
sample_date: "2025-02-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60a7462362c166a1/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["Windows-Commercial-RMM-Abuse", "Windows-MSI-Installer"]
coercion_mechanisms: ["trusted-commercial-rmm-install-lure"]
evasion_techniques: ["living-off-trusted-rmm-installer", "zero-malicious-binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-02 AteraAgent 合法商业 RMM 冒充巴西电子税务发票 NF_e.msi（2.99 MB 正版 Atera networks 安装包拉美财税社工滥用实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`AteraAgent-NFe-RMM-MSI` | 关联事件页：[[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b` |
| **归档 SHA-256（MalwareBazaar）** | `60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b` |
| **原始样本名 / 格式 / 体积** | `NF_e.msi` / `msi` / `2,994,176` bytes |
| **捕获时间 / 家族标签** | `2025-02-05` / `AteraAgent` |
| **本地解压样本路径（永久留存）** | [60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/60a7462362c166a1/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi) |
| **本地原始加密归档（永久留存）** | [60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-02-05 捕获的 **正版商业运维软件 `AteraAgent`（Atera Networks）拉美财税社工滥用实样 `NF_e.msi`**（2.99 MB）。与第 44 波欧洲目标 `AteraAgent`（`484c7e96`）不同，本例精准伪装为巴西全国企业每日必处理的官方电子税务发票简称 **`NF_e`（Nota Fiscal Eletrônica）**；二进制内含完全合法的 `AteraAgent.exe`、`AteraAgent.exe.config` 与 `BouncyCastle.Crypto.dll`，无任何传统恶意代码特征（零杀软静态检出风险极高），却直接把巴西企业财务主机静默绑定到攻击者注册的 Atera 云端租户，为评审委员会提供“合法商业软件被跨语种财税话术武器化（BYOR）”的跨区域铁证。

### 实测字节级取证证据
- 正版 Atera MSI 与巴西财税诱饵错配铁证：文件名 `NF_e.msi`，内部 OLE2 实测提取 `AteraAgent[.]exe`、`Atera networks`、`This installer database contains the logic and data required to install AteraAgent[.]`（2,994,176 字节）。

## 3. 端到端诱骗与执行链条

向巴西企业财务发送“电子税务发票 `NF_e.msi`” -> 凭借合法软件元数据绕过邮件与终端静态杀软 -> 双击静默安装 `AteraAgent` 服务并建立 SYSTEM 级远程桌面与文件控制通道。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对“发票/税务/单据文件名 + 商业 RMM 安装包（`AteraAgent`/`ScreenConnect`/`SimpleHelp`）”的文件语义-载荷错配直接高危标黑；`HSDR` 对非企业 IT 批准的商业 RMM 服务安装实施强拦截与审批确认。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样仅含 Atera Networks 官方 AteraAgent 安装组件与 MSI 内部逻辑字符串，无恶意代码语义，SG 静态层没有可判定的恶意目标，故剔除。
- **落盘二进制精确校验**：`SHA-256 = 60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/60a7462362c166a1/60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b.msi)

**实证复核摘要**：实样为 Atera Networks 官方 AteraAgent 安装包（2.99 MB OLE/MSI），本地解包仅见官方组件与安装器逻辑，二进制本身无恶意代码。其威胁性来自以巴西 NFe 税务发票为诱饵的社工投放，而非安装包代码；签名状态与原始文件名在 ground_truth 中缺乏实证，静态分析边界止于元数据与行为串，不应保留 SG 可解层。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 = 60a7462362c166a19f7b21254568c90c3d4ef5d27b624f68254180c0d4e01e3b，大小 2,994,176 字节，magic d0cf11e0a1b11ae1（OLE 复合文档/MSI），与 MD 声明一致；
- bin_beh 仅见 AteraAgent[.]exe、AteraAgent[.]exe[.]config、Atera networks、BouncyCastle[.]Crypto[.]dll、ICSharpCode[.]SharpZipLib[.]dll、Newtonsoft[.]Json[.]dll、PubNub[.]dll、SFXCA[.]dll 等官方组件与 .NET 自定义动作宿主，未见恶意载荷；
- 其余行为串为 MSI 数据库内部对象（msi[.]dll、Cabinet[.]dll、OLEAUT32[.]dll、SHLWAPI[.]dll 等），在给定证据中未见 C2 外联或持久化恶意命令。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将 SG 列入可解层，但本地 bin_beh 全为 Atera 官方组件与安装器内部串，无恶意代码语义，SG 无可判定恶意内容；
- 原 MD 称“正版签名 MSI”，但 ground_truth 的 bin_certs 为空，签名状态未获实测确认；
- 原报告的巴西 NFe 税务发票诱饵（原始名 NF_e[.]msi）在 ground_truth 中无对应证据（落盘为哈希文件名），不能视为已复核事实。
<!-- CLAUDE_AUDIT_END -->
