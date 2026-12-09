# [sample] WebSmuggle_SVG_IndetectableBlob_b4efe255（仿哥伦比亚金融集团 Grupo Aval 门户图片与隐形噪音对抗 SVG 加密走私样本）

* **攻击类型**：Web 矢量图走私与品牌仿冒（SVG HTML Smuggling / Brand Impersonation）· 嵌合高仿哥伦比亚 Grupo Aval 金融门户位图、零透明度十六进制噪音填充及延迟触发加密 HTML Blob 展开
* **活跃时间与地区**：2026-04-20 首次捕获 · 面向拉丁美洲 / 哥伦比亚企业及股东（页面采用西班牙语，落款标注 `31 de Octubre de 2025 - Colombia`）；实样体积 `634,313` 字节，原始记录未披露具体受害规模与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`NEXO OFICIAL DE REGISTRO DE CARTERA_indetectable.svg`（源情报关联命名，后缀直白携带西语免杀词 `indetectable`；磁盘实样 `634,313` 字节，内嵌 `366,258` 字节 Base64 PNG 门户截图、92 组隐形十六进制文本噪音节点及加密数组 `_XZnmLSdXZv`）
  * **仿冒品牌**：`Grupo Aval Acciones y Valores S.A.`（哥伦比亚大型金融控股集团）
  * **恶意家族**：`LATAM-EncryptedSVGSmuggle`
  * **网络与域名特征**：全离线自包含 SVG，无外链钓鱼 URL 或密码输入表单（仅含 SVG 标准命名空间）
  * **SHA-256**：`b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-EncryptedSVGSmuggle_b4efe255c427_b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-EncryptedSVGSmuggle_b4efe255c4271f4d.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免杀命名 SVG 投递与仿哥伦比亚 Grupo Aval 金融门户渲染

* **行为序列与强迫交互**：
  1. 攻击者通过邮件或文件渠道投递带免杀生成器痕迹的 `.svg` 载体（关联命名含 `_indetectable.svg`），利用浏览器本地渲染图像格式规避传统附件检测。
  2. 受害者打开文件后，SVG 内部 `<image>` 铺满整屏渲染出仿冒哥伦比亚金融集团 **Grupo Aval** 官网门户页面：包含 2025 年第三季度合并业绩电话会横幅、股东分红税务免税通知、股票行情与醒目的中央蓝色文字号召按钮 `DESCARGAR DOCUMENTO`（下载文档）。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 PNG 仿冒 Grupo Aval 金融门户界面核心文案（西班牙语原图实录）】**
> * 顶部栏与日期：`"Grupo AVAL"` / `"31 de Octubre de 2025 - Colombia 15:9"`（西班牙语：“2025 年 10 月 31 日 - 哥伦比亚”）
> * 活动横幅：`"GRUPO AVAL ACCIONES Y VALORES S.A. tiene el gusto de invitarlo a la presentación de los RESULTADOS CONSOLIDADOS 3T25"` / `"Clic aquí para registrarse a la teleconferencia"`（西班牙语：“Grupo Aval 诚邀您参加 2025 年第三季度合并业绩发布会 / 点击此处注册电话会议”）
> * 分红通知段落：`"Grupo Aval recuerda a sus accionistas que de acuerdo con la propuesta de Distribución de Accionistas que se llevó a cabo el día 28 de marzo de 2025, los pagos de los dividendos entre abril de 2025 y marzo de 2026 corresponden a no gravados para los accionistas y sujetos a retención en la fuente aplicable de acuerdo con las normas tributarias vigentes en Colombia."`（西班牙语：“Grupo Aval 提醒股东，根据 2025 年 3 月 28 日股东分配方案，2025 年 4 月至 2026 年 3 月期间的股息支付对股东免税，并按哥伦比亚现行税法适用代扣代缴。”）
> * 中央核心诱导按钮：`"DESCARGAR DOCUMENTO"`（西班牙语：“下载文档”）
> * 机构落款：`"Grupo Aval / Carrera 13 No. 26A-47, Bogotá, D.C. | Línea Nacional: 01 8000 111901"`

#### 阶段 2：隐形噪音对抗静态扫描与延迟激活全屏点击监听器

* **行为序列与强迫交互**：
  1. 为干扰基于词频与 DOM 特征的静态分类器，攻击者在 SVG 尾部注入大量 `opacity='0'` 的 6 位随机十六进制 `<text>` 节点及透明几何形状（`fill='transparent' opacity='0'`），视觉上完全不可见。
  2. 页面打开后，脚本通过 `300–1500 ms` 随机延迟避开即时静态分析，将声明于 `<script><![CDATA[...]]></script>` 中的加密 Base64 数组 `_XZnmLSdXZv` 进行双密钥异或解码，校验输出以 `<` 开头构成有效 HTML 后，将整个根文档指针样式设为 `cursor: pointer` 并绑定全局 `click` 事件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外话术（依赖阶段 1 图片中的 `DESCARGAR DOCUMENTO` 引导点击页面任意位置）。

#### 阶段 3：用户点击触发客户端 HTML Blob 新标签页展开（静态边界）

* **行为序列与强迫交互**：
  1. 当受害者点击伪装门户页面任意处尝试“下载文档”时，监听逻辑立即拦截事件冒泡，在浏览器内存将解密后的 HTML 字符串封装为 `text/html` 类型 `Blob` 对象并调用新标签页打开，全程零外部文件下载请求。
  2. 静态实测边界：当前 SVG 样本不含明文登录表单或 `<input type="password">`，第二阶段展示的真实钓鱼或木马投放 HTML 页面封装在异或加密数组内，需运行期解密后进一步确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐形噪音填充与高仿位图承载结构**：
  * 样本将欺诈界面整体封装于 `width="100%" height="100%"` 的内嵌位图内，并在其后密集堆砌零透明度十六进制短文本与透明矢量图形以稀释脚本与语义特征占比：
```xml
<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="100%" height="100%" style="cursor:pointer;">
  <!-- 脚本区声明超长数组 var _XZnmLSdXZv 与双密钥解密逻辑 -->
  <image href="data:image/png;base64,<GRUPO_AVAL_PORTAL_OMITTED>" width="100%" height="100%" />
  <text x='203' y='404' opacity='0'>93bcec</text>
  <circle cx='268' cy='63' r='4' fill='transparent' opacity='0' />
  <rect x='343' y='406' width='32' height='47' fill='transparent' opacity='0' />
</svg>
```
* **加密走私架构与防御缓解**：
  * **架构原理（防御规避 / 执行）**：结合“视觉位图遮蔽真实交互 + 零透明度 DOM 噪音填充 + 随机延迟触发的双密钥 XOR-Base64 内存 HTML Blob 展开”，同时规避静态 OCR/词频分析、网关附件查杀与沙箱即时行为捕获。
  * **防御缓解措施**：在邮件与终端渲染层拦截内含 `<script>` 块、大体积 Base64 数组或高密度 `opacity='0'` 无意义文本节点的 `.svg` 文件，并对由本地 `file://` SVG 上下文派生的 `blob:` 新标签页跳转实施策略阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`LATAM-EncryptedSVGSmuggle`；关联文件名 `NEXO OFICIAL DE REGISTRO DE CARTERA_indetectable.svg`）
  * **SHA-256**：`b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-EncryptedSVGSmuggle_b4efe255c427_b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-EncryptedSVGSmuggle_b4efe255c4271f4d.svg`
  * **关联本地历史归档路径**：[b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b4efe255c4271f4d/b4efe255c4271f4d40a926cc37bf97f90d0f3eda45490648362d22073d578f91.svg)
