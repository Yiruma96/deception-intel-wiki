# [sample] Windows 2025-01 反弹 Shell 宏文档实样（AutoOpen/Document_Open 双触发与 Startup 启动目录伪系统文件投放 · 221292a9）

* **攻击类型**：其他用户行为诱骗（恶意 Office 宏文档启用内容诱导与自启动持久化 · Initial Access / Execution / Persistence）
* **活跃时间与地区**：2025-01-23（MalwareBazaar 归档首次捕获；OOXML 文档内部元数据创建时间为 `2022-02-23T14:47:00Z`、最后修改时间为 `2022-03-14T12:32:00Z`） · 具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：武器化 Microsoft Word 宏文档（OOXML `.docm`，实测体积 `1,415,758` 字节 / 约 `1.41 MB`；注：档案文件名中的 `141MB` 系缺少小数点的命名偏差，包内含 28 个条目、7 张 JPEG 图像、`word/activeX/activeX1.bin` 与 `word/vbaProject.bin`） · 文档属性记录作者 `Mike` / 最后修改者 `Bruce Huffington`（共 9 页） · 情报归属标签 `ReverseShell`（ActiveX `Microsoft Forms 2.0 TextBox` 控件内嵌十进制编码 .NET PE 文件，内部版本信息含 `OriginalFilename: DnsDig.exe`、`ProductName: DnsHeijden`，落地释放路径伪装为 `\Startup\DnsSystem.exe`） · 未见明文外联 URL · 样本 SHA-256：`221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292`（原始加密归档 ZIP SHA-256：`8d588878080e962c4e02700e86d0003419b71aa19c12196d38c1b73d642a8d84`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ReverseShell-Docm-Startup_221292a9f77f_221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ReverseShell-Docm-Startup_221292a9f77f1a16.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：文档诱饵投递与功能区“启用编辑/启用内容”诱导

* **行为序列与强迫交互**：
  1. 攻击者向目标投递内含多张嵌入图像、总体积约 `1.41 MB` 的武器化 `.docm` 文档。
  2. 文档正文通过明确的英文提示，引导受害者点击 Word 顶部功能区下方的“启用编辑”和“启用内容”按钮，以解除受保护视图与宏禁用限制。
* **真实诱骗原话 / 界面文案**：

> **【文档正文诱骗提示（提取自 `word/document.xml` 实测）】**
> * `"Please click on “Enable Editing” and “Enable Content” at the top of the document under the ribbon to activate content"`（英语：“请点击文档顶部功能区下方的‘启用编辑’和‘启用内容’以激活内容”）

#### 阶段 2：VBA 自动触发宏从隐藏 ActiveX 文本框读取载荷

* **行为序列与强迫交互**：
  1. 用户点击启用宏后，`word/vbaProject.bin` 内挂载的自动执行入口 `AutoOpen` 与 `Document_Open`（及兜底入口 `AutoClose`、`Document_New`）随即触发。
  2. 宏逻辑不直接把 PE 二进制写在 VBA 源码中，而是访问文档内嵌的 `Microsoft Forms 2.0 TextBox` ActiveX 控件（`ActiveDocument.TextBox1`，实体位于 `word/activeX/activeX1.bin`），从中拆分读取十进制字节数组（以 `77,90,144,0...` 即 `MZ` PE 头起始）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗话术。

#### 阶段 3：反引号混淆与用户启动目录伪系统文件落地持久化

* **行为序列与强迫交互**：
  1. 宏脚本结合 PowerShell 反引号字符切分混淆（`DnsSyste`m.exe`），避开针对系统进程仿冒名的静态关键字检测。
  2. 载荷最终被还原写入当前用户的 Windows 启动目录 `\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DnsSystem.exe`，伪装成合法系统 DNS 组件并借开机自启动目录完成持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：登录自启与反向 Shell 控制边界

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 家族标签（`ReverseShell`）及原档案记录，落地的 `DnsSystem.exe` 在即刻执行或下次用户登录自启后建立反向 Shell 远程控制通道。
  2. 静态分析边界说明：已静态核验 `activeX1.bin` 内确含完整十进制编码 .NET PE（元数据记录 `DnsDig.exe` / `DnsHeijden`），但外层文档及 VBA 字符串中未发现明文 C2 域名或 UI 密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML ActiveX 载荷藏匿与 Startup 持久化锚点（提取自本地实样 `221292a9...docm`）**：
  * 文档通过 `ActiveX` 表单控件承载编码可执行体，使宏代码与二进制载荷解耦，以下为静态提取的脱敏结构锚点：
```text
Package Size   : 1,415,758 bytes (ZIP Magic 504b0304, 28 OOXML entries)
Document Lure  : word/document.xml -> "Enable Editing" + "Enable Content"
VBA Entry/API  : AutoOpen / Document_Open / AutoClose / Document_New -> ActiveDocument.TextBox1
Drop Target    : \AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Startup\DnsSystem.exe (含 DnsSyste`m.exe 反引号混淆)
ActiveX Payload: word/activeX/activeX1.bin (Forms.TextBox.1, 182,272 bytes) -> 十进制编码 PE (OriginalFilename: DnsDig.exe)
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 持久化）**：结合社会工程“启用内容”引导、ActiveX `TextBox` 跨流藏匿十进制 PE、双入口宏自动执行与启动目录系统名伪装，降低单层静态特征命中率。
  * **防御缓解措施**：在企业终端全面启用阻止来自互联网/邮件标记（Mark of the Web）Office 文档执行宏与 ActiveX 控件的策略；对 `WINWORD.EXE` 或由其衍生的脚本进程向 `Start Menu\Programs\Startup` 目录写入可执行文件实施强阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292`）：[https://bazaar.abuse.ch/sample/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292/](https://bazaar.abuse.ch/sample/221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292/)
  * 样本与归档校验：解包实样 SHA-256 `221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292`（`1,415,758` 字节）；原始加密归档 ZIP SHA-256 `8d588878080e962c4e02700e86d0003419b71aa19c12196d38c1b73d642a8d84`（`1,131,107` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ReverseShell-Docm-Startup_221292a9f77f_221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ReverseShell-Docm-Startup_221292a9f77f1a16.docm`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\221292a9f77f1a16\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.docm`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\221292a9f77f1a16fa0a7ed41b0eedbd312475dd9a5104c7923ed7889ea0f292.zip`
