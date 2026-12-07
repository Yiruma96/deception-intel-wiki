# [事件] FormBook 与 macOS XLoader 跨平台假对账单及签名办公镜像窃密链

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2025 · 全球 Windows 与 macOS 办公终端（ESET 2025 H2 报告 GuLoader 投递量激增近 30 倍）
* **涉事软件与样本**：Windows `FormBook`（`AprilSAO2025.xls` `33A1696D69874AD86501F739A0186F0E4C0301B5A45D73DA903F91539C0DB427`、解密载荷 `3843F96588773E2E463A4DA492C875B3241A4842D0C087A19C948E2BE0898364`）与 macOS `XLoader`（伪装签名镜像 `OfficeNote.dmg`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | Windows 端群发伪装采购订单与对账单的 Word/Excel 钓鱼邮件；macOS 端分发伪装正版办公笔记应用的苹果开发者签名镜像 `OfficeNote.dmg`。 | **【假对账单与伪装正版办公应用】**<br>（一手报告未逐字摘录邮件正文） |
| **2. 诱导进入/下载** | 诱骗用户打开文档触发 Office 漏洞（`CVE-2017-11882` / `CVE-2017-0199`）或在 macOS 端拖入应用程序运行。 | — |
| **3. 端内强迫交互** | 建立自启动持久化并通过进程注入隐藏自身，全面钩取浏览器表单、邮件客户端与系统剪贴板。 | — |
| **4. 盗刷/收割** | 持续捕获键盘击键与明文表单凭据，经加密信道批量回传 C2。 | — |

