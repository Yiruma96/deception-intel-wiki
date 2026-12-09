# [sample] 拉美 Machete（APT-C-43）2021-04 军事电文诱饵 02-RDGMA-0538.doc（OLE2 Word 宏调用 WScript.Shell 实样）

* **攻击类型**：APT 定向鱼叉攻击 · 伪装军用无线电报公文的 OLE2 Word 恶意宏投递（诱点启用宏触发 `AutoOpen` + `WScript.Shell` 植入间谍套件）
* **活跃时间与地区**：2021-04-16（首次捕获/归档） · 拉丁美洲西班牙语区域（归属拉美西班牙语国家级间谍组织 Machete / APT-C-43 / El Machete，定向渗透拉美军方与军政机构） · 原文未披露具体发案数、感染量或受害机构名单
* **涉事软件与样本**：伪装军事电文文档 `02-RDGMA-0538.doc`（OLE2 Word 格式，`610,816` 字节 / `611 KB`） · 威胁组织/家族标签 `Machete`（`Machete-MilitaryMacro-DOC` / `APT-C-43` / `El Machete`） · 宏执行组件 `AutoOpen`、`WScript.Shell`、Python/PyInstaller 间谍套件 · 关联事件 `[[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]]` · SHA-256：`a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-MilitaryMacro-DOC_a140a4e60c69_a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-MilitaryMacro-DOC_a140a4e60c699dcf.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒标准军用无线电报文编号定向投递

* **行为序列与强迫交互**：
  1. 拉美国家级间谍组织 `Machete`（APT-C-43）利用目标军政人员每日签收标准编号军事公文的工作习惯，构造传统 OLE2 Word 诱饵文档 `02-RDGMA-0538.doc`（611 KB）。
  2. 文件名严格遵循 `02-R*-<4位编号>.doc` 军用无线电报文命名体系（与同组织另案样本 `02-RAD-2572.doc` 一致），定向投递给拉美军方人员以降低审阅戒心。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"02-RDGMA-0538.doc"`（遵循 `02-R*-<4位编号>.doc` 军用无线电报文标准编号体系）

#### 阶段 2：诱导打开文档并点击启用宏

* **行为序列与强迫交互**：
  1. 受害者在 Microsoft Word 中打开 `02-RDGMA-0538.doc`。
  2. 文档依赖标准军事公文外衣诱导目标人员点击“启用宏”，以允许自动运行宏 `AutoOpen` 执行后续指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 利用目标军政人员每日签收标准编号军事公文的工作习惯，诱骗其在打开文档后点击“启用宏”。

#### 阶段 3：`AutoOpen` 宏调用 `WScript.Shell` 落地间谍模块

* **行为序列与强迫交互**：
  1. 启用宏后，OLE2 宏流中的 `AutoOpen` 入口调用 `Set WshShell = CreateObject("WScript.Shell")` 获取系统脚本执行对象。
  2. 通过 `WScript.Shell` 派生系统命令或脚本进程，在后台静默释放并运行 `Machete` Python/PyInstaller 间谍套件。（注：静态字节验证该样本不包含 UI 密码输入框，其完整 VBA 工程源码与落地回连地址需结合 VBA 流解压或动态运行进一步还原。）
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：定时窃取军用机密文档、剪贴板与 GPS 定位

* **行为序列与强迫交互**：
  1. `Machete` 间谍模块在受感染军政终端建立持久化驻留。
  2. 间谍套件定时打包收集敏感军用文档、剪贴板数据以及设备 GPS 定位信息，回传至攻击者基础设施。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 宏流字节取证（实样 `a140a4e6...doc`，`610,816` 字节）**：
  * **容器与魔数**：标准 OLE2 复合文档结构，头部魔数为 `d0cf11e0a1b11ae1`。
  * **宏入口与 Shell 执行链字符串**：从 OLE2 宏流提取到以下关键调用标识：
    ```vbscript
    AutoOpen
    Set WshShell = CreateObject("WScript.Shell")
    ```
  * **静态边界与误报排除说明**：样本可读字符串中仅包含标准 OpenXML 命名空间 `hxxp://schemas[.]openxmlformats[.]org/drawingml/2006/main`（非恶意 C2 地址），无独立密码输入框控件；宏代码本体以压缩 VBA 工程存储于 OLE2 流内。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于原样本归档记录及本地实样静态取证整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · 完整 SHA-256：`a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-MilitaryMacro-DOC_a140a4e60c69_a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-MilitaryMacro-DOC_a140a4e60c699dcf.doc`
  * 语料库离线归档路径：[a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc)、[a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip)
