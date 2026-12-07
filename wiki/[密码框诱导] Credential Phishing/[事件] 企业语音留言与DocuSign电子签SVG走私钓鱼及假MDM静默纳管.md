# [事件] 企业语音留言与 DocuSign 电子签 SVG 走私钓鱼及假 MDM 静默纳管（Rippling / EvilProxy）

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2025–2026 · 全球企业办公邮箱（微软曾单次 3 天拦截 120 万封 SVG 钓鱼信）
* **涉事软件与样本**：伪装语音留言与电子签合同的 `.svg` 矢量图附件（`PLAY_Voice-….svg`、`23mb – PDF- 6 pages.svg`）、`EvilProxy` / `Tycoon 2FA` 中间人门户，以及伪装电子签安装器的恶意 MDM 注册包 `eD0cuSign_Installer.msi` 与 `Rippling` `enroll14.php`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 利用「邮件网关把 `.svg` 当静态图片放行、而双击后系统默认用浏览器当可执行 XML/JS 网页渲染」的错位，群发伪装 34 秒未接语音留言或紧急待签财务合同邮件（顶部填充 `opacity="0"` 的透明商业图表注释欺骗 AI 邮件扫描器）。 | **【未接语音留言与紧急待签合同主题】**<br>「mCaller left [name] - 34s Preview」<br>「eSignature Required: Capital Funding Docs Via e-Docs」<br>「Please Sign Document」 |
| **2. 诱导进入/下载** | 员工双击打开 `.svg` 附件后，画布展示醒目播放按钮或先闪烁一枚蓝色成功对勾伪装正在提取音频，毫秒级自动跳转至带受害者公司真实 Logo 的 AitM 登录页；高阶分支则借假 `DocuSign` 页面诱导下载 `eD0cuSign_Installer.msi` 或点击 `enroll14.php`。 | **【SVG 画布内嵌播放诱导文案】**<br>「Click the link below to listen to the voicemail.」<br>「Play Audio」→「Human access check」 |
| **3. 端内强迫交互** | AitM 支线要求登录 Microsoft 365 账号验证身份方可收听语音或解锁模糊合同（点击 `unblur`）；MDM 纳管支线则在后台静默将员工办公电脑注册进攻击者控制的 `Rippling` 或 `Hexnode` 移动设备管理租户，无需二次弹窗即获取 `SYSTEM` 最高权限。 | — |
| **4. 盗刷/收割** | 窃取企业高管邮箱会话发起供应链电汇诈骗（BEC），或借恶意 MDM 租户直接向终端下发 `ScreenConnect` 持久化远控。 | — |

