# [sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba（含 Emoji 符号付款确认文件名 SVG 嵌套 DOM 替换与实体混淆短链重定向样本）

* **攻击类型**：Web SVG 嵌套走私与高仿 PDF 预览重定向（Nested SVG DOM Swap / HTML Entity Obfuscated Redirect） · 以嵌入绿勾与钱袋 Emoji 的西班牙语付款回单文件名提升点击率，加载后以 `loading image...` 占位并整树替换为高仿 `Adobe Acrobat Reader` 文档提示界面，借脚本节点重建触发短链跳转
* **活跃时间与地区**：2026-01-13 首次捕获（MalwareBazaar） · 面向西班牙语财务与商业受众；磁盘实样 `61,273` 字节（内含 Base64 编码的 `45,049` 字节内层 SVG），原档案未披露实际受害规模与涉案金额
* **涉事软件与样本**：
  * **诱饵载体与关联文件名**：原档案关联文件名 `CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg`（磁盘实样 `61,273` 字节）；内层界面模拟文件名 `documento_digital.pdf`
  * **仿冒品牌与界面标识**：`Adobe Acrobat Reader` / `Adobe PDF`（伪造版本号 `24.001.30225`）
  * **恶意家族**：`SVG-EmojiPaymentPhish`
  * **内层重定向短链（已去活）**：`hxxps://ja[.]cat/poqwuh`（藏匿于 Base64 解码后内层 SVG `<script>` 中，分号等字符采用十进制 HTML 实体编码混淆）
  * **SHA-256**：`ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-EmojiPaymentPhish_ca81a4ba7e0e_ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-EmojiPaymentPhish_ca81a4ba7e0ef624.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Emoji 吸睛命名付款回单 SVG 投递与外层极简加载占位

* **行为序列与强迫交互**：
  1. 攻击者以西班牙语“已登记付款确认”并插入绿勾与钱袋 Emoji（`CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg`）为文件名投递矢量图附件，增强邮件列表视觉吸引度并利用 `.svg` 格式规避传统可执行体与办公文档查杀。
  2. 受害者在浏览器中打开该附件后，外层 SVG 仅渲染白色背景矩形与居中静态文本 `"loading image..."`，而 `45,049` 字节的二阶段界面则以 Base64 形式藏匿于 `<script id="b64" type="application/octet-stream">` 数据块中。
* **真实诱骗原话 / 界面文案**：

> **【外层 SVG 初始占位界面文案（本地实样源码提取）】**
> * `"loading image..."`（英语，外层 `<text>` 占位提示：“正在加载图像……”）

#### 阶段 2：DOM 整树替换重构高仿 Adobe Acrobat Reader 西语文档提示界面

* **行为序列与强迫交互**：
  1. 外层脚本在客户端读取 `#b64` 数据并解码为独立 XML DOM 文档，随后清空当前文档根节点并逐一导入内层 SVG 节点，在本地完成视图替换。
  2. 替换后的矢量画布高仿 `Adobe Acrobat Reader` 菜单栏、工具栏、地址栏（`documento_digital.pdf`）、`Adobe PDF` 红色徽标（`24.001.30225`）及模糊化文档背景，告知预览不可用并引导下载或查阅 ZIP 压缩包。
* **真实诱骗原话 / 界面文案**：

> **【内层 SVG 高仿 Adobe PDF 界面文案（Base64 解码并还原 HTML 实体后实测）】**
> * `"Documento no disponible"`（西班牙语，内层 `<title>` 及画布主标题：“文档不可用”）
> * `"Aviso profesional estilo PDF indicando que la vista previa no está disponible."`（西班牙语，无障碍 `<desc>` 描述：“PDF 风格专业提示，表明预览不可用。”）
> * `"Adobe Acrobat Reader"` / `"Adobe PDF"` / `"24.001.30225"` / `"documento_digital.pdf"`（伪造阅读器窗体、红色徽标版本号与地址栏文件名）
> * `"No se pudo mostrar la vista previa del documento."`（西班牙语，副标题：“无法显示文档预览。”）
> * `"Revise el documento en el archivo ZIP descargado"`（西班牙语，红色提示语：“请查看已下载 ZIP 压缩包中的文档”）
> * `"Abrir ZIP"` / `"Haz clic para descargar o abrir el archivo ZIP con el documento."`（西班牙语，透明点击热区标题与说明：“打开 ZIP / 点击下载或打开包含文档的 ZIP 压缩包。”）

