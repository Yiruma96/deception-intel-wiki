# [sample] Web_202610_PaymentReceipt_PDF_OpenAction_VercelWhiteDomain_245f1627（伪造付款回执与 Adobe Reader 更新弹窗全页隐形链接跳转 Vercel 白域钓鱼 PDF 实样）

* **攻击类型**：密码框诱导（PDF 附件全页隐形 `/URI` 链接注释劫持 + 合法 PaaS 云白域 `*.vercel.app` 托管凭据钓鱼）
* **活跃时间与地区**：2026-10-02（MalwareBazaar 首次捕获，PDF 元数据创建时间为 `2026-09-30 05:05:28-07:00`）· 面向企业财务/采购回执与办公软件更新受众 · 单页 PDF 体积 182,397 字节
* **涉事软件与样本**：PDF 内嵌全页图片仿冒 Adobe Reader Updater（`11.0.23` 版本安全更新提示弹窗）；PDF 生成工具元数据为 `jsPDF 2.5.1`；恶意家族归类 `Vercel-OpenAction-PDFPhish`（MalwareBazaar 情报标签：`action1, fake-receipt, fake-update, pdf, rmm`）；原始情报文件名 `payment-receipt.pdf`；页面全覆盖链接跳转端点为 Vercel 托管白域 `hxxps://update-two-tau[.]vercel[.]app/payment-receipt`；SHA-256 `245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Vercel-OpenAction-PDFPhish_245f16270bf0_245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Vercel-OpenAction-PDFPhish_245f16270bf0dfec.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：付款回执 PDF 投递与伪造 Adobe 更新安全弹窗诱导

* **行为序列与强迫交互**：
  1. 攻击者以财务“付款回执”（`payment-receipt.pdf`）为文件名投递 182,397 字节的 PDF 附件。
  2. 受害者打开 PDF 后，Catalog `/OpenAction [3 0 R /FitH null]` 将单页文档全屏自适应展平显示。页面底层绘制全幅栅格图像 `/I0`，内容为模糊处理的采购申请/报价单据，并在中央叠加高仿 macOS 桌面风格弹窗 `"Adobe Reader Updater"`。
  3. 弹窗声称存在面向 `Adobe Reader 11.0.23` 的安全漏洞修复更新，提供 `Details` 链接以及 `No`、`Yes` 两个伪造按钮，同时 PDF 内容流在透明图形状态 `/GS1`（`/ca 0.`，透明度为 0）下叠加大量隐藏的拉丁语填充文本（`Curabitur sit amet placerat tortor...`），用以干扰基于正文词频的垃圾邮件与文档内容过滤。
* **真实诱骗原话 / 界面文案**：

> **【PDF 嵌入伪造系统更新弹窗文案】**
> * `"Adobe Reader Updater"`（伪造桌面更新弹窗标题栏）
> * `"An update for Adobe Reader to version 11.0.23 is available. Do you want to install it now?"`（主诱导提问：Adobe Reader 11.0.23 版本更新已可用。您现在要安装吗？）
> * `"This update addresses customer issues and security vulnerabilities. Adobe recommends that you always install the latest updates."`（安全恐吓与权威背书说明：此更新修复了客户问题和安全漏洞。Adobe 建议您始终安装最新更新。）
> * `"Details"` / `"No"` / `"Yes"`（诱导点击的伪造链接与按钮文案）

![阶段 1 实景（本机实拍）：脱机浏览器渲染 payment-receipt.pdf 样本页面（SHA-256 前缀 245f16270bf0），背景为模糊的采购/单据文档，前景叠加高仿 macOS 风格的 Adobe Reader Updater 弹窗，诱导点击 Yes/No 或 Details](../../assets/samples/web/245f16270bf0_offline_browser.png)

#### 阶段 2：全页隐形超链接注释劫持跳转至 Vercel 云白域

* **行为序列与强迫交互**：
  1. 伪造弹窗上的 `Yes`、`No` 与 `Details` 并非独立控件，PDF 第 3 号页对象 `/Annots` 定义了一个透明无边框（`/Border [0 0 0]`）的 `/Subtype /Link` 注释，其触发矩形 `/Rect [0. 841.8899... 595.2799... 0.0145...]` 严丝合缝地覆盖整张 A4 页面。
  2. 无论受害者点击 `Yes` 确认更新、点击 `No` 试图关闭弹窗，还是点击背景任意位置试图看清模糊单据，都会立即触发 `/A <</S /URI /URI (https://update-two-tau.vercel.app/payment-receipt) >>`，强制浏览器打开攻击者部署在 Vercel 公有云托管平台上的链接。
* **真实诱骗原话 / 界面文案**：本阶段为 PDF 隐形全页点击劫持跳转，无独立追加文案。

#### 阶段 3：Vercel 合法白域落地页凭据收割（两段式外链边界）

* **行为序列与强迫交互**：
  1. 跳转目标 `update-two-tau[.]vercel[.]app/payment-receipt` 依托 `*.vercel.app` 合法 PaaS 域名信誉与默认 HTTPS 证书，有效规避基于恶意域名黑名单与信誉库的邮件及浏览器拦截。
  2. 受害者在白域落地页遭遇与“加密发票/Adobe 文档解锁”一致的登录认证模态框（要求输入目标邮箱与密码以解锁查看底层模糊单据），完成凭据或后续远控/恶意组件诱导。注：在线落地页 HTML 未包含在本地 PDF 文件内。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列二阶段加密 PDF 解锁模态框参照文案】**
> * `"ADOBE PDF — SIGN IN TO VIEW DOCUMENT"`（Adobe PDF——登录以查看文档）
> * `"View Document"`（提交解锁按钮：查看文档）

![阶段 3 实景（同序列真实界面参照）：点击加密回执/文档后在浏览器中展开的 Adobe PDF 解锁登录模态框，模糊发票背景上弹出 SIGN IN TO VIEW DOCUMENT 弹窗，含预填邮箱框、Password 输入框及红色 View Document 按钮](../../assets/samples/web/db7d62a6f2ef_offline_browser.png)

---

### 真实样本静态逆向与代码对抗特征

* **PDFCatalog 与全页覆盖 `/Annots` 隐形跳转结构**：PDF 由 `jsPDF 2.5.1` 生成，`/OpenAction` 仅作页面自适应缩放展示，真正的钓鱼重定向位于覆盖整张页面尺寸（`595.28 × 841.89` pt）的 `/Link` 注释中：

```text
23 0 obj
<<
/Type /Catalog
/Pages 1 0 R
/OpenAction [3 0 R /FitH null]
/PageLayout /OneColumn
>>
endobj

3 0 obj
<</Type /Page
/Parent 1 0 R
/Resources 2 0 R
/MediaBox [0 0 595.2799999999999727 841.8899999999999864]
/Annots [
<</Type /Annot /Subtype /Link /Rect [0. 841.8899999999999864 595.2799999999999727 0.0145410628019818] /Border [0 0 0] /A <</S /URI /URI (https://update-two-tau.vercel.app/payment-receipt) >> >>
]
/Contents 4 0 R
>>
endobj
```

* **全透明图形状态 `/ca 0.` 隐藏良性拉丁语混淆文本**：先通过 `/I0 Do` 绘制包含虚假 Adobe Reader Updater 弹窗的整页位图，随即切换至 `/GS1 gs`（`/ca 0.` 完全透明）绘制大段 Lorem Ipsum 文本以稀释 PDF 静态特征并规避纯图像型钓鱼检测：

```text
19 0 obj
<<
/ca 0.
>>
endobj

% FlateDecode 解压后的页面内容流片段：
/I0 Do
Q
q
/GS1 gs
BT
/F1 12 Tf
0. 841.89 Td
(Curabitur sit amet placerat tortor. Mauris semper placerat laoreet. ...) Tj
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页分析报告（本案为 MalwareBazaar 在野捕获单包实样本地静态逆向归档）
* **真实下载样本**：
  * MalwareBazaar 在野捕获实样（捕获日期 `2026-10-02`，SHA-256：`245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/Vercel-OpenAction-PDFPhish_245f16270bf0_245f16270bf0dfece1ac13f06e2554d059f82b6bc53b1f19b0d835f409b5d80f.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/Vercel-OpenAction-PDFPhish_245f16270bf0dfec.pdf`