### 汇聚信源与样本
* [Sophos X-Ops: SVG Phishing — How Attackers Abuse Scalable Vector Graphics for Voicemail Lures (2025-02)](https://www.sophos.com/en-us/blog/svg-phishing)
* [Cloudflare Cloudforce One: SVGs — The Hacker's Canvas for Credential Phishing (2025-05)](https://www.cloudflare.com/cloudforce-one/research/svgs-the-hackers-canvas/)
* [Microsoft Security Blog: AI vs. AI — Detecting an AI-Obfuscated SVG Phishing Campaign (2025-09-24)](https://www.microsoft.com/en-us/security/blog/2025/09/24/ai-vs-ai-detecting-an-ai-obfuscated-phishing-campaign/)
* [Kaseya / INKY: SVG Smuggling Voicemail Phishing Campaign Hits 5,527 Organizations (2026)](https://www.kaseya.com/blog/svg-smuggling-voicemail-phishing-campaign/)
* [Huntress: Attackers Turn Rippling & Hexnode MDM Enrollment via Fake DocuSign into Remote Access (2026-10)](https://www.huntress.com/blog/attackers-turn-mdm-into-remote-access)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Web_202503_SVGPhish_BWD_AIPoeticProseComments_DataURIBase64Script_d3e9144f|Web 2025-03 生成式英文散文注释对抗 SVG 钓鱼 bwd.svg（4 KB 随机抒情句子 XML 注释 + data: Base64 内联脚本动态注入 href 实样）]]（`2025-03-24` | `Web` | `d3e9144f5d9d`）
- [[samples/[sample] Web_SVG_202503_Onload_HexToString_VectorPath_Redirect_d7c17b9e|Web 2025-03 含真实矢量路径掩护的 onload + hexToString 解码跳转 SVG 钓鱼实样（d7c17b9e）]]（`d7c17b9e274b`，`Web`，永久落盘验证）
- [[samples/[sample] Web_SVG_202503_Receipt_KratosKit_AzSharePoint_Prefill_fa0f8f21|Web 2025-03 Receipt_.svg 凭据钓鱼（Kratos 套件隐藏锚点 + 仿 Azure SharePoint 预填企业邮箱实样）]]（`fa0f8f2150a1`，`Web`，永久落盘验证）
- [[samples/[sample] WebSVG_ClickBlobTab_2026Apr_InteractiveBlobPhish_837a3d2d|[sample] WebSVG_ClickBlobTab_2026Apr_InteractiveBlobPhish_837a3d2d（2026-04-13 1.04MB交互触发式SVG钓鱼载体：点击事件动态合成Blob text/html并window.open新标签页规避无头沙箱）]]（`sha256:837a3d2da109` · 本地实样已落盘）
- [[samples/[sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c|[sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c（2026-04-20 西语司法催收SVG实样PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg：海量透明图元噪音伪装+CDATA加密Blob走私）]]（`sha256:a7e5ec1cea5b` · 本地实样已落盘）
- [[samples/[sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba|[sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba（2026-01 含Emoji符号文件名CONFIRMACION_DE_PAGO_REGISTRADO ✅💰.svg混淆加载器）]]（`sha256:ca81a4ba7e0e` · 本地实样已落盘）
- [[samples/[sample] WebSVG_SwiftMT103WireCopy_9674d2b5|[sample] WebSVG_SwiftMT103WireCopy_9674d2b5（127KB假SWIFT国际电汇回单MT103 Mai.pdf SVG卡片诱导下载与企业财务凭据窃密）]]（`sha256:9674d2b52d51` · 本地实样已落盘）
- [[samples/[sample] WebSVG_ReadonlyEmailPwdForm_bec87295|[sample] WebSVG_ReadonlyEmailPwdForm_bec87295（2025-03 227KB伪PDF订单SVG：只读邮箱框+真实password输入框+Gyazo外链品牌图标）]]（`sha256:bec872956a19` · 本地实样已落盘）
- [[samples/[sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3|[sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3（2025-07 StrelaStealer 180空格伪.xls后缀SVG：内嵌真实密码框+预填目标邮箱jon.uriona@bullhost.es）]]（`sha256:720f11a333da` · 本地实样已落盘）
- [SVG HTML走私钓鱼 (`DEMANDA_JUDICIAL_900124005.svg` / `d2f80aec`) — 2026-10 司法传票foreignObject+明文解压密码与showSaveFilePicker绕过实测逆向](samples/[sample]%20SVG_Smuggling_DemandaJudicial_d2f80aec.md)
- [[[sample] WebPhish_SVG_AzureVerify_7b440d8a]] — 2026-03-05 捕获的 6.7 KB SVG 钓鱼附件 `mcasset3.svg`，在 `<foreignObject>` 中高仿 `Microsoft Secure Document Sharing` 与 `Microsoft Azure Advanced Security` 倒计时核验页，从 URL 锚点提取 `#&chila=<目标邮箱>` 并经 Base64 解码自动重定向至预填邮箱的 M365 凭据窃取门户。
- [[[sample] WebPhish_SVG_ContractESign_28a48666]] — 215 KB 企业定向电子签合同钓鱼 SVG（`Contract_Agreement-2025_3395SLE_e-SignatureRequired898841_395.pdf.svg`），精准定制收件人公司与邮箱 `heidi.envis@quintessencegb.com` 及截止日紧迫提示，以多变量垃圾混淆 + `atob()` 隐藏真实钓鱼表单入口。
- [[[sample] WebPhish_SVG_GermanInvoice471B_9966344d]] — 2026-02-10 捕获的极简 **471 字节**德语发票/收据 SVG 附件（`6014_25-006327RP_Rechnung_Quittung_Gutschrift_(Normalpapier)_Firma_1.svg`），零可见文本、零图像绘制，仅靠 `<foreignObject>` 将浏览器瞬间重定向至含唯一追踪码的外部钓鱼登录站 `tomswyers[.]com/?u=...`。
