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
- [[samples/[sample] macOS_XLoader_Stripped_x86_64_Credential_Stealer_46adfe47|macOS XLoader（124KB 深度去符号 x86_64 Mach-O 凭据窃取与键盘记录实样）]]（`46adfe4740a1`，`macOS`，永久落盘验证）
- [[samples/[sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842|[sample] WinWSF_Formbook_2026Nov_TurkishConveyorQuote_6KMK6_04f0c842（2026-11-25 Formbook KMK团伙工业输送机询价.wsf：疑似LLM整洁注释+拉取mebel-leningradka[.]ru/6KMK6.ps1窃密）]]（`sha256:04f0c8428b09` · 本地实样已落盘）
- [[samples/[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca|[sample] WinZIP_MetaStealer_InstallZip_DGAXyz_9ae74fca（MetaStealer通用安装压缩包install.zip实样：2.56MB关联随机.xyz域csyeywqwyikqaiim[.]xyz投递凭据窃密器）]]（`sha256:9ae74fca4c5b` · 本地实样已落盘）
- [[samples/[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2|[sample] WinZIP_MetaStealer_2025Sep_AnydeeskInk_FilePumpedMicrosoft_8e6473c2（2025-09-12 MetaStealer仿微软microsoft.zip实样：经双e拼写仿冒域anydeesk[.]ink投递+文件膨胀file-pumped对抗杀软）]]（`sha256:8e6473c26b95` · 本地实样已落盘）
- [[samples/[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba|[sample] WinJS_MetaStealer_2026Apr_5MB_DocumentPDF72_31ef50ba（2026-04-01 MetaStealer 5.92MB巨型双扩展名脚本Document.PDF_72.js：内嵌巨量Base64壳体规避网络查杀窃取凭据）]]（`sha256:31ef50baf936` · 本地实样已落盘）
- [[samples/[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83|[sample] WinLNK_DarkGate_Hungary_IntegrationPdfSkype_50ab6b83（DarkGate匈牙利企业定向LNK实样Integration.pdf www.skype.com.lnk：复用PDF Viewer图标与154.216.16.83基础设施部署窃密载荷）]]（`sha256:50ab6b830ae0` · 本地实样已落盘）
- [[samples/[sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00|[sample] WinWSF_Formbook_2026Nov_TurkishElevatorTender_LLMStyle_d8911e00（2026-11-26 Formbook外贸招标双扩展名.pdf.wsf：土耳其电梯维保标书诱饵+疑似LLM风格整洁工程注释buildContext拉取55kmk.ps1）]]（`sha256:d8911e00ee87` · 本地实样已落盘）
