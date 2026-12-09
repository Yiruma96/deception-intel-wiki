# [sample] 冒充德国旅游社 Müller-Touristik 的 Word 15 VML 封装账单钓鱼附件（3ee30b09）

* **攻击类型**：Web 邮件附件封装绕过与商旅账单钓鱼 · 利用 MIME-Base64 与 Word 15 VML 导出模板伪装团队结算单并触发外域脚本
* **活跃时间与地区**：2026-07-02 首次捕获 · 面向德语区旅游及商旅机构（冒用德国旅行社 `Müller-Touristik GmbH & Co. KG`）；具体受害规模与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`Anhang_add619f1_0.html`（HTML 附件，体积 `9,951` 字节）
  * **伪装生成器与冒用实体**：`Microsoft Word 15 (filtered medium)` 导出格式；冒用 `Müller-Touristik GmbH & Co. KG`（`info@mueller-touristik.de`、`buchhaltung@mueller-touristik.de`）及收件方 `Reisecenter Schriever` / `Herr Bohne`
  * **恶意家族**：`GermanTravel-Word15-HTMLPhish`
  * **解码后外部脚本 URL**：`hxxps://money[.]mygermanphone[.]de/?u=wlcstlk7m2q2lhl6teflj7i`
  * **SHA-256**：`3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanTravel-Word15-HTMLPhish_3ee30b097c1f_3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanTravel-Word15-HTMLPhish_3ee30b097c1fde37.html`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MIME-Base64 封装 Word 导出样式附件投递

* **行为序列与强迫交互**：
  1. 攻击者投递经 MIME `application/octet-stream` 与 `base64` 编码包裹的德语附件 `Anhang_add619f1_0.html`，利用编码壳逃避明文内容检测。
* **真实诱骗原话 / 界面文案**：原文未披露投递外层邮件正文，附件采用德语通用附件命名 `Anhang_add619f1_0.html`（`Anhang` 意为“附件”）。

#### 阶段 2：本地展开呈现伪造旅行社邮件转发与客户账单

* **行为序列与强迫交互**：
  1. Base64 解码后呈现仿冒 `Microsoft Word 15 (filtered medium)` 导出的德语业务邮件会话，包含伪造的发件人/收件人头部、双人间退订说明（落款 `Ilka Sander`）及团队账单结算表（`Rechnung Nr. 2620424/5 Gruppe Bohne`）。
  2. 页面内含详细的销售与财务部门办公时间及 `0251 5006` 真实号段电话，增强商旅对账可信度。
* **真实诱骗原话 / 界面文案**：

> **【Base64 解码后的网页标题与伪造邮件转发上下文】**
> * `"Kundenrechnung – Müller-Touristik – Rechnung Nr. 2620424/5 Gruppe Bohne"`（网页标题与邮件主题：“客户账单 – Müller-Touristik – 账单号 2620424/5 Bohne 团队”）
> * `"Hallo Herr Bohne, wir haben das Doppelzimmer für die beiden Herren storniert. Anbei die aktuelle Bestätigung. Herzliche Grüße und ein schönes Wochenende ! Ilka Sander"`（德语：“Bohne 先生您好，我们已为两位先生取消双人间预订。随信附上最新确认件。致以诚挚问候并祝周末愉快！Ilka Sander”）
> * `"Von: Müller-Touristik <info@mueller-touristik.de> / Gesendet: Freitag, 6. Februar 2026 16:33 / An: Reisecenter Schriever <info@reisecenter-schriever.de>"`（伪造的转发会话邮件头）
> * `"Sehr geehrter Herr Bohne, angefügt erhalten Sie die geänderte Rechnung zu Ihrer Buchung. Prüfen Sie bitte die gebuchten Leistungen noch einmal auf ihre Richtigkeit..."`（德语：“尊敬的 Bohne 先生，随附您预订的变更账单。请再次核对已预订项目是否正确……”）
> * `"Freundliche Grüße aus Münster / Müller-Touristik GmbH & Co. KG"`（德语：“来自明斯特的诚挚问候 / Müller-Touristik GmbH & Co. KG”）

#### 阶段 3：触发隐藏外域脚本加载与后续交互边界

* **行为序列与强迫交互**：
  1. 浏览器打开解码后的 HTML 时，首句问候语后紧跟的外部 `<script>` 节点静默执行，携带 23 位令牌参数回连 `money[.]mygermanphone[.]de`。
  2. 分析边界说明：完整解码后的本地 HTML 不包含任何 `<form>`、`<input type="password">` 或银行卡安全码（CVV）输入框；实际二阶段交互页面由远端脚本动态返回。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（恶意脚本在问候语后静默触发，无额外弹窗文本）。

---

### 真实样本静态逆向与代码对抗特征

* **Office/VML 模板混杂与防御缓解**：
  * **MIME 与模板结构**：外层以 `Content-Type: application/octet-stream; name=Anhang_add619f1_0.html` 配合 Base64 封装；内层 HTML 声明了完整 `urn:schemas-microsoft-com:vml`、`office`、`word` 命名空间及 `Microsoft Word 15 (filtered medium)` 元标签，模拟办公软件原生导出文档。
  * **脚本隐匿模式**：在看似普通的德语表格与邮箱链接（`mail.google.com`）排版中，于问候语段落间嵌入外域 `<script>` 加载点，形成“办公文档样式—外域脚本执行”的语义背离。
  * **防御缓解建议**：安全检测应先剥离 MIME/Base64 壳并清理 Office/VML 冗余命名空间，重点审计导出型 HTML 中出现的外部 `<script src>` 引用；在客户端启用策略禁用本地打开 HTML 附件的远程脚本执行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`GermanTravel-Word15-HTMLPhish`）
  * **SHA-256**：`3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/GermanTravel-Word15-HTMLPhish_3ee30b097c1f_3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/GermanTravel-Word15-HTMLPhish_3ee30b097c1fde37.html`
  * **本地历史归档样本路径**：[3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3ee30b097c1fde37/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html)
