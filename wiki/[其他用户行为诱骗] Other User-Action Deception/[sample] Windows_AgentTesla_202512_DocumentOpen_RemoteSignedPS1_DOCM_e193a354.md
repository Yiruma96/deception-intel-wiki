# [sample] Windows 2025-12 AgentTesla 启用宏诱饵 `.docm`：`Document_Open` 裸 IP 拉取 `RemoteSigned` PowerShell 实样（e193a354）

* **攻击类型**：其他用户行为诱骗 · Office 伪“受保护文档”图片诱导启用宏、VBA 自动执行下载与 `RemoteSigned` PowerShell 拉起链（Initial Access / Execution）
* **活跃时间与地区**：2025-12-23 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；OOXML 元数据记录创建于 `2025-12-17T20:45:00Z`、修改于 `2025-12-22T10:28:00Z`；原档案记录与五日前指向 `cloud-storage[.]art/doc/Y1[.]ps1` 的样本 `8c491ff7` 共享同一投递模板） · 面向 Windows Office 企业办公终端；具体发案数、感染量与波及地区未披露
* **涉事软件与样本**：原档案记录投递文件名 `122220253214.docm`（OOXML 启用宏 Word 文档，实测体积 `74,768` 字节，含 `16` 个内部成员；`docProps/core.xml` 记录作者 `VICTOR`） · 恶意家族情报标注 `AgentTesla` · 内部成员与外联 IOC：`word/media/image1.jpg`（文档名 `formatdoc.jpg`，`55,080` 字节）、`word/vbaProject.bin`（`Document_Open`、`MSXML2.XMLHTTP`、`WScript.Shell`）、远程脚本下载地址 `hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1`（同模板前序样本关联域名 `cloud-storage[.]art/doc/Y1[.]ps1`） · 样本 SHA-256：`e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0`（MD5：`57ece00ecd82dca27533ff297420aec4`；加密归档 ZIP SHA-256：`d07080b228ff70b002a17f087131afa98e30569c5622b66be9725de720187af1`，MD5：`a3398ee55abfc374957f9d4333a34bc9`，体积 `62,275` 字节） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_e193a354d9f7_e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_e193a354d9f74a6f.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流水单号式 `.docm` 邮件附件投递

* **行为序列与强迫交互**：
  1. 依据原样本归档记录，攻击者以日期流水单号形式命名启用宏的 Word 文档 `122220253214.docm` 并通过商务邮件投递，诱导收件人使用 Microsoft Word 打开审阅。
  2. 文档正文 XML（`word/document.xml`）不含任何可编辑文本段落，仅在首页铺设一张整页尺寸的伪“Microsoft Office 受保护文档”提示图片（`formatdoc.jpg`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原样本档案记录攻击者以流水单据编号命名投递宏文档附件：`"122220253214.docm"`。

#### 阶段 2：伪造“受保护文档”横幅引导点击启用编辑与启用内容

* **行为序列与强迫交互**：
  1. 用户打开文档后看到左侧带有 Microsoft Office 标志与蓝色加锁文档图标的提示画面，右侧分三步指导用户解除 Word“受保护的视图”与宏禁用限制。
  2. 一旦受害者依序点击顶部黄色工具栏的“启用编辑（Enable Editing）”与“启用内容（Enable Content）”，`word/vbaProject.bin` 中的 `Document_Open` 自动宏立即触发。
* **真实诱骗原话 / 界面文案**：

> **【文档内嵌伪官方提示图全文（提取自本地 `.docm` 内 `word/media/image1.jpg`）】**
> * `"This document is protected"`（英语：“此文档受保护”）
> * `"1. Open the document in Microsoft Office. Previewing online is not available for protected documents"`（英语：“1. 请在 Microsoft Office 中打开此文档。受保护的文档不支持在线预览”）
> * `"2. If this document was downloaded from your email, please click Enable Editing from the yellow bar above"`（英语：“2. 如果此文档是从电子邮件下载的，请点击上方黄色栏中的‘启用编辑’”）
> * `"3. Once you have enabled editing, please click Enable Content from the yellow bar above"`（英语：“3. 启用编辑后，请点击上方黄色栏中的‘启用内容’”）

