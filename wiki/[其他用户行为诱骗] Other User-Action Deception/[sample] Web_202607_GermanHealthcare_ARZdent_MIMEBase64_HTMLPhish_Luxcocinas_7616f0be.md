# [sample] 冒充德国牙科结算商 ARZ.dent GmbH 的 MIME-Base64 账单钓鱼附件（7616f0be）

* **攻击类型**：Web 邮件附件封装绕过与商业账单钓鱼 · 利用 MIME `application/octet-stream` Base64 包裹高仿德语账单并内嵌外域脚本
* **活跃时间与地区**：2026-07-02 首次捕获 · 面向德语区医疗/企业财务人员（冒用德国汉堡企业 `ARZ.dent GmbH / teemer`）；具体受害规模与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`AR10-10584065.html`（MIME 头内定义文件名；原档案亦记为 `AR10-10584065_2.html`，体积 `2,846` 字节）
  * **冒用实体与商事信息**：`teemer` / `ARZ.dent GmbH`（`Sierichstraße 39, 22301 Hamburg`、`Amtsgericht Hamburg: HRB 157076`、`Geschäftsführer: Stefan Mühr`、`info@teemer.de`、`www.teemer.de`）
  * **恶意家族**：`GermanHealthcare-MIMEBase64-HTMLPhish`
  * **解码后外部脚本 URL**：`hxxps://luxcocinas[.]com/?u=qhergdzlfiubwkow73y3w4i`
  * **SHA-256**：`7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanHealthcare-MIMEBase64-HTML_7616f0be60de_7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanHealthcare-MIMEBase64-HTML_7616f0be60de42a5.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MIME Base64 封装账单附件投递

* **行为序列与强迫交互**：
  1. 攻击者向目标投递经 MIME 容器包裹的 HTML 附件，外层声明 `Content-Type: application/octet-stream; name="AR10-10584065.html"` 与 `Content-Transfer-Encoding: base64`，隐藏内层 HTML 标签与外域链接。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文，附件命名模拟编号账单 `AR10-10584065.html`。

#### 阶段 2：客户端解码呈现高仿德国企业账单页

* **行为序列与强迫交互**：
  1. 附件解码后渲染为德语商业账单通知页，引用账单号 `32314718` 并盗用德国真实牙科结算商 `ARZ.dent GmbH`（品牌 `teemer`）完整法定工商页脚（Impressum），借此降低收件人戒心。
* **真实诱骗原话 / 界面文案**：

> **【Base64 解码后的德语账单正文与冒用企业落款】**
> * `"Sehr geehrte Damen und Herren ,"`（德语：“尊敬的女士们、先生们，”）
> * `"anbei erhalten Sie die Rechnung 32314718."`（德语：“随信附上账单 32314718。”）
> * `"Mit freundlichen Grüßen"`（德语：“致以诚挚问候”）
> * `"teemer / Telefon +49 40 248220 000 / info@teemer.de /// www.teemer.de"`（冒用企业品牌及联系方式）
> * `"ARZ.dent GmbH /// Sierichstraße 39 /// 22301 Hamburg / Amtsgericht Hamburg: HRB 157076 / Geschäftsführer: Stefan Mühr"`（盗用的德国法定商事登记信息）

#### 阶段 3：页面渲染自动加载外域跟踪与二阶段脚本

* **行为序列与强迫交互**：
  1. 浏览器渲染解码后的 HTML 页面时，静默触发署名区域与商事页脚之间嵌入的外部 `<script>` 请求，携带 23 位识别参数回连 `luxcocinas[.]com`。
  2. 分析边界说明：本地样本解码后的 HTML 主体仅包含外部脚本加载点，不含 `<form>` 或 `<input type="password">` 表单控件；后续交互界面或凭据采集逻辑完全取决于远端动态响应。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（外域脚本在后台自动加载，界面仅呈现阶段 2 账单落款）。

---

### 真实样本静态逆向与代码对抗特征

* **MIME 双层封装与跨实体外链对抗**：
  * **封装特征**：样本原始字节（2,846 字节）以纯文本 MIME 头起始（`Content-Type: application/octet-stream` + `Content-Transfer-Encoding: base64`），使未递归解码 Base64 的传统静态检查无法直接看到内层 HTML 结构。
  * **内容与行为分离**：内层 HTML 保留了 `E-Mail%20FH-Dateien/themedata.thmx` 等办公邮件导出残余引用与真实 Impressum 信息，却在尾部隐藏跨行业第三方域外链脚本。
  * **防御缓解建议**：邮件安全网关及终端分析引擎应先对 `application/octet-stream` 类可疑附件执行强制 MIME/Base64 递归解码，并核验正文宣称的企业域名（`teemer.de`）与实际加载外部脚本主机（`luxcocinas[.]com`）是否一致；本地打开 HTML 附件时通过隔离沙箱或禁用非白名单外部脚本加载（CSP）阻断二阶段回连。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`GermanHealthcare-MIMEBase64-HTMLPhish`）
  * **SHA-256**：`7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanHealthcare-MIMEBase64-HTML_7616f0be60de_7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanHealthcare-MIMEBase64-HTML_7616f0be60de42a5.html`
  * **本地历史归档样本路径**：[7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7616f0be60de42a5/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html)
