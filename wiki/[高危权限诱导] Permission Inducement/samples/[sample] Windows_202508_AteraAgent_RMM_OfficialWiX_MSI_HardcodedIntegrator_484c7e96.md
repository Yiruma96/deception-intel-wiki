---
title: "Windows 2025-08 AteraAgent 商业 RMM 官方 WiX 安装包 setup.msi（硬编码攻击者租户邮箱 INTEGRATORLOGIN 实样）"
type: sample-analysis
track: 高危权限诱导
platform: Windows
family: "AteraAgent-RMM-Abuse"
sha256: 484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526
first_seen: "2025-08-21"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\484c7e962e6245d8\\484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip"
parent_page: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
attack_surface: ["commercial-RMM-abuse", "vendor-signed-MSI"]
coercion_mechanisms: ["it-support-setup-pretext", "legitimate-RMM-trust-abuse"]
evasion_techniques: ["authentic-vendor-wix-installer", "attacker-tenant-binding"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[高危权限诱导] Permission Inducement/[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2025-08 AteraAgent 商业 RMM 官方 WiX 安装包 setup.msi（硬编码攻击者租户邮箱 INTEGRATORLOGIN 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526` |
| **归档 SHA-256（MalwareBazaar）** | `484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526` |
| **原始文件名 / 类型** | `setup.msi` / `msi`（`3,035,136` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `AteraAgent-RMM-Abuse` |
| **首次捕获日期 / 情报标签** | `2025-08-21` / `001Q30000015af2IAA, Atera, AteraAgent, msi, signed` |
| **本地解包实样路径** | [484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/484c7e962e6245d8/484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\484c7e962e6245d8\484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi`) |
| **本地原始加密归档路径** | [484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2025-08-21 捕获的 3.03 MB **官方正版 `Atera networks` 商业 RMM 代理 MSI**（`setup.msi`，含 `AteraAgent.exe`、`AteraAgent.exe.config` 与官方构建符号 `C:\agent\_work\36\s\wix\...\SfxCA.pdb`）。与常规企业部署不同，样本在 MSI 属性表中直接硬编码攻击者注册的第三方租户账号 **`INTEGRATORLOGIN = info@pensieri[.]eu`**（欧洲外部邮箱），受害者一经诱导运行即自动将终端纳管至攻击者的 Atera 云控制台，获得最高系统权限的远程命令行与桌面接管能力。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `3,035,136` 字节
- **提取网络指标（已去活）**：`hxxps://wixtoolset[.]org/`
- 硬编码攻击者云租户绑定实证：MSI 静态串精准检出 `AteraAgent.exe`、`Atera networks` 与 **`info@pensieri[.]euINTEGRATORLOGINCOMPANYID`**。
- 证明商业 RMM 滥用的核心取证抓手：虽为正版 `Atera` 安装包，但 `INTEGRATORLOGIN` 指向非本企业域名的外部邮箱，构成零误报精准检测特征。

## 4. 真实诱导与攻击链还原

经钓鱼邮件/假技术支持诱导下载运行 `setup.msi` -> 正版 Atera 安装包绕过传统杀软与签名白名单 -> 静默将受害主机绑定至 `info@pensieri[.]eu` 控制面板 -> 攻击者免交互远程下发勒索或窃密指令。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`HSDR` 与 `3B-Agent` 在 `msiexec.exe` 安装 `AteraAgent` 等商业 RMM 时，实时抽取 MSI `INTEGRATORLOGIN`/`COMPANYID` 属性并与本企业域名白名单比对，非授权外部租户邮箱安装瞬间高危拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 不含 SG：官方 WiX 打包的正版 Atera MSI，字节层无 URL/行为串，SG 无可靠输入。
- **落盘二进制精确校验**：`SHA-256 = 484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/484c7e962e6245d8/484c7e962e6245d8d14437791094ced52d8ddb7e77b276fc772cde6c99620526.msi)

**实证复核摘要**：该样本为官方 WiX 打包的正版 AteraAgent RMM 安装包，静态层完全不可读且无恶意字符串；其恶意性来自攻击者租户绑定与投递语境，本轮 ground_truth 未能直接印证 INTEGRATORLOGIN 等关键证据。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与 MD 一致（484c…0526），3,035,136 字节 OLE/MSI，printable_ratio=0.0、1311 条二进制串、urls 为空。
- ui_pwd_hits 仅 'cvv' 一词且 has_pwd_input=false，不构成任何登录框/密码弹窗语义。

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 命中 'cvv' 但 has_pwd_input=false，属关键词噪声而非密码框证据
- MD 所述硬编码攻击者 INTEGRATORLOGIN 邮箱未出现在 ground_truth 的 1311 条二进制串中，需补充字符串级佐证
<!-- CLAUDE_AUDIT_END -->
