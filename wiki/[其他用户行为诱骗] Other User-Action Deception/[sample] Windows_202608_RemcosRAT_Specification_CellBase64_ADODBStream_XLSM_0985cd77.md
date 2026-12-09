# [sample] RemcosRAT 工业规格书宏表格样本（specification.xlsm · 深度隐藏表单元格 Base64 与 ADODB.Stream 释放 .js · 0985cd77）

* **攻击类型**：其他用户行为诱骗（恶意 Office 宏工作簿诱导启用内容与隐藏工作表藏码释放脚本 / Malicious XLSM Macro + Hidden-Cell Dropper） · 伪装成工业产品规格书 `specification.xlsm`，在可见工作表展示箭头横幅诱导点击“启用内容”，同时将目标脚本名及 600 段编码负载隔离藏匿于 `veryHidden` 工作表单元格中以逃避纯 VBA 源码字符串扫描，宏触发后通过 `ADODB.Stream` 解码落地 `.js` 并调用 `wscript.exe` 执行
* **活跃时间与地区**：2026-08-04 首次捕获（MalwareBazaar 归档；OOXML 元数据创建时间为 `2026-08-03`） · 面向企业工程与办公终端；原始档案未披露具体受害地区、发案量或涉案金额
* **涉事软件与样本**：
  * **诱饵宏工作簿**：`specification.xlsm`（`71,737` 字节，OOXML 压缩包含 12 个条目，元数据作者 `Administrator`）
  * **恶意家族与归属标签**：`RemcosRAT` / `RemcosRAT-CellMacro-XLSM`
  * **工作表藏码与落地脚本名**：可见表 `Document` + 深度隐藏表 `Data`（`state="veryHidden"`），内含目标文件名 `zqtONemQsM.js`（释放至 `%appdata%\zqtONemQsM.js`）
  * **SHA-256**：`0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-CellMacro-XLSM_0985cd773b33_0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-CellMacro-XLSM_0985cd773b337392.xlsm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工业规格书宏表格投递与隐藏工作表布局

* **行为序列与强迫交互**：
  1. 攻击者以产品技术文档为由发送 `specification.xlsm`（71,737 字节），诱使业务或技术人员在 Excel 中打开查验。
  2. 工作簿实际包含两个工作表：默认展示给用户的 `Document` 表，以及属性设为 `state="veryHidden"` 的 `Data` 表（用户在 Excel 常规右键取消隐藏菜单中无法直接看到该表）。
* **真实诱骗原话 / 界面文案**：原文未披露前置邮件诱骗话术。

#### 阶段 2：表内横幅诱导点击“启用内容”

* **行为序列与强迫交互**：
  1. 打开文件后，可见工作表 `Document` 首行以居中横幅样式展示英文诱导提示，要求用户点击顶部工具栏的 `[ Enable Content ]` 按钮才能继续查看完整规格书内容。
  2. 与此同时，真正的恶意负载并未写入 VBA 源码，而是拆分为 600 段编码字符串存放在 `Data` 表的 `A1:C601` 区域及 `xl/sharedStrings.xml` 中，规避仅扫描 `vbaProject.bin` 字面量特征的静态工具。
* **真实诱骗原话 / 界面文案**：

> **【可见工作表首行诱导文案（提取自 `xl/sharedStrings.xml`）】**
> * `"▲   Click  [ Enable Content ]  to continue   ▲"`（英语，意为：“▲ 点击 [启用内容] 以继续 ▲”）

#### 阶段 3：`Workbook_Open` 读取单元格并经 `ADODB.Stream` 写盘释放 `.js`

* **行为序列与强迫交互**：
  1. 用户点击启用宏后，`Workbook_Open` 自动事件读取隐藏工作表 `Data` 内的分段字符并拼接还原。
  2. 宏代码调用 `MSXML2.DOMDocument` 与 `ADODB.Stream` 对象完成编码数据解码，并按单元格预置名称将脚本写入 `%appdata%\zqtONemQsM.js`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：派生 `wscript.exe` 执行落地脚本并植入 `RemcosRAT`

* **行为序列与强迫交互**：
  1. 写盘完成后，宏通过 `WScript.Shell` 调用系统宿主进程 `wscript.exe`（`C:\Windows\Sysnative\` 路径适配）运行 `%appdata%\zqtONemQsM.js`。
  2. 依据原档案及 MalwareBazaar 情报归类，该中间脚本随后拉起并部署 `RemcosRAT` 远控木马以实施长期控制与信息窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 结构分离与宏工程特征（核验自实样 `0985cd77...xlsm`，71,737 字节）**：
  * **跨文件隔离藏码**：`xl/workbook.xml` 声明 `Document` 与 `Data`（`state="veryHidden"`）双表结构；`xl/sharedStrings.xml`（129,729 字节，共 603 条去重字符串）保存前端诱语、目标文件名 `zqtONemQsM.js` 及 600 段长编码块。
  * **VBA 机制摘要**：`xl/vbaProject.bin`（20,992 字节）含 `Workbook_Open`、`DOMDocument`、`ADODB.Stream`、`%appdata%` 与 `wscript.exe` 等关键对象引用，体现“宏表分离存储 + COM 流写盘 + 系统脚本宿主派生”的对抗模式（属于宏启用诱导与脚本载荷释放两类行为）。
* **端侧防御与检测要点**：
  * 静态检测需联合解析工作簿 `veryHidden` 工作表、`sharedStrings.xml` 高熵分片与 `vbaProject.bin` 中的流写盘/脚本执行接口。
  * 终端行为监控应对 `EXCEL.EXE` 向 `%AppData%` 写入 `.js` 脚本并派生 `wscript.exe` 子进程的链路直接阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `RemcosRAT-CellMacro-XLSM_0985cd773b337392.xlsm` 静态解析核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de/](https://bazaar.abuse.ch/sample/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de/)
  * **SHA-256**：`0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/RemcosRAT-CellMacro-XLSM_0985cd773b33_0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/RemcosRAT-CellMacro-XLSM_0985cd773b337392.xlsm`
