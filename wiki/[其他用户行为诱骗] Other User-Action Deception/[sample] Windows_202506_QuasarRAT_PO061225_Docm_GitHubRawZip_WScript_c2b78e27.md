# [sample] Windows 2025-06 QuasarRAT 采购单宏文档实样（GitHub Raw 白域名下载 microsoft.zip 与 wscript 执行 · c2b78e27）

* **攻击类型**：其他用户行为诱骗（B2B 采购单宏文档启用内容诱导与可信代码托管白域名载荷投递 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2025-06-14（MalwareBazaar 归档首次捕获；OOXML 元数据记录创建时间为 `2025-06-10T19:01:00Z`、修改时间为 `2025-06-12T07:05:00Z`） · 面向企业采购与商务办公用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `PO061225.docm`（OOXML 启用宏 Word 文档，体积 `22,423` 字节，包内 14 个条目；文档作者元数据 `Smith` / 最后修改者 `user`） · 情报归属家族 `QuasarRAT`（MalwareBazaar 标签：`docm, QuasarRAT`） · 滥用白域名载荷地址（已去活）：`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip`（仓库路径拼写为 `documnets`） · 落地临时压缩包与伪装脚本名：`%TEMP%\file.zip`、`microsoft.vbs` · 样本 SHA-256：`c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f`（原始加密归档 ZIP SHA-256：`6c8477d8e894bbe4818d35c289865d7b4c8d4d285c313f2f4302e86a1921c3ce`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT-GitHub-Docm_c2b78e277970_c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT-GitHub-Docm_c2b78e277970e160.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：采购订单宏文档投递与正文“启用内容”诱导

* **行为序列与强迫交互**：
  1. 攻击者以日期编号风格的采购订单名 `PO061225.docm` 向企业采购或商务部门投递仅 `22.4 KB` 的轻量宏文档。
  2. 打开文档后，正文不展示实际订单明细，而是直接呈现提示语诱导用户点击 Word 工具栏上的“启用内容”按钮。
* **真实诱骗原话 / 界面文案**：

> **【文档正文诱骗提示（提取自 `word/document.xml` 实测）】**
> * `"Enable Content to view the document properly"`（英语：“启用内容以正常查看此文档”）

#### 阶段 2：`Document_Open` 宏借 GitHub 白域名拉取伪装补丁压缩包

* **行为序列与强迫交互**：
  1. 用户点击“启用内容”后，`word/vbaProject.bin` 中的 `Document_Open` 事件入口立即调用 `DownloadAndExecute` 子程序。
  2. 宏代码实例化 `WinHttp.WinHttpRequest.5.1` 向合法代码托管平台 GitHub Raw 白域名（`hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip`）发起 HTTPS 请求，避开传统基于未知域名的网络信誉拦截，并将压缩包下载至系统临时目录 `%TEMP%\file.zip`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外弹窗话术。

#### 阶段 3：`Shell.Application` 自动解压并经 `wscript.exe` 执行 `microsoft.vbs`

* **行为序列与强迫交互**：
  1. 下载完成并核验临时压缩包存在后，宏利用 `Shell.Application` COM 接口自动将内容解压至 `%TEMP%`。
  2. 随后调用 Windows 脚本宿主 `wscript.exe` 执行解压出的 `microsoft.vbs`（宏代码中保留了规范英文开发注释 `' Execute the microsoft.vbs file after extraction`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：部署 `QuasarRAT` 远控窃密（基于原档案情报关联）

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属（`QuasarRAT`），`microsoft.vbs` 负责进一步落地并持久化开源远控木马 `QuasarRAT`，以实施主机监控与凭据窃取。
  2. 静态分析边界说明：远端 `microsoft[.]zip` 及内部 `microsoft.vbs` 位于外部仓库，未内置于当前 `22,423` 字节 `.docm` 文档中；本地实体不含自定义密码输入框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML VBA 白域名下载与 COM 解压调用锚点（提取自本地实样 `c2b78e27...docm`）**：
  * `word/vbaProject.bin` 结构清晰且保留英文功能注释，依托高信誉公共代码托管域名投放二阶段载荷（以下仅展示脱敏结构锚点）：
```text
Package Spec  : PO061225.docm (22,423 bytes, 14 OOXML entries, ZIP Magic 504b0304)
Document Lure : word/document.xml -> "Enable Content to view the document properly"
VBA Entry     : Document_Open -> DownloadAndExecute
HTTP Client   : WinHttp.WinHttpRequest.5.1 ->
                hxxps://raw[.]githubusercontent[.]com/kevin536376/documnets/refs/heads/main/microsoft[.]zip
Extract & Run : %TEMP%\file.zip -> Shell.Application 解压 -> wscript.exe "%TEMP%\microsoft.vbs"
```
* **混淆对抗架构与防御缓解**：
  * **架构原理（初始访问 / 执行 / 防御规避）**：通过“空白采购单‘启用内容’社会工程引导 + 合法 GitHub Raw 白域名托管载荷 + Office COM 自动化解压触发脚本”，在无复杂代码混淆的情况下绕过静态域名黑名单。
  * **防御缓解措施**：严格阻断来自互联网或外部邮件的 Office 文档运行宏；监控 `WINWORD.EXE` 发起向代码托管站点（如 `raw.githubusercontent.com`）下载压缩包并派生 `wscript.exe` 执行 `%TEMP%` 目录下 `.vbs` 脚本的进程与文件行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态逆向整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f`）：[https://bazaar.abuse.ch/sample/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f/](https://bazaar.abuse.ch/sample/c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f/)
  * 样本与归档校验：解包实样 SHA-256 `c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f`（`22,423` 字节）；原始加密归档 ZIP SHA-256 `6c8477d8e894bbe4818d35c289865d7b4c8d4d285c313f2f4302e86a1921c3ce`（`19,714` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QuasarRAT-GitHub-Docm_c2b78e277970_c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QuasarRAT-GitHub-Docm_c2b78e277970e160.docm`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c2b78e277970e160\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.docm`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c2b78e277970e1607c23f03bf7facfb77a1dd50798acc078fd942abe59baca6f.zip`
