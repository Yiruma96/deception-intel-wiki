# [sample] WebSVG_BitbucketJudicialDrop_c663e71e（哥伦比亚司法传票 SVG 滥用合法 Bitbucket Downloads 直链诱导下载 JS 载荷）

* **攻击类型**：Web SVG 社工恐吓投递（Judicial Summons SVG Dropper）· 冒充政府司法机关强制催收传票、滥用合法代码托管平台直链与每样本随机 UUID/时间戳防重
* **活跃时间与地区**：2025-06-12 首次捕获（内嵌传票图落款日期 `19 de mayo de 2025`）· 拉丁美洲/哥伦比亚（冒用哥伦比亚司法机构 `Rama Judicial / Juzgado 11 Civil del Circuito`）；原始档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`Notificacion_electronica_demanda_judicial_juzgado_11_de_control_gh0wc5zg.svg`（体积 `996,316` 字节；SVG 内嵌 `1080×1080` Base64 PNG 图片与超链接）
  * **冒用机构**：`Rama Judicial del Poder Público` / `Consejo Superior de la Judicatura` / `República de Colombia` / `Juzgado 11 Civil del Circuito`（案号 `Radicado No. 11001-31-03-2025-00456`）
  * **恶意家族**：`LATAM-BitbucketSVG`
  * **滥用托管下载链接**：`hxxps://bitbucket[.]org/ramajudicialcolombia202598774661/notificacionesjudiciales2025534323/downloads/Notificacion_electronica_demanda_judicial_juzgado_11_de_control.js?id=2893389f-efc3-4a3d-bff1-8d88d9fa8399`
  * **SHA-256**：`c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-BitbucketSVG_c663e71ee3a5_c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-BitbucketSVG_c663e71ee3a551fa.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：司法传票 SVG 附件投递与自动化哈希变异

* **行为序列与强迫交互**：
  1. 攻击者面向哥伦比亚及拉美西语区用户投递以电子司法传票命名的 `.svg` 文件，利用矢量图文件格式规避针对可执行文件或宏文档的邮件网关拦截。
  2. 为确保每一封发送的附件都拥有互不相同的 SHA-256 哈希以绕过静态黑名单，生成器在 SVG 根属性、注释、图片标签及尾部 `<metadata>` 中自动注入随机 UUID、时间戳与随机字符串（如 `data-unique-id`、`Generado`、`Timestamp`、`data-random` 与末尾空注释块）。
* **真实诱骗原话 / 界面文案**：原文未披露邮件正文话术，附件外观直接通过阶段 2 内嵌图片展示官方文书。

#### 阶段 2：高仿哥伦比亚司法机关紧急传票恐吓渲染

* **行为序列与强迫交互**：
  1. 受害者在浏览器中打开该 `.svg` 文件后，屏幕直接渲染出一张 `1080×1080` 的全尺寸公文图像：顶部印有哥伦比亚国徽及 `Rama Judicial / Consejo Superior de la Judicatura / República de Colombia` 标志与中央水印，标题标注第 11 民事巡回法院紧急官方传票及具体案号 `11001-31-03-2025-00456`。
  2. 文书援引哥伦比亚《税法典》第 823 条（`Artículo 823 del Estatuto Tributario`）与 2011 年第 1437 号法律第 99 条（`Artículo 99 de la Ley 1437 de 2011`），威胁若未在法定期限内出庭应对强制追缴诉讼（`demanda por cobro coactivo`），将立即面临无上诉余地的财产查封、资产冻结、征信黑名单及强制执行，迫使受害者点击左下角醒目的红色 Adobe PDF 按钮查看“完整案卷与证据”。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 PNG 传票公文全文（西班牙语原图实录）】**
> * `"Rama Judicial / Consejo Superior de la Judicatura / República de Colombia"`（西班牙语：“哥伦比亚共和国司法分支 / 高级司法委员会”）
> * `"RAMA JUDICIAL DEL PODER PÚBLICO / JUZGADO 11 CIVIL DEL CIRCUITO / 19 de mayo de 2025"`（西班牙语：“公共权力司法分支 / 第 11 民事巡回法院 / 2025 年 5 月 19 日”）
> * `"NOTIFICACIÓN OFICIAL – CITACIÓN URGENTE / Radicado No. 11001-31-03-2025-00456"`（西班牙语：“官方通知——紧急传票 / 案卷编号 11001-31-03-2025-00456”）
> * `"Se le notifica la admisión de una demanda por cobro coactivo, conforme al Artículo 823 del Estatuto Tributario y el Artículo 99 de la Ley 1437 de 2011. En caso de no comparecer dentro del plazo legal, se podrán aplicar medidas cautelares como embargo de bienes y retención de activos, sin posibilidad de recurso."`（西班牙语：“兹通知您，依据《税法典》第 823 条及 2011 年第 1437 号法律第 99 条，法院已受理一项强制追缴诉讼。若未在法定期限内到庭，将可能采取查封财产、扣押资产等保全措施，且不得提起申诉。”）
> * `"Dado el carácter obligatorio de este proceso, su incumplimiento puede generar sanciones adicionales, incluyendo reportes en centrales de riesgo, restricciones financieras y ejecución forzosa sobre su patrimonio. Se recomienda actuar de inmediato para evitar consecuencias legales mayores."`（西班牙语：“鉴于本程序具有强制性，不履行可能导致额外制裁，包括上报征信风险中心、金融限制以及对您名下财产的强制执行。建议立即采取行动以避免更严重的法律后果。”）
> * `"Toda la información detallada sobre el proceso, pruebas documentales y efectos legales se encuentra en el documento oficial en formato PDF"`（西班牙语：“关于本案的详细信息、书证材料及法律效力均载于 PDF 格式的官方文件中”）
> * `"Descargar PDF"`（西班牙语，红色伪造 Adobe PDF 图标按钮：“下载 PDF”）
> * `"Atentamente, JUZGADO 11 CIVIL DEL CIRCUITO"`（西班牙语：“此致，第 11 民事巡回法院”）

#### 阶段 3：点击“Descargar PDF”跳转合法 Bitbucket 托管平台下载 `.js` 载荷

* **行为序列与强迫交互**：
  1. 虽然图面底部按钮明确标注 `"Descargar PDF"` 并配以 Adobe PDF 图标，但整张图片被包裹在 SVG `<a xlink:href="..." target="_blank">` 超链接标签内。
  2. 受害者点击页面任意位置后，浏览器向合法代码托管平台 `bitbucket[.]org` 发起新标签页请求，路径为伪装成哥伦比亚司法机关的仓库下载直链：`bitbucket[.]org/ramajudicialcolombia202598774661/notificacionesjudiciales2025534323/downloads/Notificacion_electronica_demanda_judicial_juzgado_11_de_control.js?id=2893389f-efc3-4a3d-bff1-8d88d9fa8399`。
  3. 下载落地的文件实际并非 `.pdf`，而是扩展名为 `.js` 的可执行脚本文件（利用合法域名信誉降低浏览器拦截率与用户警惕）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（跳转通过超链接直接触发文件下载）。

#### 阶段 4：本地脚本执行与下游载荷边界

* **行为序列与强迫交互**：
  1. 若受害者在 Windows 资源管理器或浏览器下载栏中误将下载的 `.js` 脚本当作司法文书双击运行，系统默认调用 `wscript.exe`（Windows Script Host）执行恶意脚本，进而拉取远端木马或窃密程序。
  2. 静态实测边界说明：本地落盘的 996,316 字节 SVG 文件本身不含 `<script>`、`<form>` 或 `<input type="password">` 控件，亦不涉及移动设备无障碍或系统高危权限授权界面；Bitbucket 远端 `.js` 文件内容未包含在当前单包 SVG 样本内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（下游 `.js` 载荷未包含在本地样本中）。

---

### 真实样本静态逆向与代码对抗特征

* **纯 XML 图片超链接封装与双重 `<image>` 布局**：
  * SVG 文件中未包含任何 JavaScript 脚本，而是将同一份 `1080×1080` Base64 PNG 图片渲染后包裹于 `<a xlink:href="...">` 中；伪造的 `"Descargar PDF"` 按钮实为 PNG 位图的一部分，诱导点击下载远程 `.js` 文件。
* **单样本随机 UUID / 时间戳防重（Hash Busting）元数据**：
  * 生成器在 XML 根节点、HTML 注释、`data-random` 属性及 `<metadata>` 标签中注入多组动态标识符，确保每次投递文件的 SHA-256 唯一：
```xml
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     version="1.1" id="Layer_1" width="1080px" height="1080px" viewBox="0 0 1080 1080"
     data-unique-id="991f61f8-15a9-4433-9ee4-15dee4e9d22f">
  <!--Generado automáticamente: b9ce5e5d-f2ca-4c86-9384-2ead61b85c34-->
  ...
  <a xlink:href="https://bitbucket.org/ramajudicialcolombia202598774661/notificacionesjudiciales2025534323/downloads/Notificacion_electronica_demanda_judicial_juzgado_11_de_control.js?id=2893389f-efc3-4a3d-bff1-8d88d9fa8399" target="_blank">
    <image id="image0" width="1080" height="1080" x="0" y="0" href="data:image/png;base64,..." data-random="dxogf" />
  </a>
  <metadata>Generado: 1c34cc1a-5bff-4692-9a5c-96ffef9a0593 - Timestamp: 228137</metadata>
  <!-- --><!-- --><!-- --><!-- -->
</svg>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案为基于真实落地 SVG 样本的静态逆向分析档案）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live`（家族分类：`LATAM-BitbucketSVG`；关联文件名 `Notificacion_electronica_demanda_judicial_juzgado_11_de_control_gh0wc5zg.svg`）
  * **SHA-256**：`c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-BitbucketSVG_c663e71ee3a5_c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-BitbucketSVG_c663e71ee3a551fa.svg`
  * **本地历史归档样本路径**：[c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c663e71ee3a551fa/c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg)
