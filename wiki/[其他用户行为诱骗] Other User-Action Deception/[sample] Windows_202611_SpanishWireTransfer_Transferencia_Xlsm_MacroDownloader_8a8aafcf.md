# [sample] Windows_202611_SpanishWireTransfer_Transferencia_Xlsm_MacroDownloader_8a8aafcf（2026-11-24 西语/双语 SWIFT 电汇发票诱饵 Transferencia.xlsm：伪清晰提示与替换加密宏下载实样）

* **攻击类型**：其他用户行为诱骗 · 银行电汇/发票主题 OOXML 宏表格诱骗启用内容与替换加密 VBA 下载器（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-24 首次捕获（MalwareBazaar 归档，标签 `xlsm`；OOXML 修改时间戳 `2026-11-23T13:43:50Z`，创建于 `2016-01-13` 模板，作者/修改者元数据 `Atuts` / `oplup`） · 面向拉美、伊比利亚及英语区企业财务人员（表格内置西语 SWIFT 提示与英语 INVOICE 提示两套工作表）；具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `Transferencia.xlsm`（OOXML 启用宏工作簿，`24` 个内部条目，体积 `285,980` 字节） · 恶意家族标注 `SpanishTransfer-Xlsm-Downloader` · 内嵌组件：`xl/vbaProject.bin`（`23,552` 字节，含 `ThisWorkbook` 字符替换解码函数与 `Module1`）、双语工作表 `Sheet1`/`Sheet2`（含 4 张内嵌图片 `image1.png`–`image4.png`） · 样本 SHA-256：`8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be`（加密归档 ZIP SHA-256：`b76046be3617b5e1ebe48c5b11a1346781358c1ad630610f20893f721f3e3944`，体积 `258,615` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SpanishTransfer-Xlsm-Downloader_8a8aafcfe245_8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SpanishTransfer-Xlsm-Downloader_8a8aafcfe245ff95.xlsm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西语银行电汇回单 `.xlsm` 投递与双语表内伪保密诱饵

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者冒充银行电汇通知向企业财务人员投递 `Transferencia.xlsm`（`285,980` 字节）。
  2. 核验 `xl/sharedStrings.xml` 与工作表 XML 发现，文档在默认激活的 `Sheet1`（西语 SWIFT 转账场景）与备选 `Sheet2`（英语发票场景）中同时嵌入保密警告与模糊图片占位（`drawing1.xml`/`drawing2.xml` 关联 4 张图片），以“需要清除模糊以查看或打印清晰票据”的心理迫使受害者点击顶部工具栏启用宏；表内不含假密码框或登录控件。
* **真实诱骗原话 / 界面文案**：

> **【默认工作表 `Sheet1` 西语电汇警示与启用宏诱饵（提取自本地实样 `xl/sharedStrings.xml`）】**
> * `"Nota: Se recomienda que dicha información de Swift no se comparta ni divulgue a terceros."`（西班牙语：“注：建议不要将该 SWIFT 信息共享或泄露给任何第三方。”）
> * `"Para ver el documento con claridad, haga clic en Opciones > Habilitar contenido."`（西班牙语：“为了清晰查看文档，请点击 选项 > 启用内容。”）
>
> **【工作表 `Sheet2` 英语发票警示与启用宏诱饵（提取自本地实样 `xl/sharedStrings.xml`）】**
> * `"INVOICE"`（英语：“发票”）
> * `"Note: The above Invoice is hereby not advisable to be shared or expose to any third party"`（英语：“注：不建议将上述发票共享或暴露给任何第三方。”）
> * `"Kindly click on Options>> Enable content to view clear document before printing."`（英语：“请在打印前点击 选项>> 启用内容 以清晰查看文档。”）

#### 阶段 2：用户点击启用内容触发 `Workbook_Open` 字符替换解码

* **行为序列与强迫交互**：
  1. 财务人员点击 `Options > Enable content`（`Opciones > Habilitar contenido`）解除宏限制后，`Workbook_Open` 自动启动执行。
  2. `ThisWorkbook` 中定义自定义字符替换解密函数 `zCuSwbK...`，利用两套乱序扩展 ASCII 字符映射表在运行时逐字符还原 `Module1` 中存储的载荷地址与系统路径字符串，以此躲避静态 URL 提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`microsoft.xmlhttp` 拉取载荷并经 `ADODB.Stream` 写盘执行

* **行为序列与强迫交互**：
  1. 解码后，宏代码调用 `microsoft.xmlhttp` 发起 HTTP `GET` 请求，校验响应状态码 `Status = 200` 并读取二进制 `responseBody`。
  2. 随后通过 `adodb.stream`（`Write` / `SaveToFile`）将远程载荷写入用户 `Temp` / `Templates` 相关目录，并联动 `WScript.Shell`（含随机前后缀包裹词 `UjWshShellio`/`RWshShellUi` 混淆）或 `Shell.Application` 执行下载体（具体远端二阶段 URL 在宏 P-code 中经自定义替换表加密，静态流仅可见 `hxxp://www[.]b...` 混淆片段）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 双语诱饵与 `vbaProject.bin` 解码结构（提取自本地实样 `8a8aafcf...xlsm`，285,980 字节）**：
  * 工作簿保留旧版 Excel 2010 元数据（`AppVersion 14.0300`，`Company: Hewlett-Packard`），核心特征如下（仅展示去活后的非可执行结构摘要）：

```text
OOXML Container : 24 entries | Sheets: Sheet1 (tabSelected=1), Sheet2, Sheet3
Shared Strings  : 5 entries (西语 SWIFT 保密+启用内容提示 / 英语 INVOICE 保密+启用内容提示)
Media Lures     : drawing1.xml (image1.png, image2.png) | drawing2.xml (image3.jpeg, image4.png)
ThisWorkbook    : 自定义双表字符替换解密函数 zCuSwbK...(输入串)
Module1         : Workbook_Open -> microsoft.xmlhttp (GET/200) -> adodb.stream.SaveToFile -> WScript.Shell / Shell.Application
Obfuscation     : 乱序字符映射表加密 URL 与 COM 名称随机前后缀包裹 (UjWshShellio / RWshShellUi)
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：通过跨语种双工作表（西语电汇 + 英语发票）结合高紧迫感“防泄露+清晰查看”引导话术诱导人为解除办公宏保护，并在 VBA 内使用自定义单表替换密码隐藏远端 C2。
  * **防御缓解措施**：办公安全网关应对来自互联网区域的 `.xlsm` 保持 Mark-of-the-Web 宏阻断策略，对内含“Enable content / Habilitar contenido”图像文本结合 `vbaProject.bin` 中 `xmlhttp` + `adodb.stream` 组合的文档提高风险权重，并拦截 `EXCEL.EXE` 发起外部 HTTP 请求后写盘执行的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be/](https://bazaar.abuse.ch/sample/8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be/)
  * **完整 SHA-256**：`8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be`（`285,980` 字节；加密归档 ZIP SHA-256：`b76046be3617b5e1ebe48c5b11a1346781358c1ad630610f20893f721f3e3944`，体积 `258,615` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/SpanishTransfer-Xlsm-Downloader_8a8aafcfe245_8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/SpanishTransfer-Xlsm-Downloader_8a8aafcfe245ff95.xlsm`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8a8aafcfe245ff95\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.xlsm`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8a8aafcfe245ff95\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip`
