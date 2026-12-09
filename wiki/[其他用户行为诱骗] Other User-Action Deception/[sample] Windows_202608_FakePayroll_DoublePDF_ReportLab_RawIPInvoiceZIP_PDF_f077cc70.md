# [sample] ReportLab 自动生成假工资单双扩展名 PDF 钓鱼样本（Payroll_statement.pdf.pdf · 裸 IP 非标端口投递 Invoice.zip · f077cc70）

* **攻击类型**：其他用户行为诱骗（自动化批量生成双扩展名 PDF 外链载荷投递 / PDF Phish Dropper） · 利用 Python `ReportLab` 引擎批量生成双扩展名 `.pdf.pdf` 诱饵文件，以全页模糊文档背景配暗色半透明遮罩和红色“安全访问文档”按钮诱导点击，将受害者跳转至境外裸 IP 非标端口 `8080` 下载压缩木马包
* **活跃时间与地区**：2026-08-24 首次捕获（MalwareBazaar 归档；PDF 文档元数据生成时间为 `2026-08-21`） · 面向企业职场与财务人群；原始档案未披露具体受害地区、感染数量或涉案金额
* **涉事软件与样本**：
  * **钓鱼 PDF 载体**：`Payroll_statement.pdf.pdf`（`52,222` 字节，PDF-1.4 格式，元数据标注生成者 `ReportLab PDF Library`、作者 `Matrix PDF Generator`）
  * **样本家族与归属**：`ReportLab-Payroll-PDFPhish`（静默外链投递型）
  * **内嵌裸 IP 载荷下载链接（已去活）**：`hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip`
  * **SHA-256**：`f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ReportLab-Payroll-PDFPhish_f077cc7061c6_f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ReportLab-Payroll-PDFPhish_f077cc7061c6c9f0.pdf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化程序化生成双扩展名工资单 PDF 投递

* **行为序列与强迫交互**：
  1. 攻击者使用 Python `ReportLab` 库结合 `Matrix PDF Generator` 模板自动化批量生成单页钓鱼 PDF，并以双扩展名 `Payroll_statement.pdf.pdf`（52,222 字节）命名投递。
  2. 文档元数据将标题与主题统一设为 `"Secure Document"` 与 `"Secure Document Access"`，利用薪资对账紧迫心理吸引收件人双击打开。
* **真实诱骗原话 / 界面文案**：

> **【PDF 文档元数据标题（提取自 PDF `/Info` 对象）】**
> * `"Secure Document"`（英语，PDF 标题元数据，意为：“安全文档”）
> * `"Secure Document Access"`（英语，PDF 主题元数据，意为：“安全文档访问”）

#### 阶段 2：全页模糊遮罩与醒目红色按钮制造视觉诱骗

* **行为序列与强迫交互**：
  1. 受害者打开 PDF 后，页面底层渲染一张 `851×1191` 像素的模糊文档背景图片（`FormXob` 对象），营造“薪资单正文已被保护锁住、仅差一步即可解锁查看”的视觉假象。
  2. 背景上方覆盖半透明黑色全屏遮罩（透明度 `0.45`），正中央放置白色提示语及一个带阴影效果的红色圆角按钮，诱导用户主动点击完成解锁。
* **真实诱骗原话 / 界面文案**：

> **【PDF 页面中心提示与按钮文案（解码自内容流对象）】**
> * `"Please click below to securely access this document"`（英语，白色提示文字，意为：“请点击下方以安全访问此文档”）
> * `"Open Secure Document"`（英语，红色圆角按钮文字，意为：“打开安全文档”）

#### 阶段 3：触发裸 IP 非标端口外链下载二阶段压缩包

* **行为序列与强迫交互**：
  1. 红色按钮区域（`Rect [177.6378 415.9449 417.6378 459.9449]`）绑定静态 `/URI` 动作注解。
  2. 用户点击按钮后，PDF 阅读器或默认浏览器直接向外网裸 IP 地址的非标端口 `hxxp://84[.]54[.]33[.]215:8080/Invoice[.]zip` 发起下载请求，获取名为 `Invoice.zip` 的压缩包以继续投递后续木马载荷（注：就本地归档的静态 PDF 字节本身而言，内部仅包含该 `/URI` 外链下载跳转，不包含网页登录密码框或具体钓鱼页 HTML）。
* **真实诱骗原话 / 界面文案**：原文未披露远端下载落地页文案。

---

### 真实样本静态逆向与代码对抗特征

* **PDF 容器与对象结构特征（核验自实样 `f077cc70...pdf`，52,222 字节）**：
  * **批量生成指纹**：文件头注释与 `trailer` 均包含 `ReportLab Generated PDF document http://www.reportlab.com`，`/Info` 字典固定写入 `/Author (Matrix PDF Generator)`。
  * **视觉欺骗与跳转结构**：正文文本流经 `ASCII85Decode` 与 `FlateDecode` 压缩编码，外链目标则以明文 `/S /URI /Type /Action /URI (http://84.54.33.215:8080/Invoice.zip)` 形式绑定至按钮坐标矩形（涉及诱饵文档投递与外链载荷拉取两类攻击模式）。
* **端侧防御与检测要点**：
  * 邮件与端侧静态分析应识别 `ReportLab` 批量生成文档中出现“模糊底图 + 遮罩按钮 + 外网裸 IP/非标端口压缩包 `/URI`”的典型社工模板特征。
  * 阅读器与浏览器协同策略应对 PDF 内嵌跳转至裸 IP 非标端口直接下载 `.zip` 等归档文件的行为进行拦截与风险阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `ReportLab-Payroll-PDFPhish_f077cc7061c6c9f0.pdf` 静态解码核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c/](https://bazaar.abuse.ch/sample/f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c/)
  * **SHA-256**：`f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ReportLab-Payroll-PDFPhish_f077cc7061c6_f077cc7061c6c9f0c280ec6507a74b00887f1ebe1047d58ddd0160f7de4fc70c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ReportLab-Payroll-PDFPhish_f077cc7061c6c9f0.pdf`
