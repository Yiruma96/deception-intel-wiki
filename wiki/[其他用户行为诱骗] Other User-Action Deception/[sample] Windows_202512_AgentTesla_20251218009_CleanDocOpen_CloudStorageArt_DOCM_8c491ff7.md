# [sample] AgentTesla 编号单据伪保护提示宏文档样本（20251218009.docm · 仿冒 Office 启用内容横幅与低熵明文 Document_Open 下载 Y1.ps1 · 8c491ff7）

* **攻击类型**：其他用户行为诱骗（Word 带宏文档“受保护文档”视觉社会工程学诱导 + 低熵未混淆 VBA `Document_Open` 静默外联下载 / Macro-Enabled Document Lure + Unobfuscated VBA Stager） · 以日期编号商务单据 `20251218009.docm`（`76,153` 字节）投递，文档正文仅放置一张高仿微软 Office 提示图诱导受害者依次点击顶部黄色提示条的「启用编辑」与「启用内容」；一旦放行宏执行，`ThisDocument` 内毫无混淆的 `Document_Open` 即从 `cloud-storage[.]art` 拉取 `Y1.ps1` 落盘 `C:\Temp\Y1.ps1` 并静默启动 PowerShell 执行
* **活跃时间与地区**：2025-12-18 首次捕获（MalwareBazaar 归档；`docProps/core.xml` 创建时间为 `2025-12-17T20:45:00Z`、修改时间为 `2025-12-18T09:19:00Z`，作者署名 `VICTOR`） · 面向企业办公及 Windows 桌面端用户；具体受害地区、感染规模与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **诱饵文档载体**：`20251218009.docm`（原档案记录原始文件名；`76,153` 字节 Word OOXML 带宏文档，魔数 `504B0304`，`word/vbaProject.bin` 体积 `15,872` 字节）
  * **内嵌视觉诱导图（本地 OOXML 解包实测）**：`word/media/image1.jpg`（`55,080` 字节，XML 引用名 `formatdoc.jpg`，渲染占满正文第一页）
  * **远端下载端点与本地落盘路径（已去活）**：`hxxps://cloud-storage[.]art/doc/Y1[.]ps1` -> 落盘路径 `C:\Temp\Y1.ps1`（远端 `.ps1` 二阶段载荷未包含于本地 `.docm` 归档内）
  * **恶意家族与归属标签**：`AgentTesla-CleanMacro-DOCM`（原档案与 MalwareBazaar 标签为 `AgentTesla`；注：`.docm` 本身不含二阶段 PE 字节，家族归因源自归档情报标签）
  * **SHA-256**：`8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c`
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-CleanMacro-DOCM_8c491ff716a5_8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-CleanMacro-DOCM_8c491ff716a5b1fc.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以日期流水编号 `.docm` 商务单据附件投递诱导本地打开

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者将带宏 Word 文档命名为日期流水号样式 `20251218009.docm`（`76,153` 字节，内部修改时间为 `2025-12-18` 当日），模拟财务回执、订单编号或系统导出的日常业务单据。
  2. 文档仅含 1 页正文且无任何可读文字段落，仅插入一张全幅静态图片 `formatdoc.jpg`（`word/media/image1.jpg`），迫使用户通过 Microsoft Word 桌面端打开查看内容。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文话术。

#### 阶段 2：在正文页面展示仿冒 Microsoft Office “受保护文档” 引导点击启用宏

* **行为序列与强迫交互**：
  1. 受害者在 Word 中打开文档后，正中央映入带有四色 Microsoft Office 徽标及蓝白带锁文档图标的提示页，声称「该文档受保护，无法在线预览」。
  2. 页面右侧以分步编号直接指示用户克服 Office 默认安全拦截栏：先点击上方黄色栏的「Enable Editing（启用编辑）」退出受保护视图，再点击「Enable Content（启用内容）」放行文档内置宏代码。
* **真实诱骗原话 / 界面文案**：

