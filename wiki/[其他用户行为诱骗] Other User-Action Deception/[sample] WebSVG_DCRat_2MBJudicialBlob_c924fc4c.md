# [sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c（2.42 MB 哥伦比亚司法传票 SVG 多层离线 Blob 走私与 VBS/PowerShell 载荷投递样本）

* **攻击类型**：Web SVG 离线走私与多阶段脚本投递（SVG-to-HTML Blob Smuggling / VBS & PowerShell Stager） · 以高仿哥伦比亚检方与司法分支查询门户制造法律恐慌，诱骗点击矢量画布展开离线下载页并自动释放 `.vbs` 载荷
* **活跃时间与地区**：2025-09-11 首次捕获（MalwareBazaar） · 面向拉丁美洲 / 哥伦比亚西班牙语受众（冒用 `Fiscalía General de la Nación` 与 `Rama Judicial` 名义）；磁盘实样 `2,423,622` 字节，原档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与关联文件名**：原档案关联文件名 `Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg`（磁盘实样 `2,423,622` 字节）；点击后经内存 `Blob` 展开离线 HTML 下载页并自动落地 `DOCUMENTO_OFICIAL_JUZGADO.vbs`（`386,008` 字节 UTF-16LE）
  * **冒用机构与案号诱饵**：`Fiscalía General de la Nación`（案号 `Radicado: FGN-2023-492017`、地址标注 `Diagonal 22G No. 52-01, Bogotá D.C.`）、`Rama Judicial / República de Colombia / Juzgado de Ejecución de Sentencias`
  * **恶意家族**：`DCRat-SVGSmuggle`（原档案归属 DCRat；本地可验证字节覆盖至阶段 3 PowerShell 远端拉取节点）
  * **二阶段外联地址（已去活）**：`hxxps://dpaste[.]org/ccryb/raw`（由内嵌 `.vbs` 解码释放的 PowerShell 逻辑引用）
  * **SHA-256**：`c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/DCRat-SVGSmuggle_c924fc4c8bb8_c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/DCRat-SVGSmuggle_c924fc4c8bb82c61.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：哥伦比亚民事法庭传票主题 SVG 投递与高仿检方门户图形展示

* **行为序列与强迫交互**：
  1. 攻击者以西班牙语民事起诉电子通知文件名（`Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg`）投递 `2.42 MB` 巨型 SVG 附件，借矢量图形格式绕过常规文档与可执行体过滤。
  2. 受害者在浏览器中打开该 `.svg` 后，画布全屏渲染内嵌的 `1536×1024` 分辨率 PNG 图像（`1,273,704` 字节），高仿哥伦比亚总检察长办公室“公民查询门户”，声称涉案文档已生成且即将自动下载，并叠置 `200` 个近透明几何圆点及全局点击监听，诱导点击 `DESCARGAR DOCUMENTO` 区域。
* **真实诱骗原话 / 界面文案**：

> **【SVG 内嵌高仿哥伦比亚检方门户 PNG 画面文案（本地实样提取）】**
> * `"FISCALÍA GENERAL DE LA NACION"` / `"Portal de Consulta Ciudadana"` / `"Sistema de Información Judicial"`（西班牙语：“国家总检察院 / 公民查询门户 / 司法信息系统”）
> * `"Consulta de Procesos Judiciales"` / `"Radicado: FGN-2023-492017"`（西班牙语：“司法程序查询 / 案号：FGN-2023-492017”）
> * `"Se ha generado documentación relacionada con su consulta en el sistema de información judicial. La descarga de los documentos oficiales se iniciará automáticamente."`（西班牙语：“司法信息系统中已生成与您查询相关的文件，官方文件下载将自动开始。”）
> * `"DESCARGAR DOCUMENTO"`（西班牙语，页面中央行动按钮：“下载文件”）
> * `"Fiscalia General de la Nación / Diagonal 22G No. 52-01, Bogotá D.C. | Líneas Nacional: 122"`（西班牙语，冒用机构地址与热线落款）

#### 阶段 2：点击画布离线展开司法进度页并静默下载 `.vbs` 载荷

* **行为序列与强迫交互**：
  1. 受害者点击画布后，内联脚本从 Base64 变量 `archivohtml`（`692,652` 字符）解码出完整西班牙语 HTML 文档，经 `Blob` 对象在新标签页离线渲染。
  2. 新页面仿冒哥伦比亚“司法分支判决执行法院官方程序查询”，展示递增至 `100%` 的伪造下载进度条，并在 `2.5` 秒后自动经客户端 `Blob` 触发下载，将 `DOCUMENTO_OFICIAL_JUZGADO.vbs`（`386,008` 字节）写入本地下载目录，随后展示“认证文件有效生成”的蓝色横幅。
* **真实诱骗原话 / 界面文案**：

> **【Blob 展开后的仿冒哥伦比亚司法分支页面文案（`archivohtml` 解码实测）】**
> * `"Rama Judicial - Consulta de Procesos"` / `"RAMA JUDICIAL / Republica de Colombia / Juzgado de Ejecucion de Sentencias"`（西班牙语：“司法分支 - 案件查询 / 哥伦比亚共和国 / 判决执行法院”）
> * `"Consulta Oficial del Proceso"` / `"Se ha generado la documentacion correspondiente. La descarga se iniciara automaticamente."`（西班牙语：“官方程序查询 / 已生成相应文件，下载将自动开始。”）
> * `"Preparando Descarga"` → `"Procesando documentos del juzgado..."` → `"Iniciando descarga..."`（西班牙语：“正在准备下载 → 正在处理法院文件…… → 正在开始下载……”）
> * `"Descarga Finalizada"` / `"Los documentos han sido descargados correctamente."` / `"Descarga completa - Verifique su carpeta de descargas."`（西班牙语：“下载完成 / 文件已成功下载 / 下载完毕——请检查您的下载文件夹。”）
> * `"La Rama Judicial certifica la autenticidad de este proceso y valida la generacion del documento."`（西班牙语：“司法分支证明本程序的真实性并确认文件已有效生成。”）

#### 阶段 3：诱导运行 `.vbs` 激活隐藏 PowerShell 与远端载荷拉取

* **行为序列与强迫交互**：
  1. 受害者依据下载完成提示在本地下载目录双击运行 `DOCUMENTO_OFICIAL_JUZGADO.vbs`。
  2. 该 `.vbs` 混杂 `740` 行无意义字符注释以稀释恶意代码特征，其余 `14` 行有效逻辑将字符替换混淆的 Base64 数据解码后在隐藏窗口执行 PowerShell，向 `hxxps://dpaste[.]org/ccryb/raw` 请求后续载荷以部署远控木马（远端托管文本及后续二进制载荷位于外部站点，未包含在本地单文件样本内）。