### 汇聚信源与样本
* [FortiGuard Labs: How a Malicious Excel File (CVE-2017-0199) Delivers FormBook (2025)](https://www.fortinet.com/de/blog/threat-research/how-a-malicious-excel-file-cve-2017-0199-delivers-the-formbook-payload)
* [SentinelOne: XLoader's Latest Trick — New macOS Variant Disguised as Signed OfficeNote App](https://www.sentinelone.com/blog/xloaders-latest-trick-new-macos-variant-disguised-as-signed-officenote-app/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202612_GuLoader_ItalianBankWire_ContabileBonifico_CapsTokenSub_VBS_8e047f0f|Windows 2026-12 GuLoader 意大利语银行转账水单 Contabile bonifico.vbs（56.8 KB 丹麦变量 + 插入 Caps 占位符切片 PowerShell 实样）]]（`2026-12-03` | `Windows` | `8e047f0f9909`）
- [[samples/[sample] Windows_202303_AuroraStealer_117KB_VBScriptDictPRNG_MSHTA_HTA_a774163c|Windows 2023-03 AuroraStealer（首次入库 Go 窃密 MaaS 家族）117 KB 混淆加载器 mshta.hta（Scripting.Dictionary 查表 + PRNG 动态密钥还原执行实样）]]（`2023-03-28` | `Windows` | `a774163cffc4`）
- [[samples/[sample] Windows_202311_IcedID_ISO_BundledRundll32_TrojanizedWxWidgets313CustomDLL_a5124f40|Windows 2023-11 IcedID（首次入库顶级银行木马/勒索前哨）光盘映像 188_JDHSY373DE34DE.iso（打包 rundll32 + 伪装开源 wxWidgets 3.1.3 定制 DLL 侧载实样）]]（`2023-11-28` | `Windows` | `a5124f400e74`）
- [[samples/[sample] Windows_202511_TrickBot_SettingsXMLRels_HTTPUserinfoAtSign_RemoteTemplate_DOCX_1a71a8bc|Windows 2025-11 TrickBot 零宏远程模板注入 .docx（word/_rels/settings.xml.rels 利用超长 9090... + @ 符号 HTTP Userinfo 语法绕过 URL 解析指向 lkbx[.]in 实样）]]（`2025-11-05` | `Windows` | `1a71a8bc099c`）
- [[samples/[sample] Windows_202209_Dridex_Order6405138602_ChrWMICCreate_Rundll32GetXMLObject_VBS_859a131b|Windows 2022-09 Dridex（首次入库顶级银行木马家族）采购单 Order 6405138602.vbs（Chr 拼接 wmic process call create 经 WmiPrvSE 脱链拉起 rundll32 GetXMLObject 实样）]]（`2022-09-13` | `Windows` | `859a131b0865`）
- [[samples/[sample] Windows_202611_VIPKeylogger_TurkishRFQ_SystemUptimeHTA_WhisprAgencySNAKEKMK_df074b32|Windows 2026-11 VIPKeylogger 土耳其采购邀标 ALMA TEKLİF İSTEĞİ.hta（最小化无边框伪装 System Uptime + 与 FormBook 共享 whispragency[.]com 分发 SNAKEKMK.ps1 实样）]]（`2026-11-25` | `Windows` | `df074b32c21f`）
- [[samples/[sample] Windows_202611_GuLoader_SingaporeDBS_BankFundsTransfer_StringFormatObf_BAT_ba1bd66c|Windows 2026-11 GuLoader 冒充新加坡星展银行资金转账确认单 DBS_confirmation_of_funds_transfer.bat（丹麦变量 + .NET String.Format 占位符重排混淆实样）]]（`2026-11-27` | `Windows` | `ba1bd66c8360`）
- [[samples/[sample] Windows_202612_AgentTesla_MaerskBillOfLading_350KB_CleanTelemetryVars_VBS_0ca1ec7b|Windows 2026-12 AgentTesla 冒充马士基海运提单 Maersk BL-37289758.vbs（350 KB 伪造企业报告变量 FinalReport/DefaultPreview 稀释混淆实样）]]（`2026-12-04` | `Windows` | `0ca1ec7b5185`）
- [[samples/[sample] Windows_202511_XLoader_OrderSpecifications_ObfuscatorIO_CstaipasPS1_JS_f403f97b|Windows 2025-11 XLoader（FormBook 后继）订单规格书 Order_Specifications_pdf.js（160 KB Hex 字典控制流混淆 + 拉取葡萄牙失陷站 Protected_Script.ps1 实样）]]（`2025-11-24` | `Windows` | `f403f97b712e`）
- [[samples/[sample] Windows_202303_Gozi_Ursnif_ItalianCloudOneNote_DualFakePDFCMD_CRMPath_d23a3348|Windows 2023-03 欧洲银行木马 Gozi/Ursnif 意大利语云附件 OneNote（内嵌双伪 PDF 批处理 VM_9510.pdf.cmd / BR_2963.pdf.cmd + 暴露攻击者 Z:\CRM 路径实样）]]（`2023-03-31` | `Windows` | `d23a3348b7e5`）
- [[samples/[sample] Windows_202512_AgentTesla_20251218009_CleanDocOpen_CloudStorageArt_DOCM_8c491ff7|Windows 2025-12 AgentTesla 编号单据宏文档 20251218009.docm（洁净 Document_Open -> MSXML2 拉取 cloud-storage[.]art/doc/Y1.ps1 落盘 C:\Temp 执行实样）]]（`2025-12-18` | `Windows` | `8c491ff716a5`）
- [[samples/[sample] Windows_202611_FormBook_BosniaMachineryOrder_GlobalIIFE_CompromisedRuWP_WSF_a49d1d23|Windows 2026-11 FormBook 波黑机械采购单 Bosna hersek Siparis Makine.wsf（(function(global){'use strict'}) 洁净闭包 + 失陷俄站 WordPress wp-includes 拉取 4KMK4.ps1 实样）]]（`2026-11-23` | `Windows` | `a49d1d23b34d`）
- [[samples/[sample] Windows_202611_FormBook_TurkishRFQ_LLMModularContextBuilder_WSF_c3a4cac3|Windows 2026-11 FormBook 土耳其询价单 TEKLİF TALEP NO50023_docx.wsf（第 4 例显式大模型工程化注释 WSF，实证跨 PureLogs/FormBook 双家族共享 LLM 模板实样）]]（`2026-11-24` | `Windows` | `c3a4cac3da13`）
- [[samples/[sample] Windows_202510_MetaStealer_ManualPDF_AnyDesckTyposquat_EdgeDecoy_LNK_bf90501b|Windows 2025-10 MetaStealer 说明文档诱饵 manual.pdf.lnk（打开真 anydesk[.]com 掩护 + 仿冒域 anydesck[.]net 下载伪 PDF 改名静默装 MSI 实样）]]（`2025-10-28` | `Windows` | `bf90501b49ed`）
- [[samples/[sample] Windows_202611_PureLogsStealer_NovSwift60098_LLMModularContextFactory_JS_3cceaef4|Windows 2026-11 PureLogsStealer 银行电汇单 NovSwift60098.js（第 3 例显式大模型工程化注释 JS：Execution context factory + Step 1–3 拉取 secured_stub.ps1 实样）]]（`2026-11-25` | `Windows` | `3cceaef4d347`）
- [[samples/[sample] Windows_202602_FormBook_GiantRTF_538MB_SVBHexOOXML_DualObjData_9985f58f|Windows 2026-02 FormBook 膨胀型 5.38 MB 武器化文档 Giant.rtf（{\*\svb} 内嵌原始十六进制 OOXML ZIP + 双 objdata + 模板路径实样）]]（`2026-02-16` | `Windows` | `9985f58f259e`）
- [[samples/[sample] Windows_202607_FormBook_NewXOrder_MalformedRTHeader_ObjEmb_RTF_6a8578a8|Windows 2026-07 FormBook 外贸订单 NewXOrder#2026-00398_PDF.rtf（畸形 {\rt 头部绕过解析 + 混淆 \objemb\objdata 公式漏洞实样）]]（`2026-07-20` | `Windows` | `6a8578a8755c`）
- [[samples/[sample] Windows_202610_AgentTesla_CrusherParts_DWG_ISO_DoubleExt_PeridotEXE_bdb4c3dc|Windows 2026-10 AgentTesla 工业图纸诱饵 AC4265_crusher_parts.dwg.iso（AutoCAD .dwg.exe 双扩展名 + 2.25 MB ISO 剥离 MotW 实样）]]（`2026-10-28` | `Windows` | `bdb4c3dc4626`）
- [[samples/[sample] Windows_202612_FormBook_LLMCleanJSE_StepPersistRunKey_47a0c0a9|Windows 2026-12 FormBook .jse（首次覆盖 .jse 格式 + LLM 风格 stepDownload/stepPersist 写注册表 Run 键实样）]]（`47a0c0a9048e` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_FormBook_DecemberPO_LLMCleanOOP_VBE_3a40f64d|Windows 2026-12 FormBook 采购单 .vbe（首次覆盖 .vbe 格式 + LLM 风格面向对象 New Runner 零混淆拉取实样）]]（`3a40f64dad99` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Web_202402_Pikabot_PictetSwissBank_ZeroJS_MetaRefreshSMB_HTML_f9cb5a9e|Web 2024-02 Pikabot 仿瑞士百达私人银行 pictet.com 零脚本 HTML VOLUPTAS0M.html（纯 meta refresh 跳转裸 IP file:// SMB 实样）]]（`f9cb5a9eedc3` · `Web` · 本地实样已落盘）
- [[samples/[sample] Windows_202403_Pikabot_Perspiciatism_ISO_OpenDocExe_EDPUTILSideload_c2071407|Windows 2024-03 Pikabot 光盘镜像 PERSPICIATISM.iso（内嵌 OPEN_DOC.EXE + EDPUTIL.DLL 侧载与远程载荷链实样）]]（`c2071407cf96` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202501_ModiLoader_UpdatedPO_77KB_CalcHtm_CHM_c9385f9b|Windows 2025-01 ModiLoader 采购单更新诱饵 UPDATED_PO_9587483.chm（77 KB ITSF 编译帮助文件内嵌 /calc.htm 实样）]]（`c9385f9be9ce` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_GuLoader_MalaysianUiTM_DanishArrays_ForgedSig_JS_b713b4f4|Windows 2026-12 GuLoader 马来西亚大学主题 UiTM-2026-02619pdf.js（丹麦词表数组 + 尾部伪造 // SIG // 签名块双重混淆实样）]]（`b713b4f45549` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202304_QakBot_ATOne_EncryptedAttachmentsClickOverlay_2b0b2a15|Windows 2023-04 QakBot 视觉遮罩 OneNote 陷阱 AT.one（伪加密附件 Click on the button below 覆盖 PE 实样）]]（`2b0b2a15f00c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202304_QakBot_NequeOne_296MB_CalvinHobbesWikiPadding_VBS_c1a4c4ed|Windows 2023-04 QakBot 2.96 MB OneNote 陷阱 Neque.one（塞入《卡尔文与霍布斯》漫画维基百科文本稀释内嵌 VBS+PE 实样）]]（`c1a4c4ed2d09` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202607_FormBook_RTF_ObjDataObjUpdate_Exploit_upz_af71b2c0|Windows 2026-07 FormBook 144 KB RTF 复合对象漏洞文档 upz.rtf（\object + \objdata + \objupdate 自动触发实样）]]（`af71b2c0fa23` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Web_202403_Pikabot_FakeWordOnline_2pxReversedBase64DOM_HTML_7543eb88|Web 2024-03 Pikabot 高仿 Microsoft Word Online 弹窗 HTML eao4.html（2px 隐形逆序 Base64 DOM 隐写 + 真 Chrome 商店假按钮实样）]]（`7543eb88a74a` · `Web` · 本地实样已落盘）
- [[samples/[sample] Windows_202612_GuLoader_RFQ_DynamicTokenReplace_PSBuilder_VBS_f75debc2|Windows 2026-12 GuLoader 询价单 RFQ1100221.vbs（functiCapsn 词内令牌替换拼接 PowerShell 实样）]]（`f75debc287ea` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_DBatLoader_SpanishPedido_ShadeBlockPadding_JS_62ffdfbe|Windows 2026-11 DBatLoader（ModiLoader，首次入库）西语订单 Pedido.JS（UTF-8 渐变方块 ░▒▓█ 膨胀注释实样）]]（`62ffdfbe4357` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_Arechclient2_SectopRAT_FreightBroker_Invtool_VBS_a1f020b9|Windows 2026-11 Arechclient2（SectopRAT）货运经纪协议 Broker-Carrier Agreement.vbs（动态取模状态机 + ChrW 逆序拼装实样）]]（`a1f020b9708c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Web_202212_QakBot_SVGSmuggling_OffscreenCircle_ZIPBlob_f3c30d9b|Web 2022-12 QakBot 535 KB 矢量图走私 image.svg（画布外假绿圆掩护 + 内联 JS 合成 ZIP 触发下载实样）]]（`f3c30d9bbc84` · `Web` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_GuLoader_DanishProse_47KB_Supersized_WSF_42e0c5df|Windows 2026-11 GuLoader 47 KB 丹麦语散文混淆 WSF（<job id=Supersized> + VBScript 词典噪声壳实样）]]（`42e0c5dffa7d` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_FormBook_LLMStyle_CleanJScript_SarawakRFQ_WSF_768848d7|Windows 2026-11 FormBook 马来西亚石化询价单 WSF（LLM 风格整洁模块化 JScript 反启发式检测实样）]]（`768848d7997a` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_FormBook_202608_POEco_100KB_CVE201711882_RTF_2b4f7108|Windows 2026-08 FormBook 100KB 采购订单 PO_Eco-26081018EA1.rtf（CVE-2017-11882 窃密实样）]]（`2b4f71088b02`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_AgentTesla_202611_WordWizardWIZ_CVE201711882_RTF_18ade8a2|Windows 2026-11 AgentTesla 罕见 .wiz Word 向导扩展名伪装 RTF（Purchaseorder260114318.wiz / CVE-2017-11882 实样）]]（`18ade8a2c1c7`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_AgentTesla_202512_DocumentOpen_RemoteSignedPS1_DOCM_e193a354|Windows 2025-12 AgentTesla 宏文档 122220253214.docm（Document_Open + XMLHTTP 拉取 77[.]83[.]39[.]207/RAY/Y1.ps1 实样）]]（`e193a354d9f7`，`Windows`，永久落盘验证）
- [[samples/[sample] Windows_AgentTesla_202612_SpanishPaymentReceipt_DictWordStuffing_JS_8fef8bca|Windows 2026-12 AgentTesla 西语付款回单 Recibo de pago.js（230KB 生僻词典单词填充混淆实样）]]（`8fef8bcab79d`，`Windows`，永久落盘验证）
- [[samples/[sample] macOS_XLoader_Stripped_x86_64_Credential_Stealer_46adfe47|macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）]]（`46adfe4740a1`，`macOS`，永久落盘验证）
- [[samples/[sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842|[sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842（2026-11-25 Formbook KMK团伙工业输送机询价.wsf：疑似LLM整洁注释+拉取mebel-leningradka[.]ru/6KMK6.ps1窃密）]]（`sha256:04f0c8428b09` · 本地实样已落盘）
- [[samples/[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca|[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（MetaStealer通用安装压缩包install.zip实样：2.56MB关联随机.xyz域csyeywqwyikqaiim[.]xyz投递凭据窃密器）]]（`sha256:9ae74fca4c5b` · 本地实样已落盘）
- [[samples/[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2|[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）]]（`sha256:8e6473c26b95` · 本地实样已落盘）
- [[samples/[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba|[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）]]（`sha256:31ef50baf936` · 本地实样已落盘）
- [[samples/[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83|[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）]]（`sha256:50ab6b830ae0` · 本地实样已落盘）
- [[samples/[sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00|[sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00（2026-11-26 Formbook外贸招标双扩展名.pdf.wsf：土耳其电梯维保标书诱饵+疑似LLM风格整洁工程注释buildContext拉取55kmk.ps1）]]（`sha256:d8911e00ee87` · 本地实样已落盘）
