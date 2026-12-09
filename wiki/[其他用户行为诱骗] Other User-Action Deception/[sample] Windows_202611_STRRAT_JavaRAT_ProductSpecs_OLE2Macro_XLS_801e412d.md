# [sample] Windows_202611_STRRAT_JavaRAT_ProductSpecs_OLE2Macro_XLS_801e412d（2026-11-18 产品规格书宏表格 Product_specifications.xls：OLE2 单元格内嵌载荷与 java -jar 启动实样）

* **攻击类型**：其他用户行为诱骗 · 传统 OLE2 `.xls` 商务文档诱骗启用宏与本地释放 Java 远控（Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-11-18 首次捕获（MalwareBazaar 归档，标签 `STRRAT, xls`；内嵌 XMP 元数据创建时间为 `2026-11-05T15:28:51.697`，作者标记 `Admin`） · 面向企业商务与采购办公终端；具体受害地区、感染规模与涉案金额未披露
* **涉事软件与样本**：原始交付文件名 `Product_specifications.xls`（传统 OLE2 复合二进制工作簿，魔数 `0xd0cf11e0`，体积 `121,856` 字节） · 恶意家族标注 `STRRAT` / `STRRAT-OLE2-XLS` · 本地释放载荷与执行链：`%appdata%\DSSeksWAIz.jar`（通过 `java -jar` 启动） · 样本 SHA-256：`801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642`（加密归档 ZIP SHA-256：`4c98bae721887a078669c2d1bd41d8dfa9b2b1e1bdbd06b33988675973e8df35`，体积 `38,723` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/STRRAT-OLE2-XLS_801e412d7dfe_801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/STRRAT-OLE2-XLS_801e412d7dfefef9.xls`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：产品规格书 OLE2 工作簿投递与图像诱饵掩护

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者伪造 B2B 产品规格书文档 `Product_specifications.xls`（`121,856` 字节），采用传统 OLE2 二进制格式（`Workbook` + `_VBA_PROJECT_CUR`）投递至企业商务或采购人员。
  2. 工作簿内包含 `Sheet1`、`Sheet2` 及内嵌图片对象 `Picture 2`（含 Adobe XMP 元数据，时间 `2026-11-05`），诱导收件人在 Excel 中解除受保护视图并点击“启用宏 / 启用内容”；文件内未包含密码输入框或网页表单控件。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名伪装（源自原档案记录）】**
> * `"Product_specifications.xls"`（英语：“产品规格书.xls”）

#### 阶段 2：`Workbook_Open` 从工作表单元格解码并落地 `.jar` 载荷

* **行为序列与强迫交互**：
  1. 用户启用宏后，`ThisWorkbook` 内的 `Workbook_Open` 自动事件读取工作表 `Worksheets`/`Cells` 单元格中预置的大段编码字符（实测二进制流中存在与标识串 `kmNvfILFFK` 相邻的大容量 Base64 编码数据块及目标名 `DSSeksWAIz.jar`）。
  2. 宏代码借助 XML DOM 接口（`CreateElement`、`DataType`、`NodeTypedValue`）完成编码还原，再调用 `ADODB.Stream`（`WriteText` / `SaveToFile`）并结合 `expandenvironmentstrings` 将字节流写入 `%appdata%\DSSeksWAIz.jar`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`wscript.shell` 派生 `java -jar` 启动 `STRRAT`

* **行为序列与强迫交互**：
  1. 载荷落盘后，宏调用 `wscript.shell` 执行 `java -jar "%appdata%\DSSeksWAIz.jar"` 拉起 Java 远控主体（全程依赖文档内嵌载荷自释放，实样流中未见外网下载 URL）。
  2. 依据原档案与 MalwareBazaar 情报归属，`STRRAT` 会在终端窃取浏览器与 Outlook 邮件凭据、记录键盘输入并建立远程控制通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 流与 VBA 符号脱敏摘要（提取自本地实样 `801e412d...xls`，121,856 字节）**：
  * 该样本在传统 BIFF8/OLE2 结构中直接内嵌载荷文本块，规避对外部下载 URL 的网络网关拦截（以下仅展示非可执行结构摘要）：

```text
Container   : OLE2 Compound Document (Magic D0 CF 11 E0 A1 B1 1A E1)
XMP Meta    : CreateDate 2026-11-05T15:28:51.697 | Creator Admin
Embedded UI : Picture 2 (JPEG) | Sheets: ThisWorkbook, Sheet1, Sheet2
Macro APIs  : Workbook_Open -> Worksheets/Cells -> CreateElement/NodeTypedValue -> ADODB.Stream.SaveToFile
Drop & Exec : %appdata%\DSSeksWAIz.jar -> wscript.shell.Run("java -jar ...")
```

* **对抗架构与防御缓解**：
  * **架构原理（执行 / 防御规避）**：利用旧版 `.xls` 二进制容器封装与文档内嵌编码数据自释放模式，使文档打开前无外连 URL IOC 暴露，并借助合法 `java`/`javaw` 运行时承载恶意逻辑。
  * **防御缓解措施**：在邮件与办公边界限制来自外部不可信源的带宏 `.xls` 文档；对 Excel 进程（`EXCEL.EXE`）向 `%AppData%` 写入 `.jar` 并经 `wscript.shell` 派生 `java.exe`/`javaw.exe` 的行为链实施阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642/](https://bazaar.abuse.ch/sample/801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642/)
  * **完整 SHA-256**：`801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642`（`121,856` 字节；加密归档 ZIP SHA-256：`4c98bae721887a078669c2d1bd41d8dfa9b2b1e1bdbd06b33988675973e8df35`，体积 `38,723` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/STRRAT-OLE2-XLS_801e412d7dfe_801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/STRRAT-OLE2-XLS_801e412d7dfefef9.xls`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\801e412d7dfefef9\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.xls`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\801e412d7dfefef9\801e412d7dfefef917ea24d5ceb14e09bc23d5adb98105b1bdf7fb33be5a9642.zip`
