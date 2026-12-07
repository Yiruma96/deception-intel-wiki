---
title: "[sample] WinMSI_AteraRMM_2025Aug_ItalianCartaIdentita_SignedMSI_d9db8018（2025-08-22 合法签名AteraAgent MSI实样：仿意大利身份证cartaidentita投毒+硬编码黑产租户ID 001Q30000015af2IAA）"
category: 高危权限诱导
platform: Windows
family: Atera-RMM-Abuse
sha256: d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7
archive_sha256: 2227df696561008330d51713007e42cd6d4f7e62c693db593cacac4cdf85fc43
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d9db8018bb65710e\\d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_msi_installer", "atera_agent_payload", "managed_custom_action"]
coercion_mechanisms: ["remote_access_delegation", "vendor_brand_trust"]
evasion_techniques: ["commercial_rmm_allowlisting", "managed_custom_action_execution"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinMSI_AteraRMM_2025Aug_ItalianCartaIdentita_SignedMSI_d9db8018（2025-08-22 合法签名AteraAgent MSI实样：仿意大利身份证cartaidentita投毒+硬编码黑产租户ID 001Q30000015af2IAA）

> **一句话画像**：**2025-08-22** 捕获的 **武器化合法签名 `AteraAgent` MSI 安装器实样 `setup.msi`**（3.04 MB，与前日 `484c7e96` 共用同一黑产租户 ID **`001Q30000015af2IAA`**）：经被入侵的意大利本地网站 `www[.]carrozzeriatrieste[.]net` 假借意大利电子身份证（`cartaidentita`）办理诱骗下载，凭借合法 Atera 商业签名静默部署 `AteraAgent.exe` 并将主机控制权直接接入攻击者 SaaS 运维台。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/MSI` / `Atera-RMM-Abuse` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `setup.msi` / `2025-08-22` / `3,035,136` 字节 |
| 文件形态 / 静态特征命中 | `msi` / `atera, rundll32, customaction, wix` |
| 本地解包实体路径 | [d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d9db8018bb65710e/d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d9db8018bb65710e\d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.msi`) |
| 本地加密归档包（密码 `infected`） | [d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.zip`) |
| 挂载主事件档案 | [[[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索]] |

## 2. 实际攻击手法与静态逆向实证

- **跨日复用同一 Atera 租户 ID (`001Q30000015af2IAA`) 实证**：MSI 内部明文绑定 `AteraAgent.exe.config` 与租户识别码，使端侧 `SG` 能够以极低误报精准区分“本企业 IT 合法部署”与“外部攻击者试用账号投毒”。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_signed_rmm_msi_abuse, italian_gov_id_phishing_delivery`
  - 诱导/胁迫机制：`italian_electronic_id_cartaidentita_setup_msi_lure`
  - 规避与对抗特征：`valid_signed_ateraagent_3_03mb_msi, hardcoded_attacker_integrator_id_001Q30000015af2IAA, compromised_italian_site_carrozzeriatrieste_net`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：提取 `AteraAgent` `.msi` 中的 `INTEGRATORLOGIN` / 租户 ID 与企业资产白名单比对，非授权租户直接截断。
  - **HSDR（高敏行为识别）**：拦截由浏览网页/邮件刚落盘的 `setup.msi` 静默注册 `AteraAgent` 系统服务并建立运维远控连接。
  - **3B-Agent**：识破“政务证件办理/账单客服要求安装 `setup.msi`”典型 RMM 社工骗局。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为原版 AteraAgent 商业安装器，二进制内无任何明文恶意逻辑或可判恶载荷，SG 静态层对该样本无可提取的判别信号。
- **落盘二进制精确校验**：`SHA-256 = d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d9db8018bb65710e/d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7.msi)

**实证复核摘要**：实样经哈希、体积与 OLE 魔数核验，确为原版 AteraAgent 商业 RMM 安装器，内含 AteraAgent[.]exe、配置模板与托管自定义动作封装，二进制内未见任何恶意载荷。其“诱骗”属性只能来自外层投递与命名语境，而 ground_truth 未提供签名证书、租户 ID 或投毒站点的任何字节证据，静态分析边界仅到“合法远程运维软件被滥用投递”为止。SG 层对该样本不可解，诚实可解层仅保留 HSDR 与 3B-Agent 的运行时行为检测面。

**本地磁盘实测证据锚点**：
- 落盘文件 SHA-256 为 d9db8018bb65710ec2f8e7715814f32cee0dad8e0a1a33cdad9a47b0ebfa15a7、体积 3,035,136 字节，magic d0cf11e0a1b11ae1 证实为 OLE/MSI 复合文档。
- bin_beh 含 AteraAgent[.]exe、AteraAgent[.]exe[.]config 及安装数据库描述 This installer database contains the logic and data required to install AteraAgent[.]，证实为 Atera 安装器本体。
- bin_beh 含 SfxCA[.]dll 与 zzzzInvokeManagedCustomActionOutOfProcW，表明安装逻辑由托管自定义动作进程外执行。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称样本带有合法 Atera 商业签名，但 ground_truth 的 bin_certs 为空数组，未提取到任何证书字节，签名状态无法核验。
- 原 MD 宣称硬编码黑产租户 ID 001Q30000015af2IAA 及投毒站点 www[.]carrozzeriatrieste[.]net，二者均未出现在 ground_truth 的 bin_beh 中，无法在实样字节中证实。
- 原 MD 将 SG 列为可解层，与样本实为原版商业 RMM 安装器、无可判恶明文代码的事实不符。
<!-- CLAUDE_AUDIT_END -->
