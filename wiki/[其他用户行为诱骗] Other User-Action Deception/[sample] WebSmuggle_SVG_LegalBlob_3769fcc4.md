# [sample] WebSmuggle_SVG_LegalBlob_3769fcc4（仿哥伦比亚总检察院门户与 `data-*` 分片加密属性 SVG 反调试走私样本）

* **攻击类型**：Web 矢量图走私与政务品牌仿冒（SVG HTML Smuggling / Defense Evasion）· 伪造哥伦比亚国家总检察院公民查询门户位图，将加密载荷切片隐藏于随机十六进制 `data-*` 属性，结合耗时反调试门控与单次点击释放 HTML Blob
* **活跃时间与地区**：2026-05-13 首次捕获 · 面向拉丁美洲 / 哥伦比亚用户（界面采用西班牙语，图面落款日期 `miércoles, 12 de noviembre de 2025 10:19 am`）；实样体积 `985,965` 字节，原始记录未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **诱饵文件名与结构**：`SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg`（源情报关联命名；磁盘实样 `985,965` 字节，根节点挂载 26 个随机十六进制 `data-*` 属性、内嵌 `626,346` 字节 `1361×887` Base64 PNG 位图与 CDATA 防重入脚本）
  * **仿冒机构**：`Fiscalía General de la Nación`（哥伦比亚国家总检察院 / `gov.co`）
  * **恶意家族**：`LATAM-EncryptedSVGSmuggle`
  * **网络与域名特征**：全离线自包含 SVG，无外链 URL 或网页密码输入框（仅包含 SVG/XLink 标准命名空间）
  * **SHA-256**：`3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-EncryptedSVGSmuggle_3769fcc4a711_3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-EncryptedSVGSmuggle_3769fcc4a7117709.svg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：刑事法律主题 SVG 投递与仿哥伦比亚总检察院查询门户渲染

* **行为序列与强迫交互**：
  1. 攻击者以刑事案件措施管理与控制为主题命名 `.svg` 附件实施投递，借助纯图像文件后缀规避邮件网关附件过滤。
  2. 浏览器打开该文件后，通过 `<clipPath>` 与 `<image>` 完整渲染出一张高仿哥伦比亚国家总检察院（`Fiscalía General de la Nación`）官网公民查询页面：顶部展示检方徽标、国徽与 `gov.co` 导航栏，左侧列举涉案查询、强制追缴通知及引渡探视申请等司法菜单，页面中央给出醒目的操作指引 `DESCARGAR DOCUMENTO`（下载文档）。
* **真实诱骗原话 / 界面文案**：

> **【内嵌 PNG 仿冒哥伦比亚总检察院门户界面文案（西班牙语原图实录）】**
> * 顶部栏与时间：`"miércoles, 12 de noviembre de 2025 10:19 am"` / `"FISCALÍA GENERAL DE LA NACIÓN"` / `"gov.co"`（西班牙语：“2025 年 11 月 12 日星期三 10:19 / 国家总检察院”）
> * 门户主横幅：`"Portal de Consulta Ciudadana / Sistema de Información Judicial"`（西班牙语：“公民查询门户 / 司法信息系统”）
> * 左侧查询菜单：`"Consultas"` / `"+ Consulta tu caso"` / `"+ Pago de Sentencias y Conciliaciones"` / `"+ Notificaciones por aviso cobro coactivo"` / `"+ Notificaciones Judiciales"`（西班牙语：“查询 / 查询您的案件 / 判决与和解付款 / 强制追缴公告通知 / 司法通知”）
> * 中央核心诱导文案：`"DESCARGAR DOCUMENTO"`（西班牙语：“下载文档”）
> * 机构署名：`"Fiscalia General de la Nación / Diagonal 22G No. 52-01, Bogotá D.C. | Línea Nacional: 122"`

#### 阶段 2：`debugger` 耗时反调试门控与单次防重入监听激活

* **行为序列与强迫交互**：
  1. 加载完成后，CDATA 内嵌脚本首先通过全局标识 `window._AaRdxzES` 防止脚本在同上下文重复注入，并采用 `300–1300 ms` 随机定时器延迟执行主初始化逻辑。
  2. 脚本利用 `performance.now()` 前后包裹 `debugger;` 指令探测分析环境：若断点耗时超过 `120 ms`（判定处于开发者工具或分析器调试中）则立即中止；通过检测后，脚本提取分散在 `<svg>` 根节点 26 个随机十六进制 `data-*` 属性与字符串数组中的分片数据在内存还原 HTML，将鼠标样式置为 `pointer` 并绑定一次性 `click` 监听器（通过 `used` 标志与 `stopPropagation()` 确保仅触发一次）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（交互复用阶段 1 门户图像中的 `DESCARGAR DOCUMENTO` 诱导点击）。

#### 阶段 3：点击门户图像触发内存 HTML Blob 展开（静态边界）

* **行为序列与强迫交互**：
  1. 受害者点击门户页面任意位置以“下载司法文档”后，监听器将还原得到的 HTML 封装为 `text/html` 类型 `Blob` 并经 `window.open` 在新标签页展开（若弹窗被拦截则回退至当前页 `location.href` 跳转），4 秒后撤销临时对象 URL 以消除持久化痕迹。
  2. 静态实测边界：当前 SVG 样本不含外部网络请求及 `<input type="password">` 控件，具体后续欺诈页面或二进制下载动作被封装在客户端解密后的 HTML 载荷中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`data-*` 十六进制分片属性与位图包裹结构**：
  * 样本将约 `840 KB` 的分段加密载荷拆散存放在 `<svg>` 根标签的 26 个随机命名 `data-<24位十六进制>` 属性中（以 `_` 分隔十六进制字符片段），并与正常矢量图元混排：
```xml
<svg data-f70e8c7a4b6702d4fb789286="409b43fa3d3d_d5550a44a6eb49a88a43f928d43693c6_..."
     data-9bcee43c86f56ec10188bd45="..." ...>
  <clipPath id="p.0"><path d="m0 0l960.0 0l0 720.0l-960.0 0l0 -720.0z" clip-rule="nonzero"/></clipPath>
  <g clip-path="url(#p.0)">
    <image clip-path="url(#p.1)" width="1361.0" height="887.0" xlink:href="data:image/png;base64,<FISCALIA_PORTAL_OMITTED>"/>
  </g>
  <!-- 尾部 <![CDATA[...]]> 包含防调试探测、随机延迟及一次性 Blob 展开逻辑 -->
