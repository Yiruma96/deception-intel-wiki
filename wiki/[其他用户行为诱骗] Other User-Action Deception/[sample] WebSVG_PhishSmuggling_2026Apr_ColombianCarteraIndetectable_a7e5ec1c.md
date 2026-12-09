# [sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c（哥伦比亚 Grupo Aval 司法催收 SVG 透明图元稀释与多段混淆解密投递加密 ZIP/JS 载荷）

* **攻击类型**：Web 矢量图走私与双品牌仿冒（SVG HTML Smuggling / Brand & Judicial Impersonation）· 利用海量零透明度图元稀释检测特征，仿冒哥伦比亚金融集团与司法查询门户，借嵌套 `blob:` 页面投递加密 ZIP 压缩包并屏幕明文下发解压口令诱导人工解包运行 `.js` 脚本
* **活跃时间与地区**：2026-04-20 首次捕获（首屏内嵌门户截图标注 `31 de Octubre de 2025`，版权标注 `2025 GRUPO AVAL`）· 拉丁美洲/哥伦比亚（同时仿冒哥伦比亚金融控股集团 `Grupo Aval Acciones y Valores S.A.` 与虚构司法查询门户 `SUPERINTENDENCIA DE JUSTICIA`，凭证号 `FGN-2027-206012`）；原始档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg`（源自原始档案记录，本地磁盘按哈希命名；体积 `637,223` 字节；含 `<script><![CDATA[...]]>` 乱序数组双密钥加密解码器、全屏仿冒金融门户 Base64 PNG `<image>` 截图以及尾部海量 `opacity='0'` 透明图元噪声）
  * **仿冒品牌与机构**：`Grupo Aval Acciones y Valores S.A.`（网页截图中展示旗下 Banco de Bogotá、Banco de Occidente、Banco Popular、AV Villas 等子品牌图标及真实总部地址 `Carrera 13 No. 26A-47, Bogotá, D.C.`、客服热线 `01 8000 111901`）与虚构抬头 `SUPERINTENDENCIA DE JUSTICIA - Sistema de Consulta`
  * **恶意家族**：`LATAM-SVG-Smuggling`
  * **派生下载归档与内含脚本**：SVG 解码生成 `83,877` 字节 `blob:` HTML 页面，自动释放随机命名加密 ZIP 归档（底层生成 `<10位随机字符>_DOC_<时间戳>.zip`，同时经全局点击监听与 `MutationObserver` 将链接下载名同步覆写为 `PDF COMPROBANTE DE ACCION DE CARTERA.zip`，体积 `45,543` 字节）；压缩包内含加密保护脚本 **`PDF COMPROBANTE DE ACCION DE CARTERA.js`**（未压缩体积 `2,335,984` 字节 / 压缩后 `45,315` 字节），且页面显示口令 **`5521`** 实测可成功解密该内层脚本
  * **网络与域名特征**：全离线多层嵌套走私架构，SVG 与解码后 HTML 内部均无外部载荷 URL 或密码输入表单
  * **SHA-256**：`a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767`（关联加密归档包 SHA-256：`3c456e0dce6fc4b2e26efdea19ddb6390037fc4faf299e7122bb964d4928f7de`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-SVG-Smuggling_a7e5ec1cea5b_a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-SVG-Smuggling_a7e5ec1cea5bfcdd.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明图元噪声混淆与 Grupo Aval 仿冒文档入口渲染

* **行为序列与强迫交互**：
  1. 攻击者投递带有黑产免杀命名特征的 `.svg` 诱饵文件（`PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg`，“债务催收凭证_免杀版”）；文件尾部批量堆砌了大量 `fill='transparent' opacity='0'` 的 `<circle>`、`<rect>`、`<ellipse>` 透明形状与零透明度随机 6 位十六进制 `<text>` 节点（如 `93bcec`、`d1f3b3`、`7ecc7e` 等），在用户视觉不可见的情况下大幅稀释代码比例并干扰静态哈希与特征统计。
  2. 受害者打开 `.svg` 后，整页渲染出一幅高仿哥伦比亚 **Grupo Aval** 官网截图（含 `3T25` 业绩公告与旗下多家银行标志），并在图像中央叠加醒目的下载指引「DESCARGAR DOCUMENTO / Grupo Aval」；根节点设置 `style="cursor:pointer;"`，将整张页面伪装为可点击的官方下载入口。
* **真实诱骗原话 / 界面文案**：

> **【SVG 首屏内嵌仿冒 Grupo Aval 官网截图核心文案（西班牙语实录）】**
> * 仿冒站点抬头与公告栏：`"Grupo Aval / 31 de Octubre de 2025 - Colombia 15:9 / GRUPO AVAL ACCIONES Y VALORES S.A. / RESULTADOS CONSOLIDADOS 3T25"`（西班牙语：“Grupo Aval / 2025年10月31日 - 哥伦比亚 15:9 / Grupo Aval 股份与证券公司 / 2025年第三季度合并业绩”）
> * 中央叠加下载引导标语：`"DESCARGAR DOCUMENTO"`（西班牙语：“下载文档”） · `"Grupo Aval / Carrera 13 No. 26A-47, Bogotá, D.C. | Línea Nacional: 01 8000 111901"`（西班牙语：“Grupo Aval / 波哥大第 13 大道 26A-47 号 | 全国热线：01 8000 111901”）

#### 阶段 2：点击热区还原乱序数组并派生 `blob:` 假司法付款查询门户

* **行为序列与强迫交互**：
  1. 页面加载经过 `300–1500` 毫秒随机延迟后，SVG 内嵌脚本按置换索引重排 `1,598` 个字符串片段并执行双密钥逐字节异或解码，在客户端内存中还原出一份完整的 `83,877` 字节 HTML 文档（并校验以 `<` 开头）。
  2. 受害者点击首屏“下载文档”画面后，全局 `click` 监听函数即时将上述 HTML 封装为 `type: "text/html"` 的 `Blob` URL 并通过 `window.open(url, "_blank")` 在新标签页展开，呈现冒充「司法监管局——付款凭证查询系统」的动态交互门户，展示凭证号 `FGN-2027-206012` 并自动启动假文件校验进度条。
* **真实诱骗原话 / 界面文案**：

> **【派生 `blob:` 假司法付款查询页面可见文案（西班牙语实录）】**
> * 页面标题与机构抬头：`"SUPERINTENDENCIA DE JUSTICIA - Sistema de Consulta"`（西班牙语：“司法监管局——查询系统”） · `"COMPROBANTE DE PAGO / GRUPO AVAL / Grupo Aval: confianza que impulsa tu progreso."`（西班牙语：“付款凭证 / Grupo Aval / Grupo Aval：推动您进步的信赖。”）
> * 查询主题与凭证号：`"Consulta de Comprobantes de Pago"`（西班牙语：“付款凭证查询”） · `"Numero de Comprobante: FGN-2027-206012"`（西班牙语：“凭证编号：FGN-2027-206012”）
> * 假进度条滚动提示：`"Procesando Documentos Oficiales"`（西班牙语：“正在处理官方文件”） · `"Iniciando descarga..."`（西班牙语：“正在开始下载...”） · `"Verificando integridad de archivos..."`（西班牙语：“正在验证文件完整性...”） · `"Descargando documentos oficiales..."`（西班牙语：“正在下载官方文件...”） · `"Procesando informacion judicial..."`（西班牙语：“正在处理司法信息...”） · `"Aplicando medidas de seguridad..."`（西班牙语：“正在应用安全措施...”） · `"Preparando descarga segura..."`（西班牙语：“正在准备安全下载...”） · `"Finalizando proceso..."`（西班牙语：“正在完成处理...”）

#### 阶段 3：自动释放加密 ZIP 压缩包并屏幕下发口令 `5521` 诱导人工解包

* **行为序列与强迫交互**：
  1. 进度条抵达 `100%` 后，派生页面自动从 3 种交替编码格式（标准 Base64、URL-Safe Base64、十六进制）的片段数组中拼接出 `45,543` 字节加密 ZIP 归档（`download_1029a05d8df24c36` 函数内含随机垃圾数据混淆计算，同时由 `MutationObserver` 与点击监听器锁定下载名 `PDF COMPROBANTE DE ACCION DE CARTERA.zip`）并自动触发下载。
  2. 下载发起 `0.5` 秒后，页面自动隐藏进度条、展示“官方文件已成功处理”，随即平滑滚动至醒目的「安全信息」面板，通过末尾脚本将初始占位符 `MNOFI10` 动态替换为 **`5521`**，向受害者明文告知解压密码并警告“此密钥唯一且无法再次找回”，诱导用户手动输入口令打开被加密保护以逃避静态查杀的压缩包。
* **真实诱骗原话 / 界面文案**：

> **【下载完成状态与安全口令引导文案（西班牙语实录）】**
> * 完成确认提示：`"100% completado / Descarga finalizada exitosamente"`（西班牙语：“已完成 100% / 下载成功完成”） · `"Descarga Completada Exitosamente / Los documentos oficiales han sido procesados correctamente"`（西班牙语：“下载成功完成 / 官方文件已正确处理”）
> * 安全口令指引：`"Informacion de Seguridad"`（西班牙语：“安全信息”） · `"Para acceder a los documentos protegidos, utilice la siguiente clave de seguridad:"`（西班牙语：“要访问受保护的文件，请使用以下安全密钥：”）
> * 屏幕上动态显露的解压口令：`"5521"`（由页面末尾脚本动态写入覆写原占位文本 `"MNOFI10"`）
> * 紧迫性警告：`"Importante: Conserve esta clave para acceder a su documentacion oficial. Esta clave es unica y no podra ser recuperada posteriormente."`（西班牙语：“重要提示：请妥善保管此密钥以访问您的官方文件。该密钥唯一，后续无法找回。”）

#### 阶段 4：人工输入口令解压并运行 2.33 MB 高度混淆 `.js` 脚本（静态边界说明）

* **行为序列与强迫交互**：
  1. 受害者使用页面给出的口令 `5521` 解压 ZIP 归档后，将提取出一份名为 `PDF COMPROBANTE DE ACCION DE CARTERA.js` 的可执行脚本（未压缩体积达 `2,335,984` 字节）。
  2. 经静态使用口令 `5521` 校验 ZIP 内部结构，该 `.js` 脚本采用包含多字节 Unicode 符号（如藏文及 Emoji 字符）的字符串混淆壳（`this.polydeistical` 拼接 `measuring(...)` 调用）；若用户在 Windows 上双击运行，将触发 Windows Script Host 恶意执行链路。当前 SVG 与派生 HTML 均无密码输入表单，分析边界止于离线静态解压验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层编码封装、仿冒底图与零透明度噪声节点结构**：
  * SVG 主体在 `<script><![CDATA[...]]>` 内通过置换乱序数组（`_AOAExzCbNW` / `_AQttyjoFls`）与双密钥异或恢复派生 HTML，中部渲染整幅仿冒 Grupo Aval 官网底图，尾部大量堆砌 `opacity='0'` 的无害几何及文本噪声节点：
```xml
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="100%" height="100%" style="cursor:pointer;">
  <script><![CDATA[
    /* _AOAExzCbNW (1598 段乱序片段) + _AQttyjoFls (置换索引) + 双密钥 (_sRXPbkyood, _k2) */
    /* 延迟 300-1500ms 还原 83,877 字节派生 HTML；点击整页即打开 blob: 假司法付款凭证页 */
    /* 派生 HTML 再重组 frags_3b02ef03a8480693 释放口令为 "5521" 的加密 ZIP (内含 2.33MB .js) */
  ]]></script>
  <image href="data:image/png;base64,<GRUPO_AVAL_FAKE_PORTAL_SCREENSHOT_OMITTED>" width="100%" height="100%" />
  <!-- 尾部海量零透明度形状与十六进制文本噪声，稀释代码比例与哈希特征 -->
  <rect x='192' y='412' width='45' height='14' fill='transparent' opacity='0' />
  <text x='203' y='404' opacity='0'>93bcec</text>
  <circle cx='481' cy='177' r='18' fill='transparent' opacity='0' />
  <text x='429' y='58' opacity='0'>d1f3b3</text>
</svg>
```
* **机制架构与防御缓解**：
  * **防御规避与初始访问架构**：采用“SVG 容器 + 双层客户端 `blob:` 走私 + 加密压缩包配合界面明文告知解压密码 + 零透明度 DOM 噪声填充”的复合逃逸体系，既使文件主体高熵特征与视觉面积发生畸变，又通过 ZIP 加密阻断邮件网关和终端静态引擎对内层 `.js` 的直接透视。
  * **端侧防御建议**：在 SVG 解析前剥离 `opacity='0'` 与 `fill='transparent'` 的无效视觉噪声节点以恢复真实脚本密度特征；对本地 `.svg` 触发的 `blob:` 新标签页弹窗及其自动下载的加密压缩包实施强拦截与用户风险提示。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live_2026`（家族分类：`LATAM-SVG-Smuggling`；关联原始文件名 `PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg`）
  * **SHA-256**：`a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767`（关联归档包 `3c456e0dce6fc4b2e26efdea19ddb6390037fc4faf299e7122bb964d4928f7de`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-SVG-Smuggling_a7e5ec1cea5b_a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-SVG-Smuggling_a7e5ec1cea5bfcdd.svg`
  * **本地历史归档样本路径**：[a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7e5ec1cea5bfcdd/a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg)
