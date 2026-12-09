# [sample] APT 2024-06 南亚 DoNot（APT-C-35）孟加拉空军卫星通信诱饵 PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc 实样

* **攻击类型**：APT 鱼叉邮件投递 · 防务采购会议主题诱饵 + Office OLE2 复合文档 VBA7 自动执行宏
* **活跃时间与地区**：2024-06-24 首次捕获 · 南亚（针对孟加拉国空军与防务外交机构） · 单包实样大小 `1,866,752` 字节（约 1.8 MB）
* **涉事软件与样本**：
  * 原始样本文件名：`PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（`1,866,752` 字节，OLE2 复合文档 `Word.Document.8`）
  * 威胁组织 / 恶意家族：`DoNot Team`（又名 `APT-C-35` / `Origami Elephant`） / `DoNot-APTC35-MilitaryDoc`（关联定制间谍框架 `YTY` / `EHDevel`）
  * 宏与组件引用：`VBE7.DLL`、`Project.ThisDocument.Document_Open`、`AutoOpen`、`Workbook_Open`、`ThisWorkbook`、`MSXML2.DomDocument`、`USERPROFILE`
  * 样本 SHA-256：`a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DoNot-APTC35-MilitaryDoc_a70af59cce28_a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DoNot-APTC35-MilitaryDoc_a70af59cce280f3b.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：防务采购会议主题鱼叉投递

* **行为序列与强迫交互**：
  1. 南亚军政定向间谍组织 `DoNot Team`（`APT-C-35`）围绕特定国防机构的内部采购术语，高度精准地仿冒**孟加拉国空军（BAF）2024–25 年度 VSAT 卫星通信终端采购前会议（PRE-PCM）**工作文件。
  2. 攻击者向孟加拉空军及周边防务、外交采购部门人员发送鱼叉邮件，附件命名为高度专业化的军事简写文件名 `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（1,866,752 字节），利用业务高度贴合的会议纪要/技术审查预期促使收件人打开文档。
* **真实诱骗原话 / 界面文案**：

> **【防务采购主题附件文件名诱饵】**
> * `PRE-PCM DMD VSAT 2024-25 OF BAF Sta SNR.doc`（面向孟加拉国空军 `BAF` 2024–25 年度 `VSAT` 卫星通信设备采购前会议主题命名）

#### 阶段 2：文档打开与启用宏诱导

* **行为序列与强迫交互**：
  1. 收件人在终端使用 Microsoft Word 打开该 `.doc` 文件（底层为传统 OLE2 复合文档格式 `Word.Document.8`）。
  2. 文档内嵌 VBA7 宏工程触发 Word「受保护视图 / 安全警告」栏提示，诱导军政业务人员点击「启用内容（Enable Content）」以加载完整会议文档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段文档正文内是否包含额外诱导启用宏的文字提示。

#### 阶段 3：自动执行宏入口触发与环境探测

* **行为序列与强迫交互**：
  1. 一旦宏内容被启用，文档内的 `Project.ThisDocument.Document_Open` 与 `AutoOpen` 入口自动执行（同时嵌入 `Workbook_Open` / `ThisWorkbook` 等跨组件入口标识及 `GREFDFUYSFDUFUSYFU`、`TRTRTURYERYFGDYCGUFNKSDHIUFDSFUVGUYGFDYGBDFHBUSGCUBCSDGFUDGF`、`OOOOOOOOOOOO` 等混淆模块名）。
  2. 宏代码通过 `VBE7.DLL` 运行时调用 `MSXML2.DomDocument` 与 `USERPROFILE` 环境变量，结合大量随机填充字符块干扰静态分析并定位当前用户配置目录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：定制间谍模块释放与长期涉密窃取

* **行为序列与强迫交互**：
  1. `WINWORD.EXE` 通过自动执行的宏链向终端释放 `DoNot` 组织定制间谍组件（如 `YTY` / `EHDevel` 框架模块）或建立持久化计划任务。
  2. 攻击者借此长期潜伏于南亚防务与外交部门主机，持续回传涉密军事采购文档与账户凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

1. **OLE2 容器体积与干扰填充特征**：
   * 实样准确大小为 `1,866,752` 字节（约 1.8 MB，而非早期记录误写的 186 MB），文件头魔数为 `d0cf11e0 a1b11ae1 00000000 00000000`（OLE2 复合文档）。
   * 文档内部包含大量重复的长串无意义 ASCII 字符填充（如 `&&(#$&@#...` 与 `SJDAJKDFHDFGFHJGFUYDFJ...`）以及 `Google Inc. 201`、`Times New Roman` 等常规格式字段；二进制中提取出的 `http://schemas.openxmlformats.org/drawingml/2006/main` 属于文档主题 XML 固有命名空间，并非外部 C2 地址。
2. **VBA7 宏工程与混淆模块命名特征**：
   * 静态字符串流可直接定位多个自动执行宏入口与混淆模块标识：
```text
Container Type : OLE2 Compound Document (D0 CF 11 E0 A1 B1 1A E1), Size: 1,866,752 B
Doc Class      : Word.Document.8 / Microsoft Word 97-2003 Document
VBA Runtime    : *\G{000204EF-0000-0000-C000-000000000046}#4.1#9#C:\PROGRA~2\COMMON~1\MICROS~1\VBA\VBA7\VBE7.DLL
Macro Entries  : Project.ThisDocument.Document_Open / AutoOpen / Workbook_Open
Obf Modules    : Project.Module1.GREFDFUYSFDUFUSYFU
                 Project.Module3.TRTRTURYERYFGDYCGUFNKSDHIUFDSFUVGUYGFDYGBDFHBUSGCUBCSDGFUDGF
                 Project.Module5.OOOOOOOOOOOO
COM / Env Refs : MSXML2.DomDocument / USERPROFILE / ActiveWorkbook / ThisWorkbook
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页全文（本档案基于既有样本分析归档及本地实样静态逆向核验整理）
* **真实下载样本**：
  * MalwareBazaar 样本记录：[a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0](https://bazaar.abuse.ch/sample/a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0/)
  * 完整 SHA-256：`a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DoNot-APTC35-MilitaryDoc_a70af59cce28_a70af59cce280f3b58f4c3cd24b1a2c75a4ea857e0a52c6576a6fc9ab6b3a5c0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DoNot-APTC35-MilitaryDoc_a70af59cce280f3b.doc`
