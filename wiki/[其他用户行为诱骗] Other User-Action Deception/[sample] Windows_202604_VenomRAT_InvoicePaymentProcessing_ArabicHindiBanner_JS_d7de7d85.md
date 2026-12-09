# [sample] Windows 2026-04 VenomRAT 付款发票多语种注释混淆 JScript 实样（UTF-16LE 编码与环境变量分段驻留 · d7de7d85）

* **攻击类型**：其他用户行为诱骗（商业发票财务附件社会工程诱导、多语种注释填充混淆及无头脚本执行 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-04-14（MalwareBazaar 归档首次捕获；脚本末尾注释另附日期戳 `2026-05-04`） · 面向企业财务与出纳人员；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：原始交付文件名 `Invoice_PaymentProcessing_INV-26041420-001.js`（UTF-16LE BOM `FFFE` 编码 JScript 脚本，体积 `235,190` 字节，共 `613` 行） · 情报归属家族：`VenomRAT`（`VenomRAT-MultiScriptBanner-JS`） · 样本 SHA-256：`d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26`（原始加密归档 ZIP SHA-256：`737f9dd973a764707433028a1d20a259c9886211dcf7064ea6a850c33431df2e`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT-MultiScriptBanner-JS_d7de7d851061_d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT-MultiScriptBanner-JS_d7de7d851061a99e.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业发票付款单据命名诱导投递

* **行为序列与强迫交互**：
  1. 攻击者以财务付款处理编号风格命名脚本文件 `Invoice_PaymentProcessing_INV-26041420-001.js`，面向企业出纳或应付账款人员投递，诱导其在未核查扩展名的情况下双击打开。
* **真实诱骗原话 / 界面文案**：

> **【投递文件命名诱饵（提取自原档案与样本元数据）】**
> * `"Invoice_PaymentProcessing_INV-26041420-001.js"`（英语：模拟发票付款处理编号的商业单据命名）

#### 阶段 2：多语种伪本地化横幅注释与 UTF-16LE 规避静态检测

* **行为序列与强迫交互**：
  1. 样本整篇采用 `UTF-16LE`（带 `FFFE` 文件头）编码，并在脚本头部与函数间插入 `61` 条涵盖阿拉伯语、印地语、简体中文、日语、韩语及俄语的伪本地化横幅与业务说明注释，掩盖恶意结构并干扰基于单字节 ASCII 或固定语种特征的静态扫描器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的对话话术（上述多语种文本仅作为脚本内部伪注释混淆填充）。

#### 阶段 3：进程环境变量分片暂存与无头命令解释器拉起

* **行为序列与强迫交互**：
  1. 双击触发后，脚本通过 `wscript.exe` 解析执行，利用字符编码动态还原并实例化宿主环境接口，将大量编码载荷块分片写入当前进程的环境变量表。
  2. 随后以无头隐藏窗口模式派生命令行宿主与 PowerShell 进程，从进程环境变量中拼接还原并内存加载二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：部署 `VenomRAT` 实施后台控屏与窃密（边界说明）

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 情报归属（`VenomRAT`），内存还原的二阶段载荷用于开启隐藏虚拟桌面（HVNC）监控、窃取终端保存凭据并劫持剪贴板。
  2. 静态分析边界说明：实样内部未包含明文网络 URL 或用户密码输入 UI；由于二阶段载荷经由自定义字符映射编码存放于环境变量中，完整远控功能与 C2 配置需结合动态解码或运行时监控进一步还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多语种伪装与进程环境变量中转架构原理（提取自本地实样 `d7de7d85...js`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本结合“UTF-16LE 编码转换 + 多国语言业务注释填充 + 动态字符拼接实例化 COM 对象 + 进程环境变量分段暂存载荷 + 无头 PowerShell 内存还原”，使脚本中不直接出现明文 URL 或可疑系统命令字符串，同时借助多语言注释特征伪装成正常跨国软件前端配置脚本。
* **防御缓解措施**：
  * 默认禁用 `.js` / `.jse` 脚本由 `wscript.exe` 双击直接执行的关联；在检测引擎中对脚本文件执行 UTF-16LE 解码归一化，并重点拦截由脚本宿主进程以无头参数派生 `conhost.exe` 与 `powershell.exe` 读取自定义进程环境变量的行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26`）：[https://bazaar.abuse.ch/sample/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26/](https://bazaar.abuse.ch/sample/d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26/)
  * 样本与归档校验：解包实样 SHA-256 `d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26`（`235,190` 字节）；原始加密归档 ZIP SHA-256 `737f9dd973a764707433028a1d20a259c9886211dcf7064ea6a850c33431df2e`（`127,597` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/VenomRAT-MultiScriptBanner-JS_d7de7d851061_d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/VenomRAT-MultiScriptBanner-JS_d7de7d851061a99e.js`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d7de7d851061a99e\d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.js`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d7de7d851061a99e\d7de7d851061a99e6f2ca256aba5badf90778f566fc528db6396a4180901ac26.zip`