* **真实诱骗原话 / 界面文案**：原文与本地实样未披露本阶段新增前端话术（依赖阶段 2 提示引导用户执行已下载的 `.vbs` 文件）。

---

### 真实样本静态逆向与代码对抗特征

* **巨型噪声填充与无外链分层走私结构**：
  * 全样本 `2,423,622` 字节为纯文本 XML/SVG，无任何外部网络 URL（仅含标准 `http://www.w3.org/2000/svg` 命名空间）；脚本区前部填充 `80–100` 组 32 位十六进制随机命名的无效变量（`var_<32hex>`）与空耗函数（`func_<32hex>`，注释标注 `Variables dummy MASIVAS` / `Funciones dummy MASIVAS`），尾部附加 `200` 个 `fill='transparent' opacity='0.01'` 的透明 `<circle>` 节点，核心视觉完全依赖内嵌 `1536×1024` Base64 PNG 位图（含 C2PA 来源元数据）。
  * 以下为剥离可执行投递代码后的非功能性外层 SVG 结构锚点：
```xml
<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="100%" height="100%" onclick="<TRIGGER_REMOVED>">
  <!-- 头部含大量 var_<32hex> / func_<32hex> 静态噪声填充及编码后的 archivohtml 数据块 -->
  <image href="data:image/png;base64,<DECOY_PNG_1536x1024_OMITTED>" width="100%" height="100%" />
  <circle cx="570" cy="380" r="10" fill="transparent" opacity="0.01" /> <!-- 共 200 个近透明几何填充 -->
</svg>
```
* **对抗架构与防御缓解概念**：
  * **走私与级联解码架构（初始访问 / 防御规避）**：采用“纯图 SVG 容器（无可见文本、无外链）→ 点击触发内存 `Blob` 离线 HTML 伪下载页 → 客户端释放 UTF-16LE 注释膨胀 `.vbs` → 隐藏 PowerShell 拉取公开文本粘贴服务（`dpaste[.]org`）”的三跳离线封装设计，规避邮件网关的静态 URL 与二进制附件查杀。
  * **防御缓解措施**：网关及终端安全引擎应对内嵌大体积 Base64 数据与全局点击脚本的 `.svg` 实施隔离检查，阻断浏览器经 `blob:` URI 自动触发 `.vbs`/`.js`/`.bat` 等脚本文件落盘，并限制脚本解释器对文本粘贴平台的非授权远程执行请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原档案记录及本地 SVG 实样多层静态解码分析整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live` · 家族 `DCRat-SVGSmuggle` · 关联交付文件名 `Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg`（首次捕获 `2025-09-11`）
  * **完整 SHA-256**：`c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/DCRat-SVGSmuggle_c924fc4c8bb8_c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/DCRat-SVGSmuggle_c924fc4c8bb82c61.svg`
  * **关联本地历史归档路径**：[c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c924fc4c8bb82c61/c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg)；[c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip)（归档密码 `infected`）