#### 阶段 3：`Document_Open` 从裸 IP 拉取 `Y1.ps1` 并以 `RemoteSigned` 执行

* **行为序列与强迫交互**：
  1. `Document_Open` 宏实例化 `MSXML2.XMLHTTP`，绕过域名解析直接向硬编码 IP 地址 `hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1` 发起 HTTP 下载请求，并将脚本写入本地 `\Y1.ps1`。
  2. 随后通过 `WScript.Shell` 构造并执行命令 `PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File "<路径>\Y1.ps1"`（刻意采用较常规 `Bypass` 更贴近日常策略配置的 `RemoteSigned` 参数）加载运行远端二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报标注的凭据窃取归属及静态边界

* **行为序列与强迫交互**：
  1. 依据原档案与多波次同模板追踪记录，远端 `Y1.ps1` 最终在目标主机部署 `AgentTesla`，窃取浏览器、电子邮件客户端及 VPN 保存的账号凭据。
  2. 静态边界说明：本地 `.docm` 实样验证至一阶段 VBA 宏下载器为止；由于远端 `Y1.ps1` 实体未落盘在当前归档包内，二阶段具体内存加载与窃密逻辑依赖原档案历史情报归因。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 成员与 VBA 投递链结构摘要（提取自 `AgentTesla_e193a354d9f74a6f.docm`，`74,768` 字节）**：

```text
Container      : OOXML ZIP (16 members), core.xml creator="VICTOR" (2025-12-17 ~ 2025-12-22)
Visual Lure    : word/document.xml -> 仅引用 word/media/image1.jpg (formatdoc.jpg, 55,080 B)
VBA Entry      : word/vbaProject.bin -> ThisDocument :: Document_Open()
Stage-1 Fetch  : CreateObject("MSXML2.XMLHTTP") -> hxxp://77[.]83[.]39[.]207/RAY/Y1[.]ps1 -> \Y1.ps1
Stage-1 Exec   : CreateObject("WScript.Shell") -> PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File
```

* **静态对抗机理与防御要点**：
  * **对抗原理（Initial Access / Execution）**：文档正文零文本、仅以假冒微软安全提示图片诱导解除宏限制，并通过裸 IP 地址直连下载与 `-ExecutionPolicy RemoteSigned` 参数轮换同源模板（对比前序 `cloud-storage[.]art/doc/Y1[.]ps1` 波次）规避静态域名封堵与参数特征检测。
  * **防御缓解措施**：静态检测应对正文中仅包含单张大图且内嵌 `vbaProject.bin` 自动宏（`Document_Open` + `XMLHTTP` + `WScript.Shell`）的 `.docm` 文档予以拦截；终端侧严格阻断 `WINWORD.EXE` 派生 `powershell.exe -File` 及向公网裸 IP 发起脚本下载的进程网络行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本归档记录及本地落盘 `.docm` 实样解压与 VBA 静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0/](https://bazaar.abuse.ch/sample/e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0/)（来源池：`live_malwarebazaar` · 原档案记录交付名：`122220253214.docm`）
  * **完整 SHA-256 与校验**：解包 `.docm` SHA-256 `e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0`（MD5：`57ece00ecd82dca27533ff297420aec4`，`74,768` 字节）；原始加密归档 ZIP SHA-256 `d07080b228ff70b002a17f087131afa98e30569c5622b66be9725de720187af1`（MD5：`a3398ee55abfc374957f9d4333a34bc9`，`62,275` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AgentTesla_e193a354d9f7_e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AgentTesla_e193a354d9f74a6f.docm`
  * **关联本地历史归档路径**：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\e193a354d9f74a6f\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.docm`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\e193a354d9f74a6f\e193a354d9f74a6f7aed9de2cd5f55a1a88008bdf7fc924358599c50beddafb0.zip`
