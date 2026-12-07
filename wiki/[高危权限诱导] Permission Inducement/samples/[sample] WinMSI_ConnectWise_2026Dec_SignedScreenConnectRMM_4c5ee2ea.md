---
title: "[sample] WinMSI_ConnectWise_2026Dec_SignedScreenConnectRMM_4c5ee2ea（2026-12-04 合法DigiCert签名武器化ConnectWise ScreenConnect MSI实样：10.26MB WiX CustomAction预配置中继接管）"
category: 高危权限诱导
platform: Windows
family: ScreenConnect-RMM-Abuse
sha256: 4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9
archive_sha256: d9096e69b27e5a26033ee6cd0891a310409b229b95920d4056e53cf7b1c78329
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\4c5ee2ea8c449438\\4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_msi_installer", "screenconnect_client", "digicert_code_signature"]
coercion_mechanisms: ["remote_access_delegation", "valid_code_signature_trust"]
evasion_techniques: ["valid_digicert_code_signature", "commercial_rmm_allowlisting"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[高危权限诱导] Permission Inducement/[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 高危权限诱导
parent_page: "wiki/[高危权限诱导] Permission Inducement/[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控.md"
deception_subtype: commercial_rmm_abuse
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WinMSI_ConnectWise_2026Dec_SignedScreenConnectRMM_4c5ee2ea（2026-12-04 合法DigiCert签名武器化ConnectWise ScreenConnect MSI实样：10.26MB WiX CustomAction预配置中继接管）

> **一句话画像**：**2026-12-04** 最新捕获的 **武器化合法商业远控 `ConnectWise ScreenConnect` MSI 安装包实样**（10.26 MB，同前日变体 `ec51b84f` 完全同构）：携带真实有效的 **DigiCert 商业代码签名** 零告警绕过 SmartScreen 与杀软白名单，但通过 WiX `CustomAction` 与 `h=instance` / `relay.*` 预配置参数直接将受害终端静默注册至攻击者租户中继服务器，达成永久交互式远程接管。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/MSI` / `ScreenConnect-RMM-Abuse` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi` / `2026-12-04` / `10,260,480` 字节 |
| 文件形态 / 静态特征命中 | `msi` / `screenconnect, connectwise, rundll32, customaction, wix, relay.` |
| 本地解包实体路径 | [4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c5ee2ea8c449438/4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\4c5ee2ea8c449438\4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi`) |
| 本地加密归档包（密码 `infected`） | [4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.zip`) |
| 挂载主事件档案 | [[[事件] 报税季假冒IRS税务文档预览页诱导点击下载运行预配置ScreenConnect远控]] |

## 2. 实际攻击手法与静态逆向实证

- **“100% 合法 DigiCert 商业签名 + 预绑黑产租户”典型 RMM 滥用铁证**：静态提取 OLE2 流命中 `screenconnect`、`connectwise`、`CustomAction`、`WiX`、`h=instance` 与 `DigiCertTrustedRootG4` 链条，与本库 Wave 28 ScreenConnect LNK、Wave 33 `AnyDesk` 脚本及本波 `Atera` MSI 共同量化企业终端 RMM 滥用潮。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_signed_rmm_msi_abuse, wix_customaction_silent_install`
  - 诱导/胁迫机制：`fake_tax_or_pdf_viewer_rmm_msi_lure`
  - 规避与对抗特征：`valid_digicert_signed_connectwise_msi_10_26mb, preconfigured_attacker_relay_instance_h_param`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析下载来源 `.msi` 内的 `ScreenConnect` `Property`/`CustomAction` 表，比对 `relay` 域名/实例 ID 是否属于企业 IT 授权白名单租户，非本企租户即高危拦截。
  - **HSDR（高敏行为识别）**：在 `msiexec.exe` 从用户下载目录/邮件附件静默安装商业 RMM 服务并外联陌生云中继时强弹窗二次鉴权阻断。
  - **3B-Agent**：针对报税/PDF 预览/客服电话诱骗下载 `ScreenConnect` MSI 场景明确预警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为携带完整 DigiCert 代码签名链的原版 ConnectWise ScreenConnect 安装器，二进制内无明文恶意逻辑，SG 静态层不可解。
- **落盘二进制精确校验**：`SHA-256 = 4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/4c5ee2ea8c449438/4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9.msi)

**实证复核摘要**：实样经哈希、体积与 OLE 魔数核验，bin_certs 证实其携带完整 DigiCert Trusted G4 代码签名链，bin_beh 显示 ScreenConnect Software 标识与 OCSP/CRL 校验地址，确为原版 ConnectWise ScreenConnect 安装器。原报告声称的 h=instance、relay.* 预配置攻击者中继参数在 ground_truth 中无任何字节支持，属于不可验证的外层投递叙事。静态可见边界仅到“合法签名 RMM 安装器被滥用投递”，SG 不可解，仅保留 HSDR 与 3B-Agent。

**本地磁盘实测证据锚点**：
- bin_certs 含 DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA10 与 DigiCert Trusted Root G4，证实实样携带完整 DigiCert 代码签名证书链。
- bin_beh 含 ScreenConnect Software 标识及 ocsp[.]digicert[.]com、crl3[.]digicert[.]com、crl4[.]digicert[.]com 的 OCSP/CRL 地址，符合正版 ScreenConnect 安装器的签名校验行为。
- 落盘文件 SHA-256 为 4c5ee2ea8c44943818b95f71dd0ec8197c1f5a4e372d5a8a7ea6d7f74b9f41d9、体积 10,260,480 字节，magic d0cf11e0a1b11ae1 证实为 OLE/MSI。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称存在 h=instance、relay.* 预配置攻击者中继参数，但 ground_truth 的 bin_beh 仅有 ScreenConnect Software 标识与 DigiCert OCSP/CRL 地址，无任何 relay 或租户参数字符串，“中继接管”结论无法在实样字节中验证。
- 原 MD 的“WiX CustomAction”具体工程属性不可见，ground_truth 仅能证实 SfxCA[.]dll 与 zzzzInvokeManagedCustomActionOutOfProcW 的托管自定义动作封装存在。
- 原 MD 将 SG 列为可解层不当：样本为 DigiCert 签名的原版 ScreenConnect 安装器，无恶意代码。
<!-- CLAUDE_AUDIT_END -->
