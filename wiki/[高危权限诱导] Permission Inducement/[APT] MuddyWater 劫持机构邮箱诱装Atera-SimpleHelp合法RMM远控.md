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
- [[samples/[sample] Windows_202603_OrcusRAT_BonjourHTA_OffscreenMoveTo_BitsadminGitHub_b4580444|Windows 2026-03 OrcusRAT（首次入库远控家族）伪装 Bonjour 的 869 字节离屏隐身 HTA（Window.MoveTo -4000,-4000 + bitsadmin 直拉 GitHub 载荷实样）]]（`2026-03-23` | `Windows` | `b45804444118`）
- [[samples/[sample] Windows_202607_PureCrypter_ZA2ADone_RFC4648Base32Payload_PS1_81e6bc9a|Windows 2026-07 PureCrypter（首次入库商业加壳器家族）RFC-4648 Base32 内存加载脚本 ZA2A_DONE.ps1（纯 Base32 躲避 Base64 规则实样）]]（`2026-07-12` | `Windows` | `81e6bc9a79e4`）
- [[samples/[sample] Windows_202610_Amadey_AdobeUpdater_NetSessionAdminCheck_SslipIO_HTA_7c0706ae|Windows 2026-10 Amadey（首次入库高产 Botnet 加载器）仿 Adobe 更新器 adobe-updater.hta（net session 权限探测分流 + sslip.io 裸 IP 域名拉取载荷实样）]]（`2026-10-20` | `Windows` | `7c0706ae79f3`）
- [[samples/[sample] Windows_202611_Babadeda_FakeEdgeUpdateCore_DigiCertG42025_IntelUpdateSideload_MSI_18b133ab|Windows 2026-11 Babadeda（首次入库加密器家族）伪微软 Edge 更新核心 payload.msi（DigiCert G4 2025 时间戳 + ARPSYSTEMCOMPONENT 隐身 + IntelUpdate/WC1.dll 侧载实样）]]（`2026-11-27` | `Windows` | `18b133ab89c7`）
- [[samples/[sample] Windows_202611_Koadic_DentalRadiograph_355MB_BasmalaKaomojiEmoticon_BAT_93f9fe69|Windows 2026-11 Koadic（首次入库后渗透 C2 框架）牙科 X 光片诱饵 Oral_Health_File_and_Radiograph.bat（3.55 MB 阿拉伯太斯米+颜文字 (⊙ω⊙)ヾ(⌐■_■)ノ 空宏膨胀实样）]]（`2026-11-30` | `Windows` | `93f9fe69ebf0`）
- [[samples/[sample] Windows_202612_GodPotato_SeImpersonate_SystemPrivEsc_GitHubRelease_PS1_11385651|Windows 2026-12 GodPotato（首次入库权限提升载荷）一键提权至 SYSTEM 脚本 gp_mem2.ps1（直连 GitHub 拉取 GodPotato-NET4.exe 滥用 SeImpersonatePrivilege 实样）]]（`2026-12-05` | `Windows` | `113856510085`）
- [[samples/[sample] Windows_202611_ValleyRAT_BrandedKeywordsLegalThreat_WinRM_WebDAVSSL_LNK_21f3323a|Windows 2026-11 银狐 ValleyRAT 商标侵权法务恐吓诱饵 Unauthorized Use of Branded Keywords.lnk（winrm.cmd LOLBin + @SSL WebDAV 双步拉取 14lai.cmd 实样）]]（`2026-11-19` | `Windows` | `21f3323a56b7`）
- [[samples/[sample] Windows_202607_PureRAT_SpanishAnnualAccounts_URLDownloadToFileA_XLLDrop_XLSM_728a2f85|Windows 2026-07 PureRAT 西班牙语年度财报宏表格 CuentasAnuales.xlsm（原生 Win32 URLDownloadToFileA 跨 32/64 位拉取 .bin 并落盘为 .xll 加载项实样）]]（`2026-07-30` | `Windows` | `728a2f85c9ff`）
- [[samples/[sample] Windows_202601_QakBot_NDAAgreements_UTF16Spaced_FakeMicrosoftDomain_FdpMSI_URL_ecbae8b8|Windows 2026-01 QakBot 保密协议诱饵 NDA_Agreements.url（UTF-16LE 宽字符防扫描 + 仿微软域 microsoft[.]com-app[.]cc + 倒写 .fdp.msi 实样）]]（`2026-01-20` | `Windows` | `ecbae8b89541`）
- [[samples/[sample] Windows_202601_NetSupport_FreightBroker_WebDAVPort81_EdgeIcon_URL_d06f7956|Windows 2026-01 NetSupport 货运经纪合同诱饵 JGS_EXPRESS_INC_Broker_Carrier_A.url（Edge PDF 图标 + WebDAV 自定义端口 @81 UNC 直连 agreement.exe 实样）]]（`2026-01-28` | `Windows` | `d06f795676ff`）
- [[samples/[sample] Windows_202502_AteraAgent_RMM_BrazilianTaxInvoice_NFe_MSI_60a74623|Windows 2025-02 AteraAgent 合法商业 RMM 冒充巴西电子税务发票 NF_e.msi（2.99 MB 正版 Atera networks 安装包拉美财税社工滥用实样）]]（`2025-02-05` | `Windows` | `60a7462362c1`）
- [[samples/[sample] Windows_202610_OpenFrame_MeshAgent_RMM9_AdobeReader_BunnyCDNHuggingface_VBS_601d15ce|Windows 2026-10 OpenFrame/MeshAgent（第 9 个武器化 RMM 生态）仿 Adobe Reader 安装脚本 .vbs（runas 提权 + BunnyCDN 伪 /huggingface/ 路径实样）]]（`2026-10-19` | `Windows` | `601d15ced87e`）
- [[samples/[sample] Windows_202611_SimpleHelp_RMM_SSADocument_110MB_ForgedUIThemeKitSchema_JS_0608c492|Windows 2026-11 SimpleHelp 武器化 RMM 仿美国社保局文档 SSA-document-878596273.js（1.10 MB 伪造 CoreView UI Theme Kit v3.10.38 注释稀释实样）]]（`2026-11-24` | `Windows` | `0608c4929c29`）
- [[samples/[sample] Windows_202612_GuLoader_ItalianQ4Budget_DanishDict_WScriptSleep_JS_1d58e0f7|Windows 2026-12 GuLoader 意大利语第四季度预算诱饵 Budgetperlultimotrimestredellanno.js（丹麦语字典变量 + WScript.Sleep 反沙箱 + eval 实样）]]（`2026-12-03` | `Windows` | `1d58e0f729da`）
- [[samples/[sample] Windows_202202_BazarLoader_md312_CharOffsetCipher_Execute_VBS_aee7bebd|Windows 2022-02 BazarLoader（首次入库勒索前哨家族）减法字符加密加载器 md-312.vbs（4 KB 密钥减法还原 + execute() 无文件落地实样）]]（`2022-02-02` | `Windows` | `aee7bebdcda3`）
- [[samples/[sample] Windows_202612_ValleyRAT_76895423_ISO_RustTauriWebView2_DisableSmartScreen_e57c82e1|Windows 2026-12 银狐 ValleyRAT 3.25 MB 光盘映像 76895423.iso（自编译未签名 Rust Tauri/WebView2 加载器 + 显式禁用 SmartScreen 标志实样）]]（`2026-12-01` | `Windows` | `e57c82e10365`）
- [[samples/[sample] Windows_202510_CABINETRAT_MedicalPrescription_ReceptXLL_Lacertilia_19f54a95|Windows 2025-10 CABINETRAT 伪造乌语医疗处方 recept_ruslana_nekitenko.xll（医疗民生鱼叉 + lacertilia 变种标记 + Excel Resiliency 绕过实样）]]（`2025-10-01` | `Windows` | `19f54a957371`）
- [[samples/[sample] Windows_202510_CABINETRAT_DodatokXLL_ExcelAddIn_ResiliencyBypass_FakeMSPCA2024_d69528e2|Windows 2025-10 CABINETRAT（首次覆盖 .xll Excel 加载项载体）乌克兰语附件 dodatok.xll（反 VirtualBox + 清除 Excel Resiliency 禁用项 + 追加伪微软 2024 签名实样）]]（`2025-10-01` | `Windows` | `d69528e2b068`）
- [[samples/[sample] Windows_202603_DanaBot_InteriorDesign_ConhostHeadless_DualIPCurl_LNK_5fcb32e1|Windows 2026-03 DanaBot（首次入库银行/远控 MaaS）室内设计诱饵 Completed Interior Design.pdf.lnk（conhost --headless + 双 IP 拆分载荷实样）]]（`5fcb32e1f7ed` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202501_SmokeLoader_105KB_VBS_To_EmptyVarObf_TempCBat_b7bfd0ec|Windows 2025-01 SmokeLoader（首次入库家族）105 KB 跨引擎 VBS Loader.vbs（动态写出 %jmw% 空变量割裂混淆 %TEMP%\c.bat 实样）]]（`b7bfd0ecc11d` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202601_Matanbuchus_MaaSLoader_OmniPDFFlow_GermanPhone_MSI_478d87b8|Windows 2026-01 Matanbuchus（首次入库高端 MaaS 加载器）仿 PDF 工具安装包 msi.msi（docs.omnipdf-flow.com + 德国区号 +49 实样）]]（`478d87b83f81` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202608_HavocC2_ViewPS1_FilelessVirtualAlloc_XOR8_DocFix_1b151dd1|Windows 2026-08 Havoc C2（首次入库红队框架）无文件内存加载器 view.ps1（8 字节循环 XOR + VirtualAlloc RWX 线程注入实样）]]（`1b151dd1b1ca` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_HijackLoader_ScriptPS1_Sleep20_HiddenProcessStartInfo_714dfa73|Windows 2026-12 HijackLoader（首次入库家族）延时沙箱规避脚本 script.ps1（Start-Sleep 20 + ProcessStartInfo 无窗派生实样）]]（`714dfa736549` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202608_ValleyRAT_260MB_IMG_DiskImage_LibCaresDLLSideload_284f42ee|Windows 2026-08 银狐 ValleyRAT 2.60 MB 光盘映像 .img（首次覆盖 .img 载体 + LIBCARES-2.DLL / RESMONITOR.DLL 白加黑侧载实样）]]（`284f42eea6c7` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_RemcosRAT_FedExAWB_138MB_MultiscriptVar_FakeX509CRL_CMD_9c358f6e|Windows 2026-12 RemcosRAT 联邦快递运单 1.38 MB .cmd（彝/藏/阿文多语变量混淆 + 尾部伪造 -----END X509 CRL----- 实样）]]（`9c358f6e5a75` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202506_AteraAgent_RMM_BrazilRegionalCourt_TribunalMSI_5b815c2d|Windows 2025-06 AteraAgent 巴西地区法院主题正版商业 RMM MSI Tribunal-Regional---681.msi（PubNub 实时信令实样）]]（`5b815c2db7a4` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202510_Latrodectus_DoubleExtTxtMSI_SSLcomTimestamp_SentinelSpoof_328a8fb3|Windows 2025-10 Latrodectus 双扩展名武器化 MSI 16401_.txt.msi（SSL.com 时间戳签名 + 仿 SentinelAgentWorker 实样）]]（`328a8fb3ff41` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202610_Action1RMM_Stage2_AdobeUpdaters_PackageWizard_HTA_ffd22e0f|Windows 2026-10 Action1RMM 二阶段实样 adobe_updaters.hta（精准衔接第 41 波 Vercel 交易回执 PDF 的 Package Wizard 最小化 HTA）]]（`ffd22e0f9d49` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_GodPotato_GitHubRelease_CLRDiag_PrivEsc_PS1_6acbf599|Windows 2026-12 提权载荷脚手架 diag.ps1（冒充诊断日志直拉 GitHub GodPotato V1.20 内存加载 .NET 程序集实样）]]（`6acbf599450f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202510_Latrodectus_SSLcomEV_RSA4096_SentinelAgentSpoof_MSI_050d9794|Windows 2025-10 Latrodectus EV 扩展验证代码签名 MSI spear.msi（SSL.com EV RSA-4096-R3 仿冒 SentinelAgentWorker 实样）]]（`050d979457c9` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202610_NetSupport_TrojanizedJQuery360_TransUnionSpoof_JS_1d40d231|Windows 2026-10 NetSupport 商业 RMM 投毒脚本 stage2.js（整库木马化 jQuery 3.6.0 + 冒充征信巨头 TransUnion 拉取载荷实样）]]（`1d40d231fcc6` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_PureRAT_PortugueseHyperSpaced_WSHCore_JS_577898ed|Windows 2026-11 PureRAT 葡语超间距 WSH 混淆模块 meerda507312.js（UTF-16LE 字符插空 + 伪分布式内核头实样）]]（`577898ede661` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_AsyncRAT_OrdenDeCompra_ForgedChromiumBSDHeader_JS_6af36c2e|Windows 2026-12 AsyncRAT 西语采购单 ORDEN DE COMPRA.js（伪造 Chromium BSD-3-Clause 开源协议头反检测实样）]]（`6af36c2ef60a` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_Olympic_CHVAgent_ForgedBuildTagHeader_Agreement_VBS_af6bdd2f|Windows 2026-12 Olympic（CHV-Agent，首次入库）协议诱饵 Agreement.vbs（伪造 rel/prod 工程构建头 + 精简 2.5 KB 投毒实样）]]（`af6bdd2ffe4b` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_LxBaseRAT_SalesAgreement_SyntheticTelemetryVars_VBS_649f6208|Windows 2026-12 LxBaseRAT（首次入库家族）销售协议诱饵 Sales Agreement.vbs（合成企业遥测变量名 + 尾部高熵加密串实样）]]（`649f6208250f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_SaberLoader_GhfarmCollector_IndonesianPS5_SslipIO_PS1_dae61e2e|Windows 2026-12 SaberLoader（首次入库家族）印尼语注释 ghfarm C2 代理（sslip.io 泛解析 + 脱离父进程隐藏重启实样）]]（`dae61e2e60f3` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_CountLoader_HolidayInvoice_294KB_Xor222_PS1_07d5dae2|Windows 2026-12 CountLoader（首次入库家族）节假日发票加载器 Gamma_Invoice_Holiday_1741.ps1（294 KB 位移+XOR-222 反射实样）]]（`07d5dae2f7fc` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202309_BitRAT_273MB_CommentPayload_SubstringObf_BAT_c222b815|Windows 2023-09 BitRAT 2.73 MB 自携带批处理壳 Stub_SC.bat（:: 注释藏载荷 + 变量子串替换混淆实样）]]（`c222b8157101` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_XWorm_AviationRFQ_403MB_MathFraktur_CaaS_JS_26a6d091|Windows 2026-12 XWorm 航空报价单 4.03 MB JS（第 3 个共享数学花体+动物 Emoji CaaS 膨胀壳家族铁证）]]（`26a6d09197d9` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_AsyncRAT_ColombianCourt_KLINES_JS_To_VBS_ab823147|Windows 2026-12 AsyncRAT 哥伦比亚法院传票 1.48 MB JS（KLINES 跨引擎写释放 VBScript + wscript //b 无痕链实样）]]（`ab82314758c2` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_RemcosRAT_EmulateIE8_VBS_EncodedPS_HTA_a53cc0ad|Windows 2026-11 RemcosRAT 假更新 greatupdate.hta（IE=EmulateIE8 兼容降级 + VBScript 调隐藏 PowerShell -ec 实样）]]（`a53cc0ad4306` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_RemcosRAT_HiddenDisplayNone_474KB_HTA_b58a364b|Windows 2026-12 RemcosRAT 全隐身 474 KB 混淆 HTA（display:none + 随机大小写标签 + String[fromCharCode] 实样）]]（`b58a364ba974` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_RemcosRAT_LLMGenerated_PromptComment_ClosureV2_JS_28537d29|Windows 2026-12 RemcosRAT 显式残留 LLM 改写注释的 1.14 MB JS（// Alternative structural variant: closure-based pipeline processor v2 铁证）]]（`28537d2974f1` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202311_IcedID_WixSharp_ManagedCustomAction_MSI_2374fd5d|Windows 2023-11 IcedID WixSharp 托管自定义动作 MSI build-100.msi（wxWidgets 界面伪装 + 进程外 .NET CustomAction 实样）]]（`2374fd5d049c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202510_Latrodectus_DigiCert_SentinelOneAdapter_MSI_f4d6decc|Windows 2025-10 Latrodectus 仿 SentinelOne 杀软适配器 connect.msi（DigiCert 签名链 + sentinelsheduler 自启实样）]]（`f4d6deccd66f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202508_AteraAgent_RMM_OfficialWiX_MSI_HardcodedIntegrator_484c7e96|Windows 2025-08 AteraAgent 商业 RMM 官方 WiX 安装包 setup.msi（硬编码攻击者租户邮箱 INTEGRATORLOGIN 实样）]]（`484c7e962e62` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_RemcosRAT_GermanRFQ_WiX7_Lua51_SelfUninstall_MSI_2e7c9d09|Windows 2026-12 RemcosRAT 德企询价单 WiX 7.0 MSI（Lua51 侧载 + 隐藏卸载项 + 运行后 msiexec 自我卸载毁迹实样）]]（`2e7c9d094310` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_MeshAgent_RMM_SyncBat_EncodedPS_CookieCurl_SelfDel_b5f63606|Windows 2026-11 MeshAgent Sync.bat（Base64 隐藏 PowerShell + 定制 Cookie/UA curl 拉取 + 240 秒延时自毁实样）]]（`b5f636069e9f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_MeshAgent_RMM_AvisoPrejuridico_InfiniteUAC_GitHub_07e26317|Windows 2026-11 MeshAgent（第 7 类武器化 RMM）西语司法传票 Aviso_Prejuridico.bat（死循环 UAC 强逼提权 + GitHub 直拉实样）]]（`07e263175332` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_PureRAT_PureHVNC_202609_WiXv4_311MB_MSI_7df05f3a|Windows 2026-09 PureRAT / PureHVNC 隐藏桌面远控 3.11MB WiX v4 MSI 实样（LWXTSWIR.msi）]]（`7df05f3aec6a`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_Action1RMM_PDF_OpenAction_Vercel_AdobeUpdater_202610_99667236|Windows 2026-10 Action1 商业 RMM 滥用 PDF 交易回单（/OpenAction + Vercel 白域投放 adobe_updaters.zip 实样）]]（`996672367ea4`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_MuddyWater_MicrosoftTrustedSigning_AmyCherne_FilePump_MSI_202603_2a09bbb3|伊朗 MuddyWater APT 2026-03 滥用微软可信签名 Amy Cherne 合法签发 WiX MSI（FilePump + Viper_controller36.vbs 实样）]]（`2a09bbb3d1dd`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_NetSupport_Order5721_FakeMicrosoftHealthBanner_VBS_202611_6dec39c5|Windows 2026-11 NetSupport Order 5721_6426.vbs（伪造微软内部更新健康检查注释头 + 静默 cscript 自删实样）]]（`6dec39c5070b`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_NetSupport_GitHubDesktop_EdgeSecure_10KB_MSI_202611_90bba4c2|Windows 2026-11 NetSupport / SnappyClient 伪装 EdgeSecure 极简 10KB MSI（冒充 GitHub Desktop 投放商业 RMM 实样）]]（`90bba4c2d5e0`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_SimpleHelp_RMM_WordIcon_UNC_WSF_HTA_202604_b0caf70b|Windows 2026-04 SimpleHelp 合法 RMM 滥用 Document.hta（高仿 Word 图标加载动画 + UNC 远程执行 run.wsf 实样）]]（`b0caf70b59a8`，`Windows`，永久落盘验证）
