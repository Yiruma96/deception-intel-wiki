# [sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69（哥伦比亚第 20 劳动巡回法院传票 SVG 串联 Google 开放跳转与 Discord CDN 分发脚本载荷）

* **攻击类型**：Web 矢量图社工恐吓投递与双合法域名链路劫持（Judicial Summons SVG / Trusted-Domain Redirect Dropper）· 冒充哥伦比亚劳动法庭电子传票，串联 Google 开放跳转与 Discord CDN 双高信誉域名绕过 URL 过滤并诱导下载 `.js` 脚本
* **活跃时间与地区**：2025-02-21 首次捕获（同波次另见 `6700784e`、`51e00e66` 等变异哈希样本）· 拉丁美洲/哥伦比亚（冒用波哥大第 20 劳动巡回法院 `Juzgado 20 Laboral Circuito de Bogotá`）；原始档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`Juzgado 20 Laboral Circuito de Bogotá 2.SVG`（源自原始档案记录，本地磁盘按哈希命名；体积 `314,835` 字节，画布 `960.0×720.0`；纯 XML 矢量 `<path>` 字形排版并内嵌两张 Base64 PNG 图像，不含 `<script>` 脚本与密码输入控件）
  * **冒用机构**：`Rama Judicial / Consejo Superior de la Judicatura / República de Colombia`（波哥大第 20 劳动巡回法院 `Juzgado 20 Laboral Circuito de Bogotá`，案号 `Radicación No: 1294235459052430 5723 0062`，公函编号 `Oficio N°913`）
  * **恶意家族**：`LATAM-GoogleDiscordSVG`
  * **外链跳转链与目标载荷**：`hxxps://www[.]google[.]com/url?q=hxxps://cdn[.]discordapp[.]com/attachments/1342228310716846292/1342230707740610613/1ADMISION_DEMANDA_LABORAL_ORDINARIA_NOTIFICACION_ELECTRONICA_AGRADECEMOS_CONFIRMAR_RECIBIDO.js`（携带 Google `editors` 来源追踪参数及 Discord 附件签名参数）
  * **SHA-256**：`8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-GoogleDiscordSVG_8f37fe69bb04_8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-GoogleDiscordSVG_8f37fe69bb04a092.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传票主题 SVG 附件投递与随机注释/属性哈希变形

* **行为序列与强迫交互**：
  1. 攻击者向拉丁美洲西语区目标投递以波哥大劳动法院命名的 `.svg` 矢量图附件，利用图形格式规避传统邮件网关对可执行脚本或带宏 Office 文档的拦截。
  2. 为规避基于文件哈希的静态黑名单，生成器在文件头部注入大量重复随机注释块（`Random Data xb3cucBw97n8dO4G07hN5EXUtPO5esraUvKvCPA2RFWCB0WAv2 1`；同波次部分变体采用 `Comentario aleatorio 8270`），并在各 `<clipPath>`、`<g>`、`<path>` 与 `<a>` 节点中插入随机 `data-extra-*` 属性，实现每样本哈希与体积变异。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段配套投递邮件正文话术，诱骗文案直接承载于阶段 2 渲染的传票图形界面中。

#### 阶段 2：浏览器渲染哥伦比亚劳动法庭传票与罚款威胁文案

* **行为序列与强迫交互**：
  1. 受害者双击打开 `.svg` 后，浏览器在顶部渲染冒用的哥伦比亚最高司法委员会官方徽标（`394×128` 像素内嵌 PNG），主体未采用标准 `<text>` 文本节点，而是将整段西班牙语公文转换为矢量 `<path>` 轮廓字形以干扰纯文本关键词提取。
  2. 传票界面以红色醒目标题宣称「受理普通劳动诉讼」，并列明具体登记案号与第 913 号公函编号，援引哥伦比亚《普通诉讼法典》第 44 条第 3 款警告“若不履行电子通知义务将面临罚款制裁”，迫使受害者点击底部红色「下载判决书」字样下方的 PDF 下载图标。
* **真实诱骗原话 / 界面文案**：

> **【SVG 矢量传票界面与内嵌徽标全文（西班牙语原样实录）】**
> * 顶部徽标文案：`"Rama Judicial / Consejo Superior de la Judicatura / República de Colombia"`（西班牙语：“司法分支 / 高级司法委员会 / 哥伦比亚共和国”）
> * 法院落款与红色案由：`"Juzgado 20 Laboral Circuito de Bogotá"`（西班牙语：“波哥大第 20 劳动巡回法院”） · `"ASUNTO: ADMISIÓN DEMANDA LABORAL ORDINARIA"`（西班牙语：“事由：受理普通劳动诉讼”）
> * 案号与文号：`"Radicación No: 1294235459052430 5723 0062"` · `"Oficio N°913"`（西班牙语：“登记案号：1294235459052430 5723 0062 · 第 913 号公函”）
> * 传票威慑正文：`"Anexamos a la presente copia del auto a través del cual se requiere para que dé cumplimiento a la notificación electrónica en inicio de la activación del aparato judicial en su contra ante presentación de demanda"`（西班牙语：“兹随函附上裁定副本，要求您履行电子通知程序，以应对针对您提起诉讼后司法机关已启动的司法程序。”）
> * `"Se advierte que en caso de incumplimiento podrá hacerse acreedor a la sanción de multa prevista en el numeral 3° del artículo 44 del Código General del proceso. Sírvase proceder de conformidad. NOTIFÍQUESE Y CÚMPLASE"`（西班牙语：“特此告知，若不履行，您可能依据《普通诉讼法典》第 44 条第 3 款规定承担罚款制裁。请遵照办理。特此通知并执行”）
> * 红色诱导操作文字：`"DESCARGAR SENTENCIA"`（西班牙语：“下载判决书”）

#### 阶段 3：透明热区劫持点击并串联 Google 开放跳转至 Discord CDN 下载 `.js` 脚本

* **行为序列与强迫交互**：
  1. 页面下方「下载判决书」字样对应一个红色 PDF 图标（`156×161` 像素内嵌 PNG），其正上方覆盖了一个尺寸与坐标精准重合的透明矩形 `<path>` 点击热区（`fill="transparent" fill-opacity="0"`），并包裹在 `<a xlink:href="..." target="_blank" rel="noreferrer">` 超链接内。
  2. 受害者点击 PDF 图标后，浏览器首先访问高信誉域名 `www[.]google[.]com/url?q=...`（携带 `source=editors` 来源参数），随即经 Google 开放重定向跳转至 `cdn[.]discordapp[.]com/attachments/...` 拉取远程脚本文件 `1ADMISION_DEMANDA_LABORAL_ORDINARIA_NOTIFICACION_ELECTRONICA_AGRADECEMOS_CONFIRMAR_RECIBIDO.js`。整个投递链路仅呈现 Google 与 Discord 两大合法信誉域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗话术（下载动作由透明点击热区超链接直接触发，仅利用“普通劳动诉讼受理电子通知_请确认签收”这一长文件名持续维持司法文书伪装）。

#### 阶段 4：本地脚本执行与下游载荷边界说明

* **行为序列与强迫交互**：
  1. 落地下载的文件并非 PDF 裁定文书，而是 `.js` 可执行脚本；若受害者在 Windows 下误双击打开，系统将调用 Windows Script Host（`wscript.exe`）执行下一阶段恶意逻辑。
  2. 静态分析边界说明：本案落盘的 `314,835` 字节 SVG 本身无 `<script>` 标签、无客户端 Blob 走私代码且无任何 `<input type="password">` 表单；Discord CDN 指向的远端 `.js` 载荷未包含在当前单包 SVG 样本内（早期关联档案曾将其归入远控木马投递事件，具体远控家族无法由本 SVG 样本字节独立验证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯矢量轮廓字形与透明热区双信誉跳转结构**：
  * 样本头部插入大量 `Random Data ...` 注释行实现体积与哈希膨胀，正文利用 `<path>` 轮廓曲线绘制全部西班牙语恐吓文本（完全消除 `<text>` 节点），尾部将红色 PDF 图标与透明点击路径绑定至 Google 开放跳转串联 Discord CDN 的超链接：
```xml
<svg version="1.1" viewBox="0.0 0.0 960.0 720.0"
     xmlns:xlink="http://www.w3.org/1999/xlink" xmlns="http://www.w3.org/2000/svg">
  <!-- Random Data xb3cucBw97n8dO4G07hN5EXUtPO5esraUvKvCPA2RFWCB0WAv2 1 (重复填充) -->
  <image width="394.0" height="128.0" xlink:href="data:image/png;base64,<RAMA_JUDICIAL_LOGO_OMITTED>"/>
  <!-- 全篇西班牙语传票与 DESCARGAR SENTENCIA 均以矢量 <path fill="#000000/#ff0000"> 轮廓字形渲染 -->
  <image width="156.0" height="161.0" xlink:href="data:image/png;base64,<RED_PDF_ICON_OMITTED>"/>
  <a xlink:href="hxxps://www[.]google[.]com/url?q=hxxps://cdn[.]discordapp[.]com/attachments/1342228310716846292/1342230707740610613/1ADMISION_DEMANDA_LABORAL_ORDINARIA_NOTIFICACION_ELECTRONICA_AGRADECEMOS_CONFIRMAR_RECIBIDO.js?..."
     target="_blank" rel="noreferrer">
    <path data-extra-6PPtq="6PPtqUagpg6p5IRloxdy" fill="transparent" fill-opacity="0"
          d="m443.6286 436.28085l57.774292 0l0 59.62729l-57.774292 0z" fill-rule="evenodd"/>
  </a>
</svg>
```
* **机制架构与防御缓解**：
  * **初始访问与防御规避架构**：结合 SVG 文本轮廓矢量化（规避常规字符串特征匹配）、高信誉域名开放跳转嵌套云存储附件直链（规避基础域名信誉白名单过滤）以及随机注释/属性变异（破坏静态哈希查杀）。
  * **端侧防御建议**：在邮件网关与浏览器策略中对 `.svg` 内嵌超链接实施重定向目标参数剥离与终态域名审计（识别 `google.com/url?q=` 嵌套第三方附件链接），并对从本地 `.svg` 文件发起的可执行脚本（`.js`）下载与调用实施强制拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live`（家族分类：`LATAM-GoogleDiscordSVG`；关联文件名 `Juzgado 20 Laboral Circuito de Bogotá 2.SVG`）
  * **SHA-256**：`8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-GoogleDiscordSVG_8f37fe69bb04_8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-GoogleDiscordSVG_8f37fe69bb04a092.svg`
  * **本地历史归档样本路径**：[8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f37fe69bb04a092/8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg)
