# [事件] 墨西哥仿冒SAT税务局邮件与高仿网页窃取税号及网银密码

* **攻击类型**：政务税务主题电子邮件钓鱼与仿冒机构网页（伪造墨西哥税务管理局 SAT 发件身份、法律催缴通知及商业银行广告，诱导点击恶意链接、下载运行恶意附件文件，并窃取个人隐私、密钥及账户密码）
* **活跃时间与地区**：2019-05-24（SAT 官方示例截图样本发送时间）至 2026-06-29（SAT 官方公告最新更新日期） · 墨西哥 · 定量指标：官方公告未公布具体受害人数或涉案金额统计，主要针对墨西哥全国纳税人群体持续发布已识别的虚假邮件特征与多渠道仿冒模态清单
* **涉事软件与样本**：
  * **被仿冒机构与品牌**：墨西哥税务管理局（**SAT**, Servicio de Administración Tributaria）、墨西哥财政与公共信贷部（**SHCP**）、公共职能部（邮件页脚冒用 `funcionpublica.gob.mx`）及多家商业银行（通过仿冒银行广告实施身份冒充）
  * **官方示例公布的虚假邮件要素**（见 SAT 样本图 `CA-2.png`）：
    * 伪造发件人地址：`sat.codigo-83776@sat.gob.mx`（SAT 明确指出该邮箱账号并不属于官方 `@sat.gob.mx` 域）
    * 虚假控制号与协议编号：`sat.codigo-83776`、`Protocolo:SAT-052019`、`Número de guía:.:SAT-22052019A`
  * **正版官方渠道对照**：SAT 唯一官方网站为 `sat.gob.mx` 与 `gob.mx/sat`；唯一官方电话服务通道 MarcaSAT 为 `55 6272 2728`
  * **关联模态与样本哈希**：覆盖虚假邮件（correos apócrifos）、虚假网站（sitios web falsos）、仿冒银行广告（anuncios de bancos）、虚假社交账号及虚假电话；原文未披露具体恶意负载文件名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：群发伪造 SAT 催缴税款邮件及投放仿冒银行广告引流

* **行为序列与强迫交互**：
  1. **伪造发件身份与法定催缴话术**：攻击者批量发送冒充墨西哥税务管理局（SAT）的欺诈电子邮件（官方披露样本发送时间为 `2019-05-24 04:26 a. m.`），伪造发件人为 `sat.codigo-83776@sat.gob.mx`，并在正文中堆砌《联邦税法典》（Código Fiscal de la Federación）第 31 条及现行杂项税法决议附件条款，谎称纳税人存在 2018 年度未结清欠税且已进入筛选清单与法律程序。
  2. **多处模板破绽与身份混淆**：SAT 在官方示例解析中指出，该类虚假邮件存在明显异常特征，包括发件账号并不属于真实 `@sat.gob.mx` 域、邮件主题出现拼写与字符编码错误（如 `Administracion` 漏掉重音符号以及 `nÃºmero` 乱码）、顶栏意外混入葡萄牙语提示（`Se não estiver visualizando o anexo clique aqui`），页脚还拼贴了 `funcionpublica.gob.mx` 字样与虚假引导号 `Número de guía:.:SAT-22052019A`；此外，部分钓鱼邮件还会出现 SAT 与 SHCP 官方徽标失真变形或按比例拉伸，以及直接在正文中以收件人电子邮箱地址代替姓名来称呼纳税人。
  3. **多渠道同步围猎**：除电子邮件外，SAT 截至 2026 年 6 月 29 日持续监测到另一种并行手法——攻击者投放冒充银行的虚假广告（anuncios de bancos），并配套运营虚假网站、虚假社交媒体账号及虚假客服电话，以税务联动或银行通知名义诱骗纳税人上钩。
* **真实诱骗原话 / 界面文案**：

