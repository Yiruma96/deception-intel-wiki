# [sample] Windows 2026-04 退款表单 WebDAV 级联 .url 快捷方式实样（双反斜杠 UNC 规避与 Edge 图标伪装远程 LNK · 1448603a）

* **攻击类型**：其他用户行为诱骗（退款申请表单诱饵、图标伪装快捷方式与跨协议远程 LNK 级联加载 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-04-13（MalwareBazaar 归档首次捕获） · 面向 Windows 办公用户；具体受害地域、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：快捷方式载体（体积 `275` 字节，伪装引用 `msedge.exe` `IconIndex=13` 的 PDF 文档图标） · 归属分类：`WebDAV-URL-To-LNK-Chain`（MalwareBazaar 标签：`refundonex-com, url`） · 远程 WebDAV 载荷域名与诱饵目标（已去活）：`refundonex[.]com\cloud\form_12059[.]pdf[.]lnk` · 样本 SHA-256：`1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081`（原始加密归档 ZIP SHA-256：`251861030dea7a04f475c231d3415153b0fa911f0ce82da0a0bf9e26170bfd6e`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WebDAV-URL-To-LNK-Chain_1448603aebdb_1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WebDAV-URL-To-LNK-Chain_1448603aebdb26b8.url`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：退款表单主题与 Edge PDF 图标伪装投递

* **行为序列与强迫交互**：
  1. 攻击者以“退款表单”主题（`refundonex[.]com` / `form_12059.pdf.lnk`）投递 `275` 字节纯文本 `.url` 快捷方式。
  2. 配置文件显式借用本机 Microsoft Edge 浏览器可执行程序内置的 `IconIndex=13` 图标资源，使快捷方式在桌面或文件管理器中呈现为常见 PDF 文档图标，诱导受害者放松警惕并双击打开。
* **真实诱骗原话 / 界面文案**：

> **【远程目标与图标伪装命名（提取自本地实样）】**
> * `"form_12059.pdf.lnk"`（伪装成编号退款表单 PDF 文档的远程快捷方式名称）
> * `"refundonex[.]com"`（围绕“退税/退款”语义构造的诱饵域名）

#### 阶段 2：非常规双反斜杠路径触发 WebDAV 远程连接

* **行为序列与强迫交互**：
  1. 双击快捷方式后，系统解析其中的 `file:` 协议双反斜杠 UNC 路径格式，通过 WebDAV 连接至攻击者控制的 `refundonex[.]com` 云目录节点，规避仅检测标准 `file://` 正斜杠格式的静态规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程级联加载执行 `.pdf.lnk`

* **行为序列与强迫交互**：
  1. 快捷方式直接触发远端服务器托管的 `form_12059.pdf.lnk`，将真正的命令行参数与二阶段载荷下载逻辑完全留存在远程 WebDAV 服务器端，本地入口文件保持零恶意脚本落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：云端载荷激活与静态边界说明

* **行为序列与强迫交互**：
  1. 远程 `.lnk` 执行后在内存中拉取运行后续窃密或远控载荷。
  2. 静态分析边界说明：本地磁盘实样仅覆盖 `275` 字节 `.url` 首段跳板文件，不含任何密码输入 UI；远端 `form_12059.pdf.lnk` 及后续木马主体位于外部服务器，不在本实样静态取证范围内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨协议路径变体与图标视觉欺骗架构原理（提取自本地实样 `1448603a...url`）**：
  * **核心架构（Initial Access / Execution / Defense Evasion）**：样本利用 `[InternetShortcut]` 中的非典型 `file:` 反斜杠语法变体绕过基于固定前缀匹配的静态规则，同时绑定 `msedge.exe` 第 13 号图标资源伪造 PDF 视觉外观，并将 `.lnk` 目标卸载到远程 WebDAV 服务器，实现“本地极简无害文本 + 远程级联执行”的无文件跳板投递模式。
* **防御缓解措施**：
  * 检测规则需对 `file:` 协议后的正斜杠、反斜杠及混合 UNC 路径进行规范化解析，阻断指向外部域名的远程 `.url` / `.lnk` 级联引用；在终端上禁止通过 WebDAV 远程共享路径直接启动脚本或快捷方式文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * MalwareBazaar 样本归档（SHA-256：`1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081`）：[https://bazaar.abuse.ch/sample/1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081/](https://bazaar.abuse.ch/sample/1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081/)
  * 样本与归档校验：解包实样 SHA-256 `1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081`（`275` 字节）；原始加密归档 ZIP SHA-256 `251861030dea7a04f475c231d3415153b0fa911f0ce82da0a0bf9e26170bfd6e`（`499` 字节）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/WebDAV-URL-To-LNK-Chain_1448603aebdb_1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/WebDAV-URL-To-LNK-Chain_1448603aebdb26b8.url`
  * 本地历史归档路径：`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\1448603aebdb26b8\1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081.url`；`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\1448603aebdb26b8\1448603aebdb26b8fb9f5772360a47dde5310373d7804f7e711c3305aad24081.zip`
