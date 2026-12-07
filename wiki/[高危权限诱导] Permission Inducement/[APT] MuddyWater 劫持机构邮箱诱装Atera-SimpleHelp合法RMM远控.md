---
title: "[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控"
category: "高危权限诱导"
hop: "Hop 27B"
active_period: "2017–2025"
region: "以色列、沙特、土耳其、阿塞拜疆等中东政企关键设施"
target_os: "Windows"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27B"
---

# [APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2017–2025 ｜ **主要波及地区**：以色列、沙特、土耳其、阿塞拜疆等中东政企关键设施 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：MuddyWater / Boggy Serpens（伊朗 MOIS）

## 一、事件核心摘要

Check Point（2024）与 Unit 42 披露伊朗 MOIS 旗下 MuddyWater 频繁利用先前攻陷的合法机构邮箱发送地域业务通知钓鱼邮件，绕过传统木马查杀，直接诱导收件人安装攻击者预配置的合法 RMM 工具（Atera Agent、ScreenConnect、SimpleHelp）或定制后门 BugSleep。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 借被控合法邮箱发信：使用已沦陷的真实机构邮箱发送区域/业务通知类鱼叉邮件。
- 2. 诱发下载安装程序：通过官方或合作方业务口吻引导点击链接或附件下载。
- 3. 落地合法 RMM 离地控机：诱导安装预绑定攻击者租户的 Atera Agent / ScreenConnect / SimpleHelp 或 BugSleep。
- 4. 长期隐蔽远控与文件传输：利用合法商用远控通道规避杀软拦截，实施持续命令执行与窃密。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 滥用合法 RMM：Atera Agent、ScreenConnect、SimpleHelp；定制后门：BugSleep。

## 四、一手权威报告逐字原话

> The threat actors consistently use phishing campaigns sent from compromised organizational email accounts. The phishing campaigns typically lead to the deployment of legitimate Remote Management Tools (RMM) such as Atera Agent and Screen Connect.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 拦截普通办公终端在非 IT 运维审批下由邮件链接安装 Atera/ScreenConnect/SimpleHelp 等商用 RMM 客户端。

## 六、一手权威信源

- [New BugSleep Backdoor Deployed in Recent MuddyWater Campaigns - Check Point Research](https://research.checkpoint.com/2024/new-bugsleep-backdoor-deployed-in-recent-muddywater-campaigns/)
- [Boggy Serpens Threat Assessment - Unit 42](https://unit42.paloaltonetworks.com/boggy-serpens-threat-assessment/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202601_NetSupport_FreightBroker_WebDAVPort81_EdgeIcon_URL_d06f7956|Windows 2026-01 NetSupport 货运经纪合同诱饵 JGS_EXPRESS_INC_Broker_Carrier_A.url（Edge PDF 图标 + WebDAV 自定义端口 @81 UNC 直连 agreement.exe 实样）]]（`2026-01-28` | `Windows` | `d06f795676ff`）
- [[samples/[sample] Windows_202502_AteraAgent_RMM_BrazilianTaxInvoice_NFe_MSI_60a74623|Windows 2025-02 AteraAgent 合法商业 RMM 冒充巴西电子税务发票 NF_e.msi（2.99 MB 正版 Atera networks 安装包拉美财税社工滥用实样）]]（`2025-02-05` | `Windows` | `60a7462362c1`）
- [[samples/[sample] Windows_202610_OpenFrame_MeshAgent_RMM9_AdobeReader_BunnyCDNHuggingface_VBS_601d15ce|Windows 2026-10 OpenFrame/MeshAgent（第 9 个武器化 RMM 生态）仿 Adobe Reader 安装脚本 .vbs（runas 提权 + BunnyCDN 伪 /huggingface/ 路径实样）]]（`2026-10-19` | `Windows` | `601d15ced87e`）
- [[samples/[sample] Windows_202611_SimpleHelp_RMM_SSADocument_110MB_ForgedUIThemeKitSchema_JS_0608c492|Windows 2026-11 SimpleHelp 武器化 RMM 仿美国社保局文档 SSA-document-878596273.js（1.10 MB 伪造 CoreView UI Theme Kit v3.10.38 注释稀释实样）]]（`2026-11-24` | `Windows` | `0608c4929c29`）
- [[samples/[sample] Windows_202506_AteraAgent_RMM_BrazilRegionalCourt_TribunalMSI_5b815c2d|Windows 2025-06 AteraAgent 巴西地区法院主题正版商业 RMM MSI Tribunal-Regional---681.msi（PubNub 实时信令实样）]]（`5b815c2db7a4` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202610_NetSupport_TrojanizedJQuery360_TransUnionSpoof_JS_1d40d231|Windows 2026-10 NetSupport 商业 RMM 投毒脚本 stage2.js（整库木马化 jQuery 3.6.0 + 冒充征信巨头 TransUnion 拉取载荷实样）]]（`1d40d231fcc6` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202508_AteraAgent_RMM_OfficialWiX_MSI_HardcodedIntegrator_484c7e96|Windows 2025-08 AteraAgent 商业 RMM 官方 WiX 安装包 setup.msi（硬编码攻击者租户邮箱 INTEGRATORLOGIN 实样）]]（`484c7e962e62` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_MeshAgent_RMM_AvisoPrejuridico_InfiniteUAC_GitHub_07e26317|Windows 2026-11 MeshAgent（第 7 类武器化 RMM）西语司法传票 Aviso_Prejuridico.bat（死循环 UAC 强逼提权 + GitHub 直拉实样）]]（`07e263175332` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_Action1RMM_PDF_OpenAction_Vercel_AdobeUpdater_202610_99667236|Windows 2026-10 Action1 商业 RMM 滥用 PDF 交易回单（/OpenAction + Vercel 白域投放 adobe_updaters.zip 实样）]]（`996672367ea4`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_NetSupport_GitHubDesktop_EdgeSecure_10KB_MSI_202611_90bba4c2|Windows 2026-11 NetSupport / SnappyClient 伪装 EdgeSecure 极简 10KB MSI（冒充 GitHub Desktop 投放商业 RMM 实样）]]（`90bba4c2d5e0`，`Windows`，永久落盘验证）
