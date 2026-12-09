# [sample] Windows_202601_Matanbuchus_MaaSLoader_OmniPDFFlow_GermanPhone_MSI_478d87b8（Matanbuchus 高端 MaaS 加载器仿冒 OmniPDF 办公套件 MSI 安装包：德语区企业属性伪造与加密解压链）

* **攻击类型**：其他用户行为诱骗（伪造商用 PDF 工具安装包投毒、本地化企业支持属性伪装与隐藏加密解压执行 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-01-30 首次捕获（MalwareBazaar 收录，标签 `matanbuchus, msi, nady.io`） · 面向德语区（含德国 `+49` 支持电话线索）及企业办公用户；具体受害规模与涉案金额原档案未披露 · MSI 文件体积 `2,899,456` 字节（约 `2.89 MB`）
* **涉事软件与样本**：
  * **交付载体与伪装产品**：原档案记录原始交付文件名 `msi.msi`（OLE2/MSI 复合文档，体积 `2,899,456` 字节，魔数 `0xd0cf11e0`）；伪造商业软件 `OmniPDF Flow Manager`（`OmniPDF Flow Manager (Evaluation Installer)`），伪造厂商 `OmniCore Document Technologies GmbH`，`ProductCode` `{E5712186-AE3B-40C9-BF8A-FC9237E7ECF2}`
  * **伪造支持元数据与域名（已去活）**：`ARPHELPLINK=hxxps://docs[.]omnipdf-flow[.]com`、`ARPURLINFOABOUT=hxxps://support[.]omnipdf-flow[.]com`、`ARPCONTACT=support[@]omnipdf-flow[.]com`、`ARPHELPTELEPHONE=+49 40 3486 5921`、`ARPURLUPDATEINFO=hxxps://updates[.]omnipdf-flow[.]com/2.3.71/release-notes`
  * **内部解压与执行组件**：实测 MSI 自定义动作包含口令解压组件 `7zr.exe`（原旧档案误截断记为 `zr.exe`）及后继启动项 `ulog.exe`（位于 `[TESTEND_Dir]\tmp11281202026\`）
  * **恶意家族**：`Matanbuchus`（MaaS 加载器；`Matanbuchus-MaaS-MSI`）
  * **SHA-256**：`478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3`（加密归档 ZIP SHA-256：`f918fcf34d93da37344f117c6aeb7f16608bca8a68a748fcfc887e1c7d9a43e5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Matanbuchus-MaaS-MSI_478d87b83f81_478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Matanbuchus-MaaS-MSI_478d87b83f8136e6.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒商用 PDF 工具分发与德语区企业属性伪装

* **行为序列与强迫交互**：
  1. 攻击者通过被黑网站、Teams 社工对话或假 PDF 阅读器下载页，向企业办公用户诱导下载安装 `msi.msi`。
  2. 安装包在 Windows 添加/删除程序（ARP）属性表中批量填写真实感强的企业支持信息，包含虚构德国厂商名称、汉堡区号支持电话及整套品牌子域名，以此降低企业用户与初筛人员的警惕。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包伪装产品与企业支持元数据（提取自本地 MSI 实样）】**
> * 产品标识：`"OmniPDF Flow Manager"` / `"OmniPDF Flow Manager (Evaluation Installer)"`（英语：“OmniPDF 流程管理器（评估版安装程序）”）
> * 伪造厂商：`"OmniCore Document Technologies GmbH"`
> * 产品描述（`ARPCOMMENTS`）：`"End-to-end PDF workflow manager for creation, optimization, approval routing, and secure distribution of documents in corpo..."`（英语：“面向企业文档创建、优化、审批流转与安全分发的端到端 PDF 工作流管理器……”）
> * 本地化支持电话：`"+49 40 3486 5921"`（德国区号客服电话）

#### 阶段 2：呈现标准评估安装向导并释放封装载荷

* **行为序列与强迫交互**：
  1. 用户运行 `msi.msi` 后，安装器依托标准 MSI 对话框呈现评估版软件安装指引，掩盖后台非常规自定义动作。
  2. 随后安装程序在应用目录与临时工作目录 `[TESTEND_Dir]` 下释放内置加密归档与辅助解压程序。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装向导界面提示（提取自本地 MSI 对话框表）】**
> * `"The [Wizard] will install [ProductName] on your com..."`（英语：“安装向导将在您的计算机上安装 [ProductName]……”）

#### 阶段 3：隐藏窗口调用 `7zr.exe` 解密并异步拉起 `ulog.exe`

* **行为序列与强迫交互**：
  1. MSI 自定义动作通过隐藏窗口标志调用内置 `7zr.exe` 对加密归档执行口令解密解压，避免核心载荷以明文形态直接暴露在安装数据库表内。
  2. 解压完成后，紧随的自定义动作以非阻塞方式（`/DontWait`）拉起目录内的后继可执行体 `ulog.exe`，完成加载移交。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：部署 `Matanbuchus` 加载器并接入二阶段威胁（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 依据原档案情报关联，该安装包归属高端 MaaS 加载器 `Matanbuchus`（历史上曾服务于 BlackBasta、RansomHub 等勒索与后继生态），用于进一步注入驻留并经 HTTPS 拉取二阶段远控或勒索载荷。
  2. 静态边界说明：本地静态字节实证了伪造 `OmniPDF` 企业属性表、`7zr.exe` 加密解压流与 `ulog.exe` 启动动作；远端 C2 通信及内存注入细节处于动态行为边界之外。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MSI 伪装元数据与加密释放结构锚点（提取自本地 `.msi` 实样）**：
```text
Container      : OLE2 / Windows Installer (.msi), 2,899,456 bytes, Magic 0xd0cf11e0
Fake Identity  : OmniPDF Flow Manager | OmniCore Document Technologies GmbH
Spoofed ARP    : docs/support/updates[.]omnipdf-flow[.]com | +49 40 3486 5921
CustomAction 1 : LaunchFile (/HideWindow) -> 7zr.exe 解压受口令保护的内置归档至 [TESTEND_Dir]
CustomAction 2 : LaunchFile_1 (/DontWait) -> 触发 [TESTEND_Dir]\tmp11281202026\ulog.exe
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：结合“本地化商用 PDF 品牌 ARP 伪装”与“MSI 内置口令加密归档 + 隐藏命令行解压”，在不依赖高复杂脚本混淆的前提下绕过静态包体扫描。
  * **防御缓解措施**：建立未签名或新注册品牌 MSI 安装包的企业软件准入白名单；对 `msiexec.exe` 派生命令行压缩工具（如 `7zr.exe`）解压临时目录并随即拉起未知子目录可执行体的行为链路实施运行时阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3/](https://bazaar.abuse.ch/sample/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3/)
  * **SHA-256**：`478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3`（加密归档 ZIP SHA-256：`f918fcf34d93da37344f117c6aeb7f16608bca8a68a748fcfc887e1c7d9a43e5`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Matanbuchus-MaaS-MSI_478d87b83f81_478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Matanbuchus-MaaS-MSI_478d87b83f8136e6.msi`
  * **关联本地历史归档路径**：[478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/478d87b83f8136e6/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.msi)；[478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/478d87b83f8136e660bb5a28a5a8f5e638409f340f685c9b2969c72e0eba95a3.zip)
