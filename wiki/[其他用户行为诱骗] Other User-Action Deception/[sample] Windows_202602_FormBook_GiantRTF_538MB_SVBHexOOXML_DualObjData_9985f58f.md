# [sample] Windows_202602_FormBook_GiantRTF_538MB_SVBHexOOXML_DualObjData_9985f58f（FormBook 体积膨胀型 5.38 MB 武器化 RTF 文档：svb 内嵌十六进制 OOXML 与双 objdata 投递样本）

* **攻击类型**：其他用户行为诱骗（武器化 RTF 文档零填充膨胀规避与内嵌 OLE/OOXML 静默触发 · Initial Access / Execution / Defense Evasion）
* **活跃时间与地区**：2026-02-16 首次捕获（MalwareBazaar 收录，标签 `Formbook`） · 面向企业办公及邮件附件收件人；具体受害地域、感染量及涉案金额原档案未披露 · 实测样本体积 `5,380,406` 字节（约 `5.38 MB`；文件名中的 `538MB` 系旧版量级笔误）
* **涉事软件与样本**：
  * **交付载体与构造特征**：原档案记录原始交付文件名 `Giant.rtf`（RTF 富文本文档，实测 `5,380,406` 字节，文件头 `{\rtf1{\*\svb `）；全篇无外链下载 URL 或密码输入表单
  * **内嵌容器与模板残留**：首部 `{\*\svb}` 控制组封装十六进制编码的 OOXML ZIP（解码头部 `504B0304`，包含 `[Content_Types].xml`、`_rels/.rels`、`drs/e2oDoc.xml`、`drs/downrev.xml`）；全篇含 `10` 处 `\svb` 标记与 `2` 处 `\objdata` 嵌套 OLE 对象，并留存构建模板路径 `\template C:\Users\John\AppData\Roaming\Microsoft\Templates\Welcome to Word.dotx`
  * **恶意家族**：`FormBook`（`FormBook-GiantSVB-RTF`）
  * **SHA-256**：`9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53`（加密归档 ZIP SHA-256：`59bc3e49672363362666cf1823e0e81a8bf7aab33b802e4c58d987a7b4d6fcab`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-GiantSVB-RTF_9985f58f259e_9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-GiantSVB-RTF_9985f58f259ed1e6.rtf`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零填充膨胀型 RTF 邮件附件投递

* **行为序列与强迫交互**：
  1. 攻击者以附件形式投递被膨胀至 `5.38 MB`（`5,380,406` 字节）的武器化 RTF 文档 `Giant.rtf`，尾部与结构间隙灌入大段零填充字节，绕过网关对附件大小或流式解析的超时阈值。
  2. 文档全程不依赖外部 URL 拉取载荷，借全内置文档载体规避外链信誉过滤。
* **真实诱骗原话 / 界面文案**：

> **【原文披露之投递文件名与文档模板元数据（提取自本地 RTF 实样）】**
> * 交付文件名：`"Giant.rtf"`
> * 残留模板路径：`"Welcome to Word.dotx"`（制作环境引用路径 `"C:\\Users\\John\\AppData\\Roaming\\Microsoft\\Templates\\Welcome to Word.dotx"`）

#### 阶段 2：`{\*\svb}` 十六进制编码 OOXML 隐蔽封装

* **行为序列与强迫交互**：
  1. 文档起始 `{\rtf1{\*\svb ...}` 控制组中以纯十六进制串嵌入完整的 OOXML ZIP 文档容器，掩盖常规 OLE2 头特征。
  2. 借助 RTF 解析器对扩展控制字组的容错解析机制隐藏内部包体，削弱面向明文结构或网络下载链的静态规则覆盖。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Word 打开触发双份 `objdata` 内嵌 OLE 对象

* **行为序列与强迫交互**：
  1. 用户使用 Microsoft Word 双击打开 `Giant.rtf` 后，文档引擎解析并激活分布于不同偏移位置的两处 `\objdata` 内嵌 OLE 对象。
  2. 整个打开与触发过程无宏启用提示或自定义密码弹窗，在办公软件进程上下文内直接释放后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：注入运行 `FormBook` 窃取系统凭据（基于原档案情报归因）

* **行为序列与强迫交互**：
  1. 依据原档案及来源池标签（`Formbook`），OLE 触发后的内存载荷负责注入宿主进程并运行 `FormBook` 窃密木马，收集浏览器、邮件客户端与剪贴板敏感信息。
  2. 静态边界说明：本地全量二进制实测确认 `5.38 MB` 零填充膨胀、`{\*\svb}` 十六进制 OOXML、双份 `\objdata` 及模板路径；二阶段解包注入行为需依托动态沙箱验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **膨胀 RTF 与内嵌 OOXML 结构锚点（提取自本地 `.rtf` 实样）**：
```text
Container       : RTF Document (.rtf), 5,380,406 bytes (~5.38 MB), Head "{\rtf1{\*\svb ..."
Embedded OOXML  : {\*\svb} 十六进制解码含 PK\x03\x04 ZIP ([Content_Types].xml, drs/e2oDoc.xml)
OLE / Template  : \objdata × 2 | \svb × 10 | \template ...\Welcome to Word.dotx
Bloat Padding   : 尾部连续零字符填充至 5.38 MB 并以 "0105000000000000}}}" 闭合
```
* **对抗原理与防御缓解**：
  * **核心对抗机制（Initial Access / Execution / Defense Evasion）**：以“无外链全内嵌载荷 + 尾部零填充膨胀突破扫毒阈值 + `{\*\svb}` 十六进制嵌套 OOXML 与双 `objdata`”实现纯文档投递与静态混淆。
  * **防御缓解措施**：网关及终端解析 RTF 时实施流式去膨胀扫描（剥离尾部冗余零填充并递归解码 `\svb` 十六进制组及 `\objdata`）；严控 Office 进程加载非标准嵌套 OLE 对象并阻断异常派生子进程或跨进程内存注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本归档记录及本地落盘实样静态分析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53/](https://bazaar.abuse.ch/sample/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53/)
  * **SHA-256**：`9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53`（加密归档 ZIP SHA-256：`59bc3e49672363362666cf1823e0e81a8bf7aab33b802e4c58d987a7b4d6fcab`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/FormBook-GiantSVB-RTF_9985f58f259e_9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/FormBook-GiantSVB-RTF_9985f58f259ed1e6.rtf`
  * **关联本地历史归档路径**：[9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9985f58f259ed1e6/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.rtf)；[9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9985f58f259ed1e63261e65026cf62816a7c1dbbd69e699ce7af8db895636d53.zip)
