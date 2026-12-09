# [sample] Windows_202612_FormBook_DecemberPO_LLMCleanOOP_VBE_3a40f64d（2026-12 采购单主题 .vbe：伪编码扩展名与面向对象 Bootstrap 路径伪装下载器实样）

* **攻击类型**：其他用户行为诱骗（采购单主题脚本投递、扩展名伪装与零混淆下载执行 · Initial Access / Execution / Defense Evasion） · 以年末多笔采购订单号命名 `.vbe` 文件诱导双击触发，实为未加密的工整面向对象明文 VBScript，借仿前端框架静态资源路径拉取远程 PowerShell 载荷并无窗执行
* **活跃时间与地区**：2026-12-03 首次捕获（MalwareBazaar 归档） · 原始交付名含印尼语连词 `Dan`（“与”），面向国际及印尼商贸采购场景；具体受害地区、感染数量与涉案金额未在原档案中披露
* **涉事软件与样本**：
  * **诱饵载体与文件特征**：原始交付文件名 `PODESEMBERPO-2026X1203001DanPO-2026X1203002.vbe`（实测体积 `4,177` 字节，共 `130` 行；虽采用 `.vbe` 扩展名，但文件头魔数为 `0x4f707469` 即明文 `Option Explicit`，未经过 Script Encoder 编码，无数字签名）
  * **恶意家族与归类**：情报归档标签 `Formbook, vbe`（`FormBook-LLM-VBE`）；本地实样仅承担第一阶段 HTTP 下载与启动职责，不含密码框 UI 或凭据窃密代码
  * **内嵌网络与落盘指标（已去活）**：二阶段远端 URL `hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1`；本地工作目录 `C:\Temp\`（随机 `8` 位大写字母命名 `.ps1`）
  * **SHA-256**：`3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e`（加密归档 ZIP SHA-256：`f63a57250f4e777cfc76ac3157e4d3540e6ea5ca9bb96e1f24506d8880630a62`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-VBE_3a40f64dad99_3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-VBE_3a40f64dad99a7bd.vbe`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：12 月采购单 `.vbe` 伪编码扩展名投递

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报归档，攻击者以包含两笔 12 月采购单编号的 `PODESEMBERPO-2026X1203001DanPO-2026X1203002.vbe` 向企业采购或财务人员投递，利用 `.vbe` 扩展名绕过仅封禁 `.vbs` 的旧版网关策略并诱导双击打开。
  2. 尽管扩展名为 `.vbe`，本地文件内容实为未编码的工整面向对象明文 VBScript，自身不含任何弹窗或网页表单界面。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文或对话诱骗话术，诱骗要素主要体现于情报归档记录的原始交付文件名。

> **【伪装投递文件名（情报归档元数据）】**
> * `"PODESEMBERPO-2026X1203001DanPO-2026X1203002.vbe"`（印尼语/英语采购单格式：“12 月采购订单 PO-2026X1203001 与 PO-2026X1203002 .vbe”）

#### 阶段 2：面向对象 `Class Runner` 初始化与仿前端路径载荷拉取

* **行为序列与强迫交互**：
  1. 双击触发后，`wscript.exe` 解析明文 VBScript，实例化 `Class Runner` 并调用 `Execute(g_sUrl, g_sWorkDir)` 准备 `C:\Temp\` 工作目录及随机 `8` 位大写字母命名的目标文件路径。
  2. 脚本经内置 COM HTTP 对象向伪装为前端样式资源路径的 `hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1` 发起同步 GET 请求（HTTP 状态非 `200` 时调用 `Emit` 输出内部错误标签 `HTTP_ERR:`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：临时目录落盘、隐藏 PowerShell 启动与边界说明

* **行为序列与强迫交互**：
  1. 下载成功后，脚本以 Unicode（`UTF-16LE`）格式将响应正文写入 `C:\Temp\<8位随机大写名>.ps1`。
  2. 随后通过 `WScript.Shell` 以隐藏窗口及策略绕过参数（`-nop -ep bypass -file`）同步拉起 `powershell.exe` 执行该脚本。
  3. 静态分析边界说明：本地 `4,177` 字节 `.vbe` 源码已完整核验，其功能严格止于第一阶段下载执行；依据原档案归档情报，远端 `loader.ps1` 用于后续投放 `FormBook` 窃密载荷，因远端脚本未落盘，下游窃密行为需结合二阶段文件进一步验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **面向对象规范结构与配置锚点（核验自本地实样 `3a40f64d...vbe`）**：
  * 全篇采用疑似大模型生成的清晰注释横幅、`Option Explicit` 显式声明及 `Class Runner` 面向对象封装，结合 `.vbe` 扩展名与 `/scss/bootstrap/vendor/` 假静态资源路径降低静态评分（仅展示非功能性配置与架构骨架）：
```vbscript
Option Explicit

' ---- Configuration ------------------------------------------------
' Target: hxxps://kizavum[.]shop/scss/bootstrap/vendor/loader[.]ps1 -> C:\Temp\<8-UPPER>.ps1
' ---- Entry point / Class: Runner ----------------------------------
' PrepareWorkspace -> CreateDirectory -> FetchPayload -> SaveFile (UTF-16LE) -> LaunchPayload (hidden PowerShell)
```
* **架构原理与防御缓解措施**：
  * **架构原理（Execution / Defense Evasion）**：放弃字符编码与垃圾混淆，改以“`.vbe` 扩展名伪装 + 零混淆高可读性 OOP 代码结构 + 仿 Bootstrap 前端资源 URL 路径”规避基于熵值、混淆特征与文件后缀黑名单的传统检测。
  * **防御缓解措施**：邮件网关与终端策略应将 `.vbe`/`.jse` 与 `.vbs`/`.js` 同等管控，重点识别明文脚本中不匹配扩展名的 `Option Explicit` 头部；静态与行为检测应聚焦 WSH 宿主同时调用文件系统、HTTP 组件向 `C:\Temp\` 写盘 `.ps1` 并派生隐藏窗口 `powershell.exe` 的完整行为组合。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原有样本档案及本地实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e/](https://bazaar.abuse.ch/sample/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e/)
  * **SHA-256**：`3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e`（加密归档 ZIP SHA-256：`f63a57250f4e777cfc76ac3157e4d3540e6ea5ca9bb96e1f24506d8880630a62`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-LLM-VBE_3a40f64dad99_3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-LLM-VBE_3a40f64dad99a7bd.vbe`
  * **关联本地历史归档路径**：[3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3a40f64dad99a7bd/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.vbe)；[3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3a40f64dad99a7bd4b29208743cb9892b254b5f2b03da047d3b23431b57d7f1e.zip)
