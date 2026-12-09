# [sample] APT 2021-04 拉美 Machete 军政密电编号诱饵 02-RAD-2572.doc（AutoOpen + WScript.Shell 实样）

* **攻击类型**：APT 定向鱼叉攻击（恶意 Word OLE2 宏文档 `AutoOpen` + `WScript.Shell` 间谍套件投递）
* **活跃时间与地区**：2021-04-16 首次捕获 · 专注渗透委内瑞拉、哥伦比亚、厄瓜多尔等拉美军队与情报机构的西语 APT 组织定向投递（原文未披露具体发案数或感染量）
* **涉事软件与样本**：伪装诱饵文档 `02-RAD-2572.doc`（OLE2 复合文档，`594,944` 字节，魔数 `d0cf11e0`）；威胁组织 `Machete`（`APT-C-43`），家族标签 `Machete-LATAM-MilitaryDoc`；执行组件 `WINWORD.EXE`、`VBA7.1\VBE7.DLL`、`WScript.Shell`；SHA-256 `813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b`；本地样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-LATAM-MilitaryDoc_813c8b8b43be_813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip` 与 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-LATAM-MilitaryDoc_813c8b8b43be5a92.doc`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：拉美军政无线电密电编号鱼叉投递

* **行为序列与强迫交互**：
  1. 攻击者以拉美军队无线电密电/公文收发号命名规则制作诱饵 Word 文档 `02-RAD-2572.doc`（`RAD` 为拉美军方内部无线电密电编码缩写），冒充军方内部机密公文向委内瑞拉、哥伦比亚、厄瓜多尔等拉美军政与情报人员投递。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"02-RAD-2572.doc"`（`RAD` 为拉美军队无线电密电/公文收发号缩写）

#### 阶段 2：诱导军政人员启用文档宏

* **行为序列与强迫交互**：
  1. 目标人员使用 Microsoft Word 打开 `02-RAD-2572.doc` 后，受军事公文编号伪装诱导点击“启用宏（Enable Content）”。
  2. 文档触发 `ThisDocument` 模块内嵌的 `AutoOpen` / `Auto_Open` 自动宏入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段文档正文及宏诱骗提示的具体西语原文。

#### 阶段 3：`WScript.Shell` 派生落地间谍载荷

* **行为序列与强迫交互**：
  1. `AutoOpen` 宏借助 `VBA7.1\VBE7.DLL` 运行时实例化 `WScript.Shell`（`WshShell`）对象执行系统命令行。
  2. 通过脚本与进程派生将 Python 编写的 `Machete` 间谍套件释放至目标主机并建立持久化驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：长期窃取 GIS 军事地图与涉密公文

* **行为序列与强迫交互**：
  1. 驻留后的 `Machete` Python 间谍套件在后台定时扫描并收集目标主机中的 GIS 军事地图文件、涉密公文与系统账号凭据，持续外传至攻击者控制端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OLE2 复合文档与 VBA 符号取证**：样本为 `594,944` 字节的 OLE2 复合文档（文件头魔数 `d0cf11e0a1b11ae1`），静态字符串与流索引实测命中以下关键 VBA/COM 标识：
  * **VBA 引擎引用**：`C:\PROGRA~1\COMMON~1\MICROS~1\VBA\VBA7.1\VBE7.DLL`、`_VBA_PROJECT`
  * **自启动宏与模块符号**：`Project.ThisDocument.AutoOpen`、`Project.ThisDocument.Auto_Open`、`Project.ThisDocument.HeaderFooterObject`、`Project.ThisDocument.oe`
  * **系统执行调用**：`WScript.Shell`、`WshShell`、`_B_var_WshShell`
* **静态分析边界说明**：样本未嵌入明文外链 URL，完整 VBA 宏源代码需解压 OLE2 `_VBA_PROJECT` 压缩流后方可提取，但现有明文符号已明确证实 `AutoOpen` 自动触发与 `WScript.Shell` 进程调用链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 MalwareBazaar 捕获实样与本地静态取证整理）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b/`
  * 完整 SHA-256：`813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Machete-LATAM-MilitaryDoc_813c8b8b43be_813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Machete-LATAM-MilitaryDoc_813c8b8b43be5a92.doc`
  * 语料库离线归档路径：[813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/813c8b8b43be5a92/813c8b8b43be5a928a5cd841bea08d7d5453ab8a1196e3c81abd7a144027247b.doc)
