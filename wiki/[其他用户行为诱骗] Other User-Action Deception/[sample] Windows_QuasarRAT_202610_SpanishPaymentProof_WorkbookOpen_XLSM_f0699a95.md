# [sample] Windows 2026-10 QuasarRAT 西语付款凭证宏工作簿实样（Comprobante.de.Pago.xlsm · f0699a95）

* **攻击类型**：其他用户行为诱骗（西语财务凭证伪装与 Excel“启用内容”宏触发 · Initial Access / Execution）
* **活跃时间与地区**：2026-10-23 首次捕获（MalwareBazaar 归档；工作簿内部 `docProps/core.xml` 末次修改时间为 `2026-11-04T16:35:21Z`） · 面向西语及双语企业财务出纳岗位；原档案未披露具体受害国家、感染量与涉案金额
* **涉事软件与样本**：
  * **诱饵工作簿与结构特征**：原始交付文件名 `Comprobante.de.Pago.xlsm`（OOXML 含宏工作簿，实测体积 `226,688` 字节，含 `24` 个归档条目、`3` 张工作表与 `4` 个内嵌图片资源；`docProps` 含作者 `yinz`、修改者 `oplup`、公司 `Hewlett-Packard`）
  * **宏工程符号特征**：`xl/vbaProject.bin`（`23,040` 字节）检出自动宏入口 `Workbook_Open`、`CreateObject`、混淆变量 `ThfWshShellubjC` / `YhzWshShelluz` 及 `WScript.Shell`、`Shell.Application`、`microsoft.xmlhttp`、`adodb.stream` 标识（未见明文 C2 URL）
  * **恶意家族**：归档家族 `QuasarRAT`
  * **SHA-256**：`f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774`（ZIP 归档 SHA-256：`1ec6519af97bbbd8f8213d27bde2738cbf7599b84ac359dfbedb47135b7b8489`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT_f0699a95fc39_f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT_f0699a95fc39bed9.xlsm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西语付款凭证财务附件投递

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者通过财务往来主题钓鱼邮件附带西班牙语付款凭证工作簿 `Comprobante.de.Pago.xlsm` 投递，诱使目标出纳人员在 Excel 中打开查验单据。
* **真实诱骗原话 / 界面文案**：

> **【伪装投递文件名（情报归档元数据）】**
> * `"Comprobante.de.Pago.xlsm"`（西班牙语：“付款凭证.xlsm”）

#### 阶段 2：英西双语提示诱导解除保护并点击“启用内容”

* **行为序列与强迫交互**：
  1. 打开工作簿后，表内嵌入发票/SWIFT 提示图片及英西双语引导文案，以“防止第三方泄露”及“打印前清晰显示内容”为借口，迫使用户解除受保护视图并点击 Excel 顶部黄色安全横幅的“启用内容”（`Enable content` / `Habilitar contenido`）。
* **真实诱骗原话 / 界面文案**：

> **【Excel 工作簿内嵌英西双语诱骗文案（提取自 `xl/sharedStrings.xml`）】**
> * `"INVOICE"`（英语：“发票”）
> * `"Kindly click on Options>> Enable content to view clear document before printing."`（英语：“请点击‘选项 >> 启用内容’，以便在打印前清晰查看文档。”）
> * `"Note: The above Invoice is hereby not advisable to be shared or expose to any third party"`（英语：“注意：特此建议勿将上述发票分享或泄露给任何第三方。”）
> * `"Nota: Se recomienda no compartir ni exponer la información de Swift antes mencionada ante terceros."`（西班牙语：“注意：建议不要向第三方分享或披露上述 Swift 信息。”）
> * `"Por favor, haga clic en Opciones >> Habilitar contenido para visualizar el documento con claridad antes de imprimirlo."`（西班牙语：“请点击‘选项 >> 启用内容’，以便在打印前清晰显示文档。”）

#### 阶段 3：`Workbook_Open` 自动激活与 `QuasarRAT` 部署边界

* **行为序列与强迫交互**：
  1. 一旦用户点击“启用内容”，`ThisWorkbook` 中的 `Workbook_Open` 自动宏立即执行，经混淆变量调用 `microsoft.xmlhttp`、`adodb.stream`、`WScript.Shell` 与 `Shell.Application` 接口。
  2. 依据原档案情报，该宏链负责在后台下载并启动 `QuasarRAT` 远控木马以接管桌面与窃取凭据（本地 `vbaProject.bin` 静态扫描未见明文 URL，完整下载源与二阶段载荷需对宏流解码确认）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 工作簿结构与 VBA 工程符号锚点（核验自本地实样 `f0699a95...xlsm`，非可执行摘要）**：

```text
Container       : OOXML ZIP (226,688 B, 24 entries, Sheet1..Sheet3, 4 embedded media)
DocProps        : author="yinz" | lastModifiedBy="oplup" | company="Hewlett-Packard"
SharedStrings   : Bilingual EN/ES lure urging "Options>> Enable content" / "Habilitar contenido"
VBA Project     : xl/vbaProject.bin (23,040 B) | Entry: Workbook_Open | Vars: ThfWshShellubjC, YhzWshShelluz
COM / API Refs  : CreateObject | WScript.Shell | Shell.Application | microsoft.xmlhttp | adodb.stream
```

* **对抗原理与防御缓解**：
  * **对抗原理（Initial Access / Execution）**：利用企业财务“付款凭证 / SWIFT 发票”高可信业务场景结合“打印清晰度与防泄密”双语指令，诱导用户主动绕过 Office 默认宏拦截；宏内部对 Shell 变量名做轻度随机化混淆以规避简单关键字匹配。
  * **防御缓解**：在组织策略层面阻断来自外部互联网或邮件附件的 Office 文档宏执行；对内嵌 `Workbook_Open` 且在 `vbaProject.bin` 同时出现网络请求与文件流/脚本宿主 COM 对象引用的 `.xlsm` 文件实施网关与终端拦截，并监控 `EXCEL.EXE` 异常派生网络或脚本子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇严格依据原有样本档案及本地样本静态结构核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774/](https://bazaar.abuse.ch/sample/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774/)
  * **完整 SHA-256**：`f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774`（ZIP 归档 SHA-256：`1ec6519af97bbbd8f8213d27bde2738cbf7599b84ac359dfbedb47135b7b8489`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT_f0699a95fc39_f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT_f0699a95fc39bed9.xlsm`
  * **关联本地历史归档路径**：[f0699a95...xlsm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f0699a95fc39bed9/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.xlsm)；[f0699a95...zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip)