> **【SAT 官方披露仿冒邮件样本头部与主题原文（截图样本）】**
> * 发件人：`De: sat.codigo-83776@sat.gob.mx <sat.codigo-83776@sat.gob.mx>`
> * 主题：`"Administracion Tributaria (SAT)Sigue tu nÃºmero de control: sat.codigo-83776"`（税务管理局（SAT）跟踪你的控制号：`sat.codigo-83776`——注：原文存在拼写缺失与 UTF-8 乱码）
> * 顶部葡萄牙语异常提示链接：`"Se não estiver visualizando o anexo clique aqui. Protocolo:SAT-052019"`（如无法查看附件请点击此处。协议号：SAT-052019）
>
> **【SAT 官方披露仿冒邮件正文催缴威慑原文（截图样本）】**
> * `"Servicio de Administración Tributaria (SAT)"` / `"Fundamento Legal - Consulta y paga tus adeudos fiscales"`（墨西哥税务管理局（SAT） / 法律依据——查询并缴纳你的税款欠款）
> * `"- Código Fiscal de la Federación, Artículo 31, párrafo primero y segundo."` / `"- Resolución Miscelánea Fiscal vigente, Anexo 1-A, ficha de trámite 44/CFF."`（援引《联邦税法典》第 31 条第 1、2 款及现行杂项税法决议附件 1-A 第 44/CFF 号办理单）
> * `"Sigue los documentos referentes a su deuda año 2018 junto al SAT, el no pago incluye su nombre en nuestro programa de cribado y proceso legal, esté intimado después de recibir este correo electrónico."`（以下为你在 SAT 2018 年度欠款相关文件，若不缴纳将把你的姓名纳入我们的筛查名单及法律诉讼程序，收到本邮件后即视同已正式通知。）
> * `"Hasta la fecha 22/05/2019 no recibimos su retorno, estaremos accionando las medidas que correspondan al sector de cobranzas. Atención personal de atención al usuario SAT"`（截至 2019 年 5 月 22 日我们尚未收到你的回复，我们将启动催收部门相应措施。SAT 用户服务中心专人处理）
> * 底部伪造信息：`"funcionpublica.gob.mx -22/05/2019 - Número de guía:.:SAT-22052019A"`

![阶段 1 实景（报告原图）：墨西哥 SAT 公布的仿冒税务局邮件样本，标示出伪造发件邮箱、主题拼写乱码、诱导下载附件链接与虚假引导号](../../assets/report_screenshots/p2_cred/www-gob-mx-159be10d90_e921d0d5.png)

#### 阶段 2：诱导点击邮件附件链接、跳转仿冒网站或下载运行软件

* **行为序列与强迫交互**：
  1. 钓鱼邮件在正文中制造“5 月 22 日已逾期、即将转入催收与法律程序”的紧迫感后，在底部放置醒目的蓝色超链接文本，诱导受害者点击以下载或打开所谓“欠税法律文书/附件”。
  2. 用户点击邮件链接或受仿冒银行广告引导后，浏览器被跳转至伪装为 SAT 或关联银行的虚假站点（非官方域 `sat.gob.mx` 或 `gob.mx/sat`），或被引导下载、保存并运行外部投递的文件与所谓“软件”（SAT 公告明确指出官方绝不通过邮件发送链接，亦不分发软件或要求用户运行、保存或下载任何文件）。
* **真实诱骗原话 / 界面文案**：

> **【SAT 官方披露仿冒邮件恶意链接原文（截图样本）】**
> * `"Una vez más enviamos los archivos adjuntos aquí"`（我们再次将附件文件发送于此——点击即导向恶意文件下载或高仿钓鱼页）
>
> **【原文转述话术（邮件与仿冒网站交互引导）】**
> * 欺诈邮件及伪造站点要求纳税人访问邮件内嵌链接或外部网址，并诱导用户下载、保存或执行其投递的所谓文件与软件。

#### 阶段 3：高仿网页与社工表单套取税号密钥、登录密码及银行凭据

* **行为序列与强迫交互**：
  1. 在由虚假邮件链接或仿冒银行广告导入的高仿网页界面中，攻击者冒用 SAT 税务门户或银行网银品牌视觉，借核对欠税文件、处理涉税业务或响应银行账户异常通知等名义，向受害者索取**个人敏感信息、税务密钥与登录密码（`información personal, claves o contraseñas`）**。
  2. 同步配合的虚假社交账号与虚假电话通道则进一步冒充官方工作人员进行话术跟进，打消纳税人疑虑并促使受害者在伪造页面完成凭据提交。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（高仿网站与银行广告窃密请求）】**
> * 仿冒 SAT 的欺诈邮件、虚假网站以及冒充银行的欺诈广告，在页面或对话中直接向受害者索取机密信息、个人资料、密钥（claves）以及登录密码（contraseñas）。

*(注：SAT 官方页面重点标注了邮件截图样本及各欺诈模态索取 `información personal, claves o contraseñas` 的行为，未提供虚假登录网页表单自身的截图或逐字字段标签。)*

#### 阶段 4：设备失陷、凭据失窃与账户资金滥用风险

* **行为序列与强迫交互**：
  1. 若受害者在钓鱼邮件跳转页面或高仿银行网页中输入了个人身份信息、税务密钥或网银密码，攻击者即可实时窃取上述机密凭据用于后续身份冒充、账户接管与金融欺诈（SAT 要求曾提交机密信息者必须立即更改密码）。
  2. 若受害者打开或运行了从邮件恶意链接下载的附件或所谓软件，其终端设备将面临恶意程序控制及本地数据被非法窃取和滥用的风险（SAT 提示此类用户需全面检查电脑设备以防止信息遭恶意利用）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Correos falsos identificados | Servicio de Administración Tributaria (SAT)](https://www.gob.mx/sat/acciones-y-programas/correos-falsos-identificados)
