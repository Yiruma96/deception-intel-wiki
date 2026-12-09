# [sample] PureRAT 西班牙语年度财报宏表格样本（CuentasAnuales.xlsm · URLDownloadToFileA 拉取 .bin 加载 .xll · 728a2f85）

* **攻击类型**：其他用户行为诱骗（恶意 Office 宏文档诱导启用内容与原生 API 跨位下载加载 `.xll` / Malicious XLSM Macro + XLL Dropper） · 伪装成西班牙企业年度财务报表，在文档内嵌套西班牙语强制提示及高仿 Office 启用内容横幅截图，诱导财务人员点击“启用内容”后直接调用 Win32 `URLDownloadToFileA` 从仿冒电子发票平台下载二进制并注册为 Excel 加载项（`.xll`）在同进程内执行
* **活跃时间与地区**：2026-07-30 首次捕获（MalwareBazaar 归档；OOXML 元数据创建时间为 `2026-07-28`） · 面向西班牙语企业财务人员；原始档案未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：
  * **诱饵宏工作簿**：`CuentasAnuales.xlsm`（`29,073` 字节，OOXML 压缩包内含 15 个条目，元数据作者 `Admin`）
  * **恶意家族与归属标签**：`PureRAT` / `PureRAT-URLDownloadXLL-XLSM`
  * **仿冒载荷下载端点（已去活）**：`hxxps://panel[.]b2brouter-secure[.]com/doc-fac[.]bin`（仿冒西班牙电子发票平台 `b2brouter`）
  * **本地落盘加载项文件名**：`mi_complemento.xll`（保存于临时目录或工作簿同级目录并由 `Application.RegisterXLL` 加载）
  * **SHA-256**：`728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT-URLDownloadXLL-XLSM_728a2f85c9ff_728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT-URLDownloadXLL-XLSM_728a2f85c9ff8bbb.xlsm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西班牙语年度财报宏表格投递

* **行为序列与强迫交互**：
  1. 攻击者以西班牙企业年度账目为主题投递启用宏的工作簿 `CuentasAnuales.xlsm`（29,073 字节），利用常规财务往来场景降低收件人戒心。
  2. 文档仅包含单个工作表 `Sheet1`，打开时不会直接显示任何财务明细数据，而是将视觉焦点引导至宏启用提示。
* **真实诱骗原话 / 界面文案**：原文未披露前置钓鱼邮件正文话术。

#### 阶段 2：表内强迫文本与高仿警告栏图片诱导启用宏

* **行为序列与强迫交互**：
  1. 受害者在 Excel 打开文件后，工作表 `Sheet1`（`A1:A2`）显示西班牙语全大写强制提示，声称必须启用宏才能正常浏览文档内容。
  2. 同时在文档绘图层（`xl/media/image1.png`）嵌入一张高仿 Office 黄色安全警告栏图片，用醒目的红色箭头直接指向 `Enable Content` 按钮图像，制造“系统要求点击启用”的强迫交互效果。
* **真实诱骗原话 / 界面文案**：

> **【工作表正文提示（提取自 `xl/sharedStrings.xml`）】**
> * `"SE DEBEN DE HABILITAR LAS MACROS PARA VISUALIZAR CORRECTAMENTE EL DOCUMENTO"`（西班牙语，意为：“必须启用宏才能正确查看该文档”）
> * `"CUENTAS ANUALES"`（西班牙语，意为：“年度财务报表”）
>
> **【高仿安全警告栏内嵌图片文案（提取自 `xl/media/image1.png`）】**
> * `"SECURITY WARNING  Macros have been disabled.  [ Enable Content ]"`（英语，配红色箭头指向按钮，意为：“安全警告：宏已被禁用。[启用内容]”）

#### 阶段 3：触发 `Workbook_Open` 并调用原生 Win32 API 拉取远程二进制

* **行为序列与强迫交互**：
  1. 一旦用户点击“启用内容”，`ThisWorkbook` 内的 `Workbook_Open` 自动事件立即触发。
  2. 宏代码绕开高噪音的 PowerShell 或 `WScript` 子进程派生，直接在 VBA 中声明兼容 32/64 位 Office 环境的原生 Win32 API `URLDownloadToFileA`（源自 `urlmon`）。
  3. 随后宏向仿冒西班牙电子发票平台 `b2brouter` 的恶意域名 `hxxps://panel[.]b2brouter-secure[.]com/doc-fac[.]bin` 发起下载，并将 `.bin` 载荷以 `mi_complemento.xll` 之名保存至临时目录或工作簿同路径下。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的前端引导话术（宏源码注释中使用西班牙语标注下载路径与用途）。

#### 阶段 4：以 Excel `.xll` 加载项形式在同进程内静默执行远控

* **行为序列与强迫交互**：
  1. 下载完成后，VBA 宏通过 `Application.RegisterXLL` 直接将落盘的 `mi_complemento.xll` 作为原生 DLL 加载项注入当前 `EXCEL.EXE` 进程空间执行，避免新建可疑脚本解释器子进程。
  2. 依据 MalwareBazaar 情报归类与原档案分析，该加载项进一步在宿主上激活 `PureRAT` 远控功能。
* **真实诱骗原话 / 界面文案**：原文未披露前置社工话术（宏代码中仅含西班牙语执行成功/失败提示弹窗文本）。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 容器与宏工程静态特征（核验自实样 `728a2f85...xlsm`，29,073 字节）**：
  * **容器布局**：标准 ZIP/OOXML 包结构，含 `xl/sharedStrings.xml`（2 条诱饵文本）、`xl/drawings/drawing1.xml` 及 `xl/media/image1.png`（高仿“Enable Content”箭头提示图）与 `xl/vbaProject.bin`（19,968 字节）。
  * **VBA 关键标识**：二进制流内检出 `Workbook_Open`、`URLDownloadToFile`（`urlmon` / `URLDownloadToFileA`、`PtrSafe` 跨位声明）、`RegisterXLL`、`AddIns` 及西班牙语注释（如 `Declaración de la API URLDownloadToFile`、`carpeta temporal o misma carpeta del XLSM`），反映其通过办公宏无子进程化 API 调用与原生加载项机制规避传统进程树检测（涉及用户宏启用诱导与原生代码加载执行）。
* **端侧防御与检测要点**：
  * 针对宏工作簿应联合检测表内“启用宏”诱饵文本、警告栏箭头图片与 `vbaProject.bin` 中 `URLDownloadToFileA`/`RegisterXLL` 高危 API 组合。
  * 运行时防护应拦截 `EXCEL.EXE` 直接访问非可信外部端点下载二进制并随即加载未签名 `.xll` 文件的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `PureRAT-URLDownloadXLL-XLSM_728a2f85c9ff8bbb.xlsm` 静态提取核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7/](https://bazaar.abuse.ch/sample/728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7/)
  * **SHA-256**：`728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/PureRAT-URLDownloadXLL-XLSM_728a2f85c9ff_728a2f85c9ff8bbb463e93253ec05e8f3933271887457c5a0f5d4933ec8712c7.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/PureRAT-URLDownloadXLL-XLSM_728a2f85c9ff8bbb.xlsm`
