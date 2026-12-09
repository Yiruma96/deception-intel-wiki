# [sample] WebSmuggle_SVG_SupabaseJudicial_c89c85ba（哥伦比亚司法强制传票 SVG 滥用合法 Supabase 云存储诱导下载 `.bat` 载荷）

* **攻击类型**：Web 矢量图社工恐吓与合法云存储滥用（Judicial Summons SVG Dropper / Legitimate Cloud Hosting Abuse）· 无脚本纯 XML SVG 渲染高仿哥伦比亚法院强制传票图像，全图包裹超链接跳转至合法 Supabase 公有云桶下载恶意 `.bat` 批处理脚本
* **活跃时间与地区**：2025-10-02 首次捕获（内嵌传票图像落款日期 `1 de Octubre de 2025`）· 面向拉丁美洲 / 哥伦比亚用户（采用西班牙语，冒用哥伦比亚第 11 民事巡回法院名义）；实样体积 `780,418` 字节，原始记录未披露具体受害规模与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones_Exp_vliul3o0.svg`（源情报关联命名；磁盘实样 `780,418` 字节，含两份相同 `292,353` 字节 Base64 PNG 司法传票图像、`<a xlink:href>` 超链接与每样本 UUID/时间戳防重标签）
  * **冒用机构**：`Rama Judicial del Poder Público` / `Consejo Superior de la Judicatura` / `República de Colombia` / `Juzgado 11 Civil del Circuito`（案号 `Radicado No. 11001-01-10-2025-00456`）
  * **恶意家族**：`LATAM-JudicialSVG`
  * **滥用公有云存储直链**：`hxxps://yyjkskopdckknlrflfkz[.]supabase[.]co/storage/v1/object/public/notificaciones%20juridicas%20coactivas/Notificacion_electronica_convocatoria_control_de_garantias_Exp_011025.bat?id=b506f32b-b898-4e35-961d-c943e45803a6`
  * **SHA-256**：`c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-JudicialSVG_c89c85ba9ca6_c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-JudicialSVG_c89c85ba9ca68f8b.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：司法传票 SVG 附件投递与自动化哈希变异

* **行为序列与强迫交互**：
  1. 攻击者以“强制出庭传票”主题投递 `.svg` 文件，利用矢量图后缀绕过传统针对可执行脚本或带宏办公文档的邮件网关拦截。
  2. 生成器在根节点属性 `data-unique-id`、注释 `Generado automáticamente`、图片属性 `data-random` 及 `<metadata>` 中自动注入随机 UUID 与时间戳，确保每次投递样本均具唯一 SHA-256 哈希以绕过静态黑名单。
* **真实诱骗原话 / 界面文案**：原文未披露邮件正文话术（视觉恐吓内容直接由阶段 2 内嵌传票图呈现）。

#### 阶段 2：高仿哥伦比亚法院强制追缴传票渲染与法律威慑

* **行为序列与强迫交互**：
  1. 受害者在浏览器打开该 `.svg` 后，整页渲染出一份带哥伦比亚国徽、三色圆环及中央司法水印的正式法院文书图片，签发单位伪装为第 11 民事巡回法院，日期标注 `2025 年 10 月 1 日`。
  2. 文书援引哥伦比亚《税法典》第 823 条及 2011 年第 1437 号法律第 99 条，警告未按期出庭将面临财产查封、资产扣押、征信黑名单与强制执行，并声称全部证据细节位于 PDF 官方文件中，诱导点击左下角醒目的红色 Adobe PDF `DESCARGA` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 PNG 仿冒哥伦比亚司法传票公文全文（西班牙语原图实录）】**
> * 机构抬头：`"Rama Judicial / Consejo Superior de la Judicatura / República de Colombia"`（西班牙语：“哥伦比亚共和国司法分支 / 高级司法委员会”）
> * 签发院署与日期：`"RAMA JUDICIAL DEL PODER PÚBLICO / JUZGADO 11 CIVIL DEL CIRCUITO / 1 de Octubre de 2025"`（西班牙语：“公共权力司法分支 / 第 11 民事巡回法院 / 2025 年 10 月 1 日”）
> * 文书标题与案号：`"NOTIFICACIÓN OFICIAL — CITACIÓN URGENTE / Radicado No. 11001-01-10-2025-00456"`（西班牙语：“官方通知——紧急传票 / 案卷编号 11001-01-10-2025-00456”）
> * 法律威胁正文：`"Se le notifica la admisión de una demanda por cobro coactivo, conforme al Artículo 823 del Estatuto Tributario y el Artículo 99 de la Ley 1437 de 2011. En caso de no comparecer dentro del plazo legal, se podrán aplicar medidas cautelares como embargo de bienes y retención de activos, sin posibilidad de recurso."`（西班牙语：“兹通知您，依据《税法典》第 823 条及 2011 年第 1437 号法律第 99 条，法院已受理一项强制追缴诉讼。若未在法定期限内到庭，将可能采取查封财产、扣押资产等保全措施，且不得提起申诉。”）
> * 后果升级胁迫：`"Dado el carácter obligatorio de este proceso, su incumplimiento puede generar sanciones adicionales, incluyendo reportes en centrales de riesgo, restricciones financieras y ejecución forzosa sobre su patrimonio. Se recomienda actuar de inmediato para evitar consecuencias legales mayores."`（西班牙语：“鉴于本程序具有强制性，不履行可能导致额外制裁，包括上报征信风险中心、金融限制以及对您名下财产的强制执行。建议立即采取行动以避免更严重的法律后果。”）
> * 下载引导与按钮：`"Toda la información detallada sobre el proceso, pruebas documentales y efectos legales se encuentra en el documento oficial en formato PDF."` / `"PDF Adobe DESCARGA"`（西班牙语：“关于本案的详细信息、书证材料及法律效力均载于 PDF 格式的官方文件中。/ 下载”）
> * 落款：`"Atentamente, JUZGADO 11 CIVIL DEL CIRCUITO"`（西班牙语：“此致，第 11 民事巡回法院”）

#### 阶段 3：点击伪造 PDF 按钮跳转 Supabase 云桶下载 `.bat` 批处理载荷

* **行为序列与强迫交互**：
  1. 尽管图面右下及左下区域将按钮视觉伪装为 Adobe PDF 下载入口，SVG 实际上将第二层全尺寸 `<image>` 整体包裹在 `<a xlink:href="..." target="_blank">` 超链接中。
  2. 受害者点击画面任意位置后，浏览器向合法云平台 `supabase[.]co` 发起新标签页请求，路径命名伪装为西语“司法强制通知”，但实际下载文件为 Windows 批处理脚本 `Notificacion_electronica_convocatoria_control_de_garantias_Exp_011025.bat`，借助知名开发者云后端域名信誉绕过 URL 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外话术（超链接在点击后直接拉起下载）。

#### 阶段 4：批处理落地执行与样本静态边界

* **行为序列与强迫交互**：
  1. 若受害者将下载的 `.bat` 脚本当作司法文件双击运行，系统命令解释器将执行批处理命令以拉取并启动下一阶段恶意载荷。
  2. 静态实测边界：本 `780,418` 字节 SVG 样本本身不含 `<script>`、`<form>` 或密码输入框，后续远端 `.bat` 脚本内容位于 Supabase 云桶且未包含在当前单包实样内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯 XML 图片超链接封装与每封唯一化元数据**：
  * 全样本不含任何 JavaScript，仅通过静态 XML 将双层 Base64 PNG 位图与防重 UUID/时间戳及指向公有云 `.bat` 文件的外部超链接组合：
```xml
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="100%" height="100%" data-unique-id="e17a3279-83da-446d-b45e-f8a46a751a72">
  <!--Generado automáticamente: 2ff2c4b4-18bb-40fa-8393-ca0d9fcb87ca-->
  <image href="data:image/png;base64,<JUDICIAL_PNG_OMITTED>" height="100%" width="100%" data-random="ikddl" />
  <a xlink:href="hxxps://yyjkskopdckknlrflfkz[.]supabase[.]co/storage/v1/object/public/notificaciones%20juridicas%20coactivas/Notificacion_electronica_convocatoria_control_de_garantias_Exp_011025.bat?id=b506f32b-b898-4e35-961d-c943e45803a6" target="_blank">
    <image href="data:image/png;base64,<JUDICIAL_PNG_OMITTED>" height="100%" width="100%" data-random="ikddl" />
  </a>
  <metadata>Generado: 15261006-9f70-4745-87ad-4c462d899559 - Timestamp: 799473</metadata>
</svg>
```
* **对抗思路与防御缓解**：
  * **架构原理（初始访问 / 防御规避）**：零脚本实现避开了所有基于 JS/Blob 的静态检测逻辑，同时以“图片即超链接 + 合法公有云存储托管可执行 `.bat` + 随机 UUID 哈希变异”完成端到端投递。
  * **防御缓解措施**：邮件与终端网关应对 `.svg` 内嵌 `<a xlink:href>` 指向公有云对象存储中的高危脚本扩展名（如 `.bat`/`.cmd`/`.js`/`.vbs`）实施强校验；针对图片内部呈现官方文书与下载按钮却对应非文档后缀下载链接的视觉不一致现象开展风险提示与拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`LATAM-JudicialSVG`；关联文件名 `Citacion_de_presentacion_obligatoria_Oficina_De_Notificaciones_Exp_vliul3o0.svg`）
  * **SHA-256**：`c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-JudicialSVG_c89c85ba9ca6_c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-JudicialSVG_c89c85ba9ca68f8b.svg`
  * **关联本地历史归档路径**：[c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c89c85ba9ca68f8b/c89c85ba9ca68f8b70ed157b3f2445648f3e013ca6b7db366b18b01f56363c16.svg)
