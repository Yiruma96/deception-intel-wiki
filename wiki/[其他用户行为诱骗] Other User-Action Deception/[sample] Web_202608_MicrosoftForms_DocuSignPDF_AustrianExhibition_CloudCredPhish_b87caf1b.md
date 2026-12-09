# [sample] 滥用微软表单 forms.cloud.microsoft 的模糊德语提案 PDF 诱饵（b87caf1b）

* **攻击类型**：PDF 诱饵文档投递与合法云服务滥用钓鱼 · 借模糊德语项目提案与 `Docusign eSignature` 元数据诱导点击微软官方表单外链
* **活跃时间与地区**：2026-08-12 首次捕获 · 面向德语区商务机构（文件名指向奥地利会展企业 `Austrian Exhibition Experts GmbH`）；具体受害规模与涉案金额未披露
* **涉事软件与样本**：
  * **诱饵样本文件名与体积**：`Austrian Exhibition Experts GmbH_3971574.pdf`（PDF 文档，共 2 页，体积 `1,607,684` 字节 / 约 1.53 MiB）
  * **PDF 生成器元数据与滥用域名**：`/Producer (Docusign eSignature)`；滥用合法微软云服务域名 `forms[.]cloud[.]microsoft`
  * **恶意家族**：`MSForms-DocuSignPDF-Phish`
  * **PDF 内嵌跳转 URI**：`hxxps://forms[.]cloud[.]microsoft/Pages/ShareFormPage[.]aspx?id=23P3WUwj6kCRV6Ghh-ZsaFsnZTugduRCqvnrlsPi7s9UMFo5OUtRNjdMUU5XWkI3OUZLQVZYR005SC4u&sharetoken=UObNZoH3XiC5VxTb7duv`
  * **SHA-256**：`b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/MSForms-DocuSignPDF-Phish_b87caf1be3de_b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/MSForms-DocuSignPDF-Phish_b87caf1be3de637e.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿真商务 PDF 文档投递

* **行为序列与强迫交互**：
  1. 攻击者以 `Austrian Exhibition Experts GmbH_3971574.pdf` 命名投递 1.53 MiB 的 PDF 附件，将 PDF `/Producer` 元数据设为 `Docusign eSignature` 以模拟常见电子签发平台文档。
  2. 因文档内仅含合法微软域名链接而无本地恶意脚本或自建黑产域名，易绕过常规 URL 黑名单与网关查杀。
* **真实诱骗原话 / 界面文案**：原文未披露外层投递邮件正文，文档元数据包含生成器标识 `"Docusign eSignature"`。

#### 阶段 2：模糊提案视觉预览与交互按钮诱导点击

* **行为序列与强迫交互**：
  1. 受害者打开 PDF 第 1 页（第 2 页为空白页）后，可见深色页眉“项目提案”与下方经过高斯模糊处理的“问题陈述”“我们的方案”正文段落，制造内容受限预览效果。
  2. 页面底部突出放置橙色按钮“查看完整提案”，迫使希望阅读清晰正文的受害者点击跳转。
* **真实诱骗原话 / 界面文案**：

> **【PDF 第 1 页实测界面文字与按钮文案】**
> * `"PROJEKTVORSCHLAG"`（德语，页眉标题：“项目提案”）
> * `"Vorbereitet für |"`（德语，抬头栏：“为……准备 |”）
> * `"PROBLEMSTELLUNG"`（德语，模糊正文小节标题：“问题陈述”）
> * `"UNSER ANSATZ"`（德语，模糊正文小节标题：“我们的方案”）
> * `"Vollständigen Vorschlag anzeigen"`（德语，橙色 CTA 按钮：“查看完整提案”）

#### 阶段 3：跳转微软官方 Forms 域名与远端凭据收集边界

* **行为序列与强迫交互**：
  1. 点击橙色按钮触发 PDF `/URI` 动作，直接跳转至微软一级受信任域名下的共享表单页面 `forms[.]cloud[.]microsoft/Pages/ShareFormPage[.]aspx?...`。
  2. 分析边界说明：当前 PDF 样本本体仅负责外链导流，内部不含密码输入控件或可运行脚本；在官方云表单域名背书下诱导填写企业邮箱凭据的行为发生于远端托管表单阶段。
* **真实诱骗原话 / 界面文案**：原文未披露远端 Microsoft Forms 表单内部的具体提问文案。

---

### 真实样本静态逆向与代码对抗特征

* **合法 SaaS 域名信任绕过与视觉模糊诱饵**：
  * **元数据与视觉组合**：样本利用 `1,607,684` 字节栅格图像构建模糊商务提案页面，并将 `/Producer` 字段伪装为 `Docusign eSignature`，降低接收方对文件来源的怀疑。
  * **零恶意域名特征**：PDF 动作对象中唯一的 `/URI` 指向携带 `id` 与 `sharetoken` 参数的 `forms[.]cloud[.]microsoft` 官方表单地址，规避基于域名信誉黑名单的静态拦截。
  * **防御缓解建议**：安全策略应对带有模糊遮罩文本的 PDF 外链实施品牌与场景一致性校验（如电子签/商务提案不应跳转至公开匿名在线问卷），并在浏览器打开受信任 SaaS 表单域时对要求输入账号密码的字段进行实时交互风险拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地恶意样本静态分析归档）。
* **真实下载样本**：
  * **来源池与家族**：`live_malwarebazaar`（`MSForms-DocuSignPDF-Phish`）
  * **SHA-256**：`b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/MSForms-DocuSignPDF-Phish_b87caf1be3de_b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/MSForms-DocuSignPDF-Phish_b87caf1be3de637e.pdf`
  * **本地历史归档样本路径**：[b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b87caf1be3de637e/b87caf1be3de637e3e0a11b18d34ffeda7ef46f44e43d77f39c99c60772f9b42.pdf)
