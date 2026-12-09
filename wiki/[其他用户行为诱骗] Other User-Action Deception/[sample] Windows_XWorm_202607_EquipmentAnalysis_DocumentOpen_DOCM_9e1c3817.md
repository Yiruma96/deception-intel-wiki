# [sample] Windows 2026-07 XWorm 设备分析宏文档 qm_equipment_analysis_v2-0002.docm（Document_Open + ADODB 释放链实样 · 9e1c3817）

* **攻击类型**：其他用户行为诱骗（恶意 Office 宏文档投递与自动执行载荷释放 / Initial Access / Execution）
* **活跃时间与地区**：2026-07-21 首次捕获（MalwareBazaar 归档，来源池 `live_malwarebazaar`；OOXML 元数据创建于 `2026-07-20T08:27:00Z`、修改于 `2026-07-20T09:01:00Z`） · 面向工业制造与工程研发人员 Windows 终端；具体受害地区、感染量与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **载体文档与元数据**：原始交付名 `qm_equipment_analysis_v2-0002.docm`（OOXML 启用宏 Word 文档，实测 `1,276,048` 字节，含 `15` 个 ZIP 成员；`docProps/core.xml` 记录创建者 `Administrator`；外层归档 ZIP SHA-256：`823363b19f5b6991611bd3669ea6f46a1a572fe716812eb9c187cf1985bcc172`）
  * **内嵌视觉与宏组件**：`word/document.xml` 仅铺设单张整页工业企业报告图片 `word/media/image1.jpg`（`473,510` 字节，标示 `QM Equipment S.A. | Corporate Analysis Report`）；`word/vbaProject.bin`（`13,312` 字节）及 `word/vbaData.xml` 包含 `Document_Open`、`CreateObject`、`wscript.shell`、`ADODB.Stream`、`ExpandEnvironmentStrings`、`MSXML`/`DOMDocument` 与 `MSScriptControl.ScriptControl` 符号
  * **恶意家族归属**：`XWorm`（依据原档案与 MalwareBazaar 情报归属；本地 VBA 工程字节中未含明文 HTTP 下载链接）
  * **SHA-256**：`9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_9e1c3817c2b4_9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_9e1c3817c2b4f5af.docm`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以工业质检分析报告名义投递 `.docm` 宏文档

* **行为序列与强迫交互**：
  1. 攻击者以带质检编号（`qm`）和版本号的文件名 `qm_equipment_analysis_v2-0002.docm` 投递恶意宏文档（约 1.22 MiB / 1.24 MB），精确贴合工业制造与设备工程人员的日常审阅场景。
  2. 文档体量较大且内部嵌入逼真的企业分析报告页面图像，以规避低体积异常宏文档启发式规则并麻痹收件人。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录攻击者以工业设备质量分析报告名义投递宏文档 `"qm_equipment_analysis_v2-0002.docm"`。
>
> **【文档内嵌伪装报告图像页眉与章节文本（提取自本地实样 `word/media/image1.jpg`）】**
> * `"3. Business Units and Product Portfolio"`（英语：“3. 业务单元与产品组合”）
> * `"4. Quality Management and Certifications"`（英语：“4. 质量管理与认证体系”）
> * `"QM Equipment S.A. | Corporate Analysis Report"`（英语：“QM 设备股份有限公司 | 企业分析报告”）

#### 阶段 2：展示整页报告图像并等待用户点击“启用内容”

* **行为序列与强迫交互**：
  1. 受害者使用 Microsoft Word 打开文档后，正文区显示全页尺寸的 `QM Equipment S.A.` 业务与 ISO/ASME 资质分析报告图片（正文无独立可编辑段落）。
  2. 一旦受害者依据常规办公操作点击 Word 顶部安全提示栏的“启用内容”，`word/vbaProject.bin` 内置自动宏立即获得执行权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段附加文字弹窗。

#### 阶段 3：`Document_Open` 经流对象与脚本引擎释放后续载荷

* **行为序列与强迫交互**：
  1. 自动宏 `Document_Open` 触发后，依托 `MSXML`/`DOMDocument`、`ADODB.Stream` 及 `ExpandEnvironmentStrings` 将内嵌编码载荷解码并写入 `%TEMP%` 或 `%APPDATA%` 等本地路径，再借助 `WScript.Shell` 与 `MSScriptControl` 执行。
  2. 静态分析边界说明：本地实样 `word/vbaProject.bin` 已核验存在上述自动执行及流写入组件符号，但未发现硬编码明文 URL，完整落地载荷行为需通过反编译 VBA P-Code 或沙箱动态执行还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：情报归属的 `XWorm` 远控与凭据窃取

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，唤醒后的 `XWorm` 载荷在主机端建立持久远控通道并实施敏感凭据及系统情报窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **OOXML 成员布局与 VBA 释放链特征（提取自本地实样 `9e1c3817...docm`，`1,276,048` 字节）**：
  * **核心对抗原理**：以单张高清晰度整页企业报告图片充当正文内容并撑大文档体积，同时在 `vbaProject.bin` 内部组合 XML/DOM 解码、流写出及脚本控制接口替代明文下载 URL，降低静态字符扫描命中率。

```text
Container       : OOXML ZIP (15 members) | 1,276,048 bytes | creator="Administrator"
Visual Decoy    : word/document.xml -> full-page image word/media/image1.jpg (473,510 bytes)
VBA Structure   : word/vbaProject.bin (13,312 bytes) + word/vbaData.xml
VBA API Symbols : Document_Open, CreateObject, ADODB.Stream, ExpandEnvironmentStrings,
                  MSXML/DOMDocument, MSScriptControl.ScriptControl (JScript), wscript.shell
```

* **防御缓解**：对来自外部邮件或未知来源且内嵌 `vbaProject.bin`（尤其存在正文仅含单张大图并同时引用 `Document_Open`、`ADODB.Stream` 与 `WScript.Shell`）的 `.docm` 文档默认禁用宏执行；终端行为层严控 `WINWORD.EXE` 派生脚本宿主或向临时目录写入可执行载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `XWorm_9e1c3817c2b4f5af.docm` 解压与静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e/](https://bazaar.abuse.ch/sample/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e/)（来源池：`live_malwarebazaar`；原档案记录交付名 `qm_equipment_analysis_v2-0002.docm`）
  * **SHA-256**：`9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e`（加密归档 ZIP SHA-256：`823363b19f5b6991611bd3669ea6f46a1a572fe716812eb9c187cf1985bcc172`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/XWorm_9e1c3817c2b4_9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/XWorm_9e1c3817c2b4f5af.docm`
  * **关联本地历史归档路径**：[9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.docm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9e1c3817c2b4f5af/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.docm)；[9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip)
