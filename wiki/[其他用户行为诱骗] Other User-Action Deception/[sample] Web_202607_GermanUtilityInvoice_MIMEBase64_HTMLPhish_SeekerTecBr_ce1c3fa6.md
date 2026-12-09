# [sample] 冒充德国通信商 telkodata 的 MIME-Base64 账单钓鱼附件（ce1c3fa6）

* **攻击类型**：Web 邮件附件封装绕过与 B2B 账单钓鱼 · 利用 MIME-Base64 包裹实名德语通信账单并埋入极微字体段外域脚本
* **活跃时间与地区**：2026-07-02 首次捕获 · 定向针对德语区个人或企业收件人（冒用德国企业 `telkodata GmbH`）；具体受害规模与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`GER26GEC0003746.html`（HTML 附件，体积 `8,509` 字节）
  * **冒用实体与商事信息**：`telkodata GmbH, provider solutions`（`Vredener Str. 119, 48703 Stadtlohn, Germany`、`Amtsgericht Coesfeld, HRB 13220`、`USt-IdNr.: DE 304476283`）；账单抬头收件人 `Herr Edgar Melis`
  * **恶意家族**：`GermanB2B-MIMEBase64-HTMLPhish`
  * **解码后外部脚本 URL**：`hxxps://seeker[.]tec[.]br/?u=ehasc2v7rvc22qo6heldr5i`
  * **SHA-256**：`ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanB2B-MIMEBase64-HTMLPhish_ce1c3fa67f4b_ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanB2B-MIMEBase64-HTMLPhish_ce1c3fa67f4bf52e.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MIME-Base64 封装实名德语账单投递

* **行为序列与强迫交互**：
  1. 攻击者投递原始 MIME 格式的 `GER26GEC0003746.html`（8,509 字节），声明 `content-type: application/octet-stream` 与 `content-transfer-encoding: base64`，将完整账单 HTML 编码封装以绕过邮件文本扫描。
* **真实诱骗原话 / 界面文案**：原文未披露投递外层邮件正文。

#### 阶段 2：呈现高拟真德语通信账单与路由器安全提醒

* **行为序列与强迫交互**：
  1. 附件解码渲染后显示致 `Herr Edgar Melis` 的 2025 年 11 月份账单明细表（账单号 `25/30401/2025`、接入号 `936875`、金额 `44,52 Euro`、到期日 `11.12.2025`），附带 FritzBox 路由器固件更新提示与完整工商页脚及保密免责声明，高度还原真实商业邮件模板。
* **真实诱骗原话 / 界面文案**：

> **【Base64 解码后的德语账单明细与安全提示原文】**
> * `"Ihre Rechnung / Sehr geehrter Herr Edgar Melis, Ihre Rechnung steht für Sie bereit, hier die Details:"`（德语：“您的账单 / 尊敬的 Edgar Melis 先生，您的账单已为您准备就绪，以下是明细：”）
> * `"Datum: 30.11.2025 / Fällig ab dem: 11.12.2025 / Zeitraum: November 2025 / Rechnungsnummer: 25/30401/2025 / Anschluss: 936875 / Betrag: 44,52 Euro"`（德语账单表格：开票日、到期日、账期、账单号、接入号及金额 44.52 欧元）
> * `"Sofern die Rechnung nicht im Anhang dieser Mail ist, können Sie diese auch von einem Internetzugang auf unserer Webseite herunterladen."`（德语：“若账单未在本邮件附件中，您也可通过互联网访问我们的网站下载。”）
> * `"Hinweis: Für Ihre FritzBox gibt es regelmäßig Updates vom Hersteller... Bitte denken Sie daran, die FritzBox regelmäßig zu aktualisieren..."`（德语：“提示：您的 FritzBox 定期提供厂商更新……请记得定期更新您的 FritzBox……”）
> * `"telkodata GmbH, provider solutions / Amtsgericht Coesfeld, HRB 13220, USt-IdNr.: DE 304476283"`（冒用企业的德国商事登记页脚）

#### 阶段 3：触发 `1pt` 隐藏段落外域脚本与后续边界

* **行为序列与强迫交互**：
  1. 页面渲染至页脚与保密声明之间的 `font-size: 1pt` 极小段落时，自动执行内嵌外部 `<script>` 请求，携带 23 位令牌参数回连巴西域名 `seeker[.]tec[.]br`。
  2. 分析边界说明：解码后的本地 HTML 不含 `<form>`、`<input type="password">` 或直接指向 `seeker[.]tec[.]br` 的可见超链接按钮；后续交互登录页或恶意响应由远端动态下发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（外域脚本随 `1pt` 占位段落静默加载）。

---

### 真实样本静态逆向与代码对抗特征

* **极微字号隐蔽加载与商业声明伪装**：
  * **MIME 封装与模板构造**：样本以 `application/octet-stream` + Base64 容器包裹 UTF-8 HTML，并附带标准 PDF 阅读器指引（`pdfreaders.org` / `adobe.com/reader`）与合法德国电信商 Impressum 文本以提升欺骗度。
  * **跨区域名背离**：将外部 `<script>` 节点置于 `font-size: 1pt` 段落内隐藏视觉占位，其目标域名（巴西 `.br` 域）与德语账单业务实体存在显著地域及品牌冲突。
  * **防御缓解建议**：网关及端侧分析需先对 Base64 块完整解码并检查低可见度段落（如 `1pt` 字体节点）中的外域 `<script>` 引用；对本地打开的 HTML 附件默认限制第三方跨域脚本加载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`GermanB2B-MIMEBase64-HTMLPhish`）
  * **SHA-256**：`ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanB2B-MIMEBase64-HTMLPhish_ce1c3fa67f4b_ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanB2B-MIMEBase64-HTMLPhish_ce1c3fa67f4bf52e.html`
  * **本地历史归档样本路径**：[ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ce1c3fa67f4bf52e/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html)