> **【文档正文伪造 Microsoft Office 引导启用宏界面文案（静态提取自 `word/media/image1.jpg`）】**
> * 左侧主标题：`"Microsoft® Office / This document is protected"`（英语：“Microsoft Office / 此文档受保护”）
> * 步骤 1：`"1. Open the document in Microsoft Office. Previewing online is not available for protected documents"`（英语：“1. 请在 Microsoft Office 中打开此文档。受保护文档不支持在线预览”）
> * 步骤 2：`"2. If this document was downloaded from your email, please click Enable Editing from the yellow bar above"`（英语：“2. 如果此文档是从您的电子邮件下载的，请点击上方黄色栏中的「启用编辑」”）
> * 步骤 3：`"3. Once you have enabled editing, please click Enable Content from the yellow bar above"`（英语：“3. 启用编辑后，请点击上方黄色栏中的「启用内容」”）

#### 阶段 3：触发低熵明文 `Document_Open` 宏下载 `Y1.ps1` 并静默运行 PowerShell

* **行为序列与强迫交互**：
  1. 一旦用户点击「启用内容」，`ThisDocument` 模块中的 `Document_Open()` 自动执行：函数采用标准可读变量名（`scriptUrl`、`scriptPath`、`tempDir`）及工整英文注释（`' Create temp directory if needed`、`' Download file`、`' Execute PowerShell`），完全舍弃高熵编码混淆以规避基于熵值和字符异常的静态检测。
  2. 宏依次实例化 `WScript.Shell`、`Scripting.FileSystemObject` 与 `MSXML2.XMLHTTP`，若 `C:\Temp` 不存在则新建该目录，向 `hxxps://cloud-storage[.]art/doc/Y1[.]ps1` 发起同步 HTTP `GET` 请求；状态码为 `200` 时写入 `C:\Temp\Y1.ps1`，随即以窗口隐藏模式（参数 `0`）调用 `PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File "C:\Temp\Y1.ps1"`；依据原档案归属，后续用于加载 `AgentTesla` 窃取企业邮箱、浏览器与 FTP 凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 封装与宏工程结构（实样 `8c491ff7...docm`，76,153 字节）**：
  * **元数据与诱饵图**：`docProps/core.xml` 记录创作者/最后修改者为 `VICTOR`；`word/document.xml` 仅包含引用 `word/media/image1.jpg`（`name="formatdoc.jpg"`）的单图片区块。
  * **低熵明文 VBA 结构摘要（静态解压缩自 `word/vbaProject.bin` `ThisDocument` 流，URL 已去活并略去完整运行体）**：

```text
[VBA Module: ThisDocument]
Entry Hook   : Private Sub Document_Open()
Constants    : scriptUrl = "hxxps://cloud-storage[.]art/doc/Y1[.]ps1"
               tempDir   = "C:\Temp"
               scriptPath= "C:\Temp\Y1.ps1"
COM Objects  : CreateObject("WScript.Shell") | CreateObject("Scripting.FileSystemObject") | CreateObject("MSXML2.XMLHTTP")
Annotations  : ' Create temp directory if needed  |  ' Download file  |  ' Execute PowerShell
Exec Command : PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File "C:\Temp\Y1.ps1" (WindowStyle = 0)
```

* **静态对抗特征**：与高密度加密混淆宏不同，该样本使用接近常规运维脚本的清晰英文注释、正常命名变量及 `RemoteSigned` 执行策略参数，同时配合单页全幅仿冒 Office 安全引导图绕过人工安全直觉。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `AgentTesla-CleanMacro-DOCM_8c491ff716a5b1fc.docm` 静态解包与 VBA 流还原整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c/](https://bazaar.abuse.ch/sample/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c/)（来源池：`live_malwarebazaar`；原档案记录原始文件名 `20251218009.docm`）
  * **SHA-256**：`8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla-CleanMacro-DOCM_8c491ff716a5_8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla-CleanMacro-DOCM_8c491ff716a5b1fc.docm`
  * **关联本地历史归档路径**：[8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c491ff716a5b1fc/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm)；[8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip)
