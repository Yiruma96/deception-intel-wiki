# [sample] APT 2023-12 俄 FSB Turla 伪装 .docx 的 OLE2 宏文档（AutoOpen + WScript.Shell/WSy.Shell 实样）

* **攻击类型**：APT 鱼叉邮件文档投递 · 扩展名与文件头错配伪装（OLE2 复合文档伪装 `.docx`）+ VBA7 自动执行宏
* **活跃时间与地区**：2023-12-17 首次捕获 · 欧洲外交与军工目标 · 单包实样大小 `217,088` 字节
* **涉事软件与样本**：
  * 原始样本文件名：`2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx`（`217,088` 字节，实为 OLE2 格式 `Word.Document.8`）
  * 威胁组织 / 恶意家族：`Turla`（关联情报标签 `KopiLuwak`, `msoffice`, `vba`） / `Turla-FSB-OLE2Macro`
  * 样本内部关联痕迹：`Project.Module1.AutoOpen`、`Project.Module1.AutoClose`、`WScript.Shell`、`WSy.Shell`、`Scripting.FileSystemObject`、`vbscript.regexp`、`C:\Users\John\Pictures\picture1.jpg`、`C:\Users\John\AppData\Local\Temp\picture1.jpg`
  * 样本 SHA-256：`2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla-FSB-OLE2Macro_2299ff9c7e59_2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla-FSB-OLE2Macro_2299ff9c7e599533.docx`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无宏扩展名伪装投递

* **行为序列与强迫交互**：
  1. 俄罗斯关联威胁组织 `Turla` 面向欧洲外交与军工机构投递武器化 Office 诱饵文档。
  2. 攻击者刻意将实际为传统 OLE2 复合文档的文件重命名为现代无宏 OOXML 扩展名 `.docx`，借此降低收件人以及基于扩展名白名单过滤的邮件网关警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体邮件诱饵正文与对话话术。

#### 阶段 2：格式回退解析与启用宏交互诱导

* **行为序列与强迫交互**：
  1. 受害者双击打开该 `.docx` 文件后，Microsoft Word 根据文件头魔数（`D0 CF 11 E0 A1 B1 1A E1`）自动跳过 OOXML ZIP 解析流程，回退至传统 `Word.Document.8`（Word 97–2003 OLE2 复合文档）引擎加载文件。
  2. 文档内嵌 VBA7 宏工程触发 Word 安全栏提示，诱导受害者点击「启用内容（Enable Content）」以查看完整文档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段文档正文内是否包含额外文字型启用宏诱导语。

#### 阶段 3：AutoOpen 触发与混淆 COM 对象调用

* **行为序列与强迫交互**：
  1. 受害者一旦授权启用宏，文档内 `Project.Module1.AutoOpen` 入口函数（同时包含 `AutoClose` 备用触发入口）自动执行，通过 `VBE7.DLL` 引擎加载运行恶意 VBA 代码。
  2. 宏代码调用 `Scripting.FileSystemObject` 与 `vbscript.regexp` 处理文件及路径（实样中可见 `C:\Users\John\Pictures\picture1.jpg` 与 `%TEMP%\picture1.jpg` 路径痕迹），并调用 `WScript.Shell`（同时伴随混淆变体字符串 `WSy.Shell`）以派生系统脚本或命令执行环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：后门部署与持久化驻留

* **行为序列与强迫交互**：
  1. 经由 `WINWORD.EXE` 派生的脚本/命令行通道在受控终端上进一步部署 `Turla` 后门套件（关联情报标签 `KopiLuwak`）。
  2. 建立长期隐蔽控制与敏感外交、军工文档窃密通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

1. **扩展名与底层魔数错配特征**：
   * 样本对外宣称扩展名为 `.docx`（标准 `.docx` 应为 `50 4B 03 04` ZIP 归档头），但本地二进制实测大小为 `217,088` 字节，文件头十六进制魔数为 `d0cf11e0 a1b11ae1 00000000 00000000`，内部流明确标识 `Microsoft Word 97-2003 Document` / `Word.Document.8`。
2. **VBA7 宏入口与 COM 组件引用特征**：
   * OLE2 二进制流中可直接检索到 VBA 工程引用、自动执行入口名及混淆/常规 COM 对象名，唯一提取出的 URL 为文档格式固有的 OOXML 命名空间 `http://schemas.openxmlformats.org/drawingml/2006/main`，不构成外部 C2 指标：
```text
Container Type : OLE2 Compound Document (D0 CF 11 E0 A1 B1 1A E1) named *.docx
Doc Class      : Word.Document.8 / Microsoft Word 97-2003 Document
VBA Runtime    : *\G{000204EF-0000-0000-C000-000000000046}#4.1#9#C:\PROGRA~1\COMMON~1\MICROS~1\VBA\VBA7\VBE7.DLL
Macro Entries  : Project.Module1.AutoOpen / Project.Module1.AutoClose
COM References : WScript.Shell / WSy.Shell / Scripting.FileSystemObject / vbscript.regexp
Path Artifacts : C:\Users\John\Pictures\picture1.jpg -> C:\Users\John\AppData\Local\Temp\picture1.jpg
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页全文（本档案基于既有样本分析归档及本地实样静态逆向核验整理）
* **真实下载样本**：
  * MalwareBazaar 样本记录：[2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6](https://bazaar.abuse.ch/sample/2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6/)
  * 完整 SHA-256：`2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla-FSB-OLE2Macro_2299ff9c7e59_2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla-FSB-OLE2Macro_2299ff9c7e599533.docx`
