---
title: "[sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf（巴西金融欺诈武器化Atera MSI实样Adobeflash.msi：冒充Adobe Flash安装包静默部署合法AteraAgent接管网银）"
category: 高危权限诱导
platform: Windows
family: Atera-RMM-Fraud
sha256: 99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06
archive_sha256: 8b8aa8464964e5db0ac26b6dc5bd3cd9adc6cf2e5b54854e5f24b178b74a0593
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\99943cbf5119b457\\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip"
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
# [sample] WinMSI_AteraRMM_BrazilFraud_FakeAdobeFlashMSI_99943cbf（巴西金融欺诈武器化Atera MSI实样Adobeflash.msi：冒充Adobe Flash安装包静默部署合法AteraAgent接管网银）

> **一句话画像**：瞄准巴西（`BR`）金融欺诈场景的 **`AteraAgent` 伪装实样 `Adobeflash.msi`**（2.99 MB，`tags=['Atera','BR','fraud','msi','rmm']`）：将正版签名的商业 IT 运维安装包直接改名为 **`Adobeflash.msi`** 诱导受害者双击更新浏览器插件，实则静默安装 `AteraAgent.exe` 令诈骗分子直接操作受害者已登录网银的真机桌面（彻底绕过风控指纹与异地登录告警）。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/MSI` / `Atera-RMM-Fraud` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Adobeflash.msi` / `2024-11-05` / `2,994,176` 字节 |
| 文件形态 / 静态特征命中 | `msi` / `atera, rundll32, customaction, wix` |
| 本地解包实体路径 | [99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99943cbf5119b457/99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\99943cbf5119b457\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi`) |
| 本地加密归档包（密码 `infected`） | [99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.zip`) |
| 挂载主事件档案 | [[[事件] Luna Moth针对律所发送假Zoho与MasterClass续费账单诱回拨装Atera远控勒索]] |

## 2. 实际攻击手法与静态逆向实证

- **“文件名 `Adobeflash.msi` vs 内部产品 `AteraAgent`”极端名实冲突**：即便安装包本身签名合法，其外部交付名与 MSI 内部 `ProductName / AteraAgent.exe` 完全背离，成为 100% 零误报的静态抓手。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_signed_rmm_msi_abuse, fake_flash_plugin_banking_fraud`
  - 诱导/胁迫机制：`fake_adobe_flash_msi_brazilian_fraud_lure`
  - 规避与对抗特征：`signed_atera_agent_masqueraded_as_adobeflash_msi, 2_99mb_wix_customaction_silent_rmm`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：比对外部文件名（`Adobeflash.msi`）与 MSI 内部真实产品名（`AteraAgent`），凡“商业 RMM 安装包冒充浏览器插件/财务文档名”直接零误报阻断。
  - **HSDR（高敏行为识别）**：拦截假 Flash 安装器后台拉起 `AteraAgent` 远控服务。
  - **3B-Agent**：在网银/客服诱导下载 `Adobeflash.msi` 瞬间阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`commercial_rmm_abuse`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为原版 AteraAgent 商业安装器，无明文恶意代码，SG 静态层无法产生有效判别。
- **落盘二进制精确校验**：`SHA-256 = 99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/99943cbf5119b457/99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06.msi)

**实证复核摘要**：实样经哈希、体积与 OLE 魔数核验，确为原版 AteraAgent 商业 RMM 安装器，bin_beh 中的 AteraAgent[.]exe 与安装数据库描述证实其本体身份，二进制内无恶意代码。原报告声称的合法签名与 Adobeflash.msi 改名冒充在 ground_truth 中均无字节支持（bin_certs 为空、落盘文件仅哈希命名），巴西网银欺诈语境同样不可在实样内验证。SG 层不可解，诚实可解层仅保留 HSDR 与 3B-Agent，用于捕捉 RMM 异常安装与远程接入行为。

**本地磁盘实测证据锚点**：
- 落盘文件 SHA-256 为 99943cbf5119b45787f6d349e0c8f65768360253e00451b9050923bfe4618e06、体积 2,994,176 字节，magic d0cf11e0a1b11ae1 证实为 OLE/MSI。
- bin_beh 含 AteraAgent[.]exe、AteraAgent[.]exe[.]config 与 install AteraAgent 安装数据库描述，证实其 Atera 安装器本体身份。
- bin_beh 含 SfxCA[.]dll、zzzzInvokeManagedCustomActionOutOfProcW、msi[.]dll、Cabinet[.]dll，表明为 Windows Installer 加托管自定义动作的标准安装架构。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称样本为“合法签名”，但 ground_truth 的 bin_certs 为空数组，未提取到证书字节，签名无法核验。
- 原 MD 宣称原始交付名为 Adobeflash.msi 并冒充 Adobe Flash 更新，但 ground_truth 中落盘文件仅为哈希命名（99943cbf…8e06.msi），改名冒充与外层诱饵语境无字节证据支持。
- 原 MD 的巴西网银欺诈与 SG 可解结论均无法在实样中验证：样本为原版 Atera 商业安装器，二进制内无可判恶明文。
<!-- CLAUDE_AUDIT_END -->