#### 阶段 3：脚本节点复活触发短链重定向及下游边界

* **行为序列与强迫交互**：
  1. 由于经 `importNode` 导入的 `<script>` 节点默认不会自动执行，外层脚本遍历内层脚本节点并借助 SVG 命名空间重建脚本元素以恢复执行流。
  2. 激活后的内层脚本触发页面向加泰罗尼亚短链 `hxxps://ja[.]cat/poqwuh` 跳转（同时包含透明可点击热区），意图将受害者引导至远端凭据钓鱼页或二阶段载荷下载点；远端短链实时响应体未包含在本地单文件样本中，且本地实样本身不含密码输入框。
* **真实诱骗原话 / 界面文案**：原文与本地实样未披露跳往远端短链后的下游页面话术。

---

### 真实样本静态逆向与代码对抗特征

* **非可执行数据块藏匿与 HTML 实体/注释填充混淆**：
  * 外层 SVG 为 `61,273` 字节纯文本容器，借非标准脚本类型 `type="application/octet-stream"` 逃避常规静态脚本提取；Base64 解码后的 `45,049` 字节内层 SVG 穿插大量 `<!-- filler -->` 填充注释，并将关键词与脚本字符拆分为十进制/十六进制混合 HTML 实体（如 `D&#111;cumento`、`&#x6F;fesi&#111;nal`、`&#59;`）。
  * 以下为剥离可执行 DOM 重注入与跳转逻辑后的非功能性结构标记：
```xml
<!-- 外层占位与非可执行 Base64 数据容器 -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <rect width="100%" height="100%" fill="#fff"/>
  <text x="400" y="300" font-family="sans-serif" text-anchor="middle" fill="#666">loading image...</text>
  <script id="b64" type="application/octet-stream"><INNER_SVG_BASE64_45049B_OMITTED></script>
</svg>

<!-- Base64 解码后的内层实体混淆标题与去活短链目标摘要 -->
<title id="title">D&#111;cumento no disponible</title>
<!-- 内层脚本还原跳转目标（已去活）：hxxps://ja[.]cat/poqwuh -->
```
* **对抗架构与防御缓解概念**：
  * **片段自重组架构（初始访问 / 防御规避）**：外层源码无任何外部目标域名（仅含 XML 命名空间），通过客户端 Base64 解码、XML DOM 整树替换以及在 SVG 命名空间动态重建脚本节点实现无外链加载器伪装，绕过静态 URL 扫描。
  * **防御缓解措施**：应对包含 `type="application/octet-stream"` 大段 Base64 编码块及基于 `DOMParser`/动态节点重建的 `.svg` 附件执行深度解码审计与高危隔离，并在用户打开后拦截由本地矢量图发起的外部短链重定向。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原档案记录及本地落盘 SVG 实样 Base64 解码与实体还原分析整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`MalwareBazaar_Live` · 家族 `SVG-EmojiPaymentPhish` · 关联交付文件名 `CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg`（首次捕获 `2026-01-13`）
  * **完整 SHA-256**：`ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/SVG-EmojiPaymentPhish_ca81a4ba7e0e_ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/SVG-EmojiPaymentPhish_ca81a4ba7e0ef624.svg`
  * **关联本地历史归档路径**：[ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ca81a4ba7e0ef624/ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg)；[ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip)（归档密码 `infected`）