</svg>
```
* **对抗走私架构与防御缓解**：
  * **架构原理（防御规避 / 初始访问）**：通过“根节点随机 `data-*` 分片存储 + 字符串数组混淆 + `debugger` 耗时反调试门控 + 一次性点击释放内存 HTML Blob”，既躲避传统脚本关键字查杀与安全人员 DevTools 动态审查，又实现完全离线交付。
  * **防御缓解措施**：在邮件与终端检测策略中识别含异常超长随机 `data-*` 属性集群、CDATA 含 `debugger` 时间探测原语或兼带全屏仿政务图片与 `<script>` 的 `.svg` 文档，并拦截由本地 SVG 触发的 `blob:` HTML 导航。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于本地归档实样静态核验与原样本档案整理）。
* **真实下载样本**：
  * **来源池与情报标签**：`live_malwarebazaar`（家族分类：`LATAM-EncryptedSVGSmuggle`；关联文件名 `SISTEMA LEGALES EN GESTIÓN Y CONTROL DE MEDIDAS PENALES_.svg`）
  * **SHA-256**：`3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/raw_archives/LATAM-EncryptedSVGSmuggle_3769fcc4a711_3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Web/malicious_samples/payloads/LATAM-EncryptedSVGSmuggle_3769fcc4a7117709.svg`
  * **关联本地历史归档路径**：[3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3769fcc4a7117709/3769fcc4a7117709dfbf994e6cdaa62e181f5b0ddcab1b62a4e0700ab9fe3710.svg)
