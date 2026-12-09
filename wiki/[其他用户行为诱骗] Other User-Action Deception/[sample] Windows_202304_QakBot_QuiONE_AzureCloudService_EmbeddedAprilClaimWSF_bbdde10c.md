# [sample] Windows 2023-04 QakBot 伪装 Azure 云服务通知 OneNote 文档 Qui.one（内嵌隐藏脚本 AprilClaim(B5691).wsf 诱点击实样）

* **攻击类型**：其他用户行为诱骗（OneNote 容器投递与内嵌脚本诱点击执行 · Initial Access / Execution） · 借禁用 Office 宏后的替代载体 `.one`，以“Azure 云端加密附件”假提示与按钮图层遮罩诱导用户双击隐藏 `.wsf` 脚本触发后台下载链
* **活跃时间与地区**：2023-04-05（MalwareBazaar 首次捕获时间，文档内部文本记录时间戳为 `Wednesday, April 5, 2023`） · 面向企业办公终端；具体受害国家、感染规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **载体文件名与格式**：`Qui.one`（Microsoft OneNote `.one` 二进制复合容器，体积 `1,109,595` 字节）
  * **伪装服务与页面文本**：`AZURE CLOUD SERVICE  AprilDetails(vR9814)`、`This Document contains encrypted Attachments, to receive them, Click on the button below.`
  * **内嵌脚本与干扰对象**：内嵌隐藏脚本 `AprilClaim(B5691).wsf`（含 `_WScriptCreateObject` 标识符及生僻词典混淆噪声）；容器内同时伴随伪路径与杂凑对象 `V:\RemainderedLogarithmic\AprilClaim(B5691).img`、`V:\RemainderedLogarithmic\parturience.txt`、`V:\RemainderedLogarithmic\fancily.info`、`AtheizerChaetites.dat`、`Undeepened.img`、`DiagonalsBullyingly.info`
  * **恶意家族**：`QakBot-AzureLure-OneNote`（MalwareBazaar 家族标签：`Quakbot`）
  * **SHA-256**：`bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5`（加密归档包 ZIP SHA-256：`ae01a2bff39fc43879599640ff0a81022cb50eda743c20a7a64ce3a51ddcc9d6`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-AzureLure-OneNote_bbdde10ca285_bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-AzureLure-OneNote_bbdde10ca28507f0.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：OneNote 载体绕过宏拦截与投递

* **行为序列与强迫交互**：
  1. 攻击者面向企业用户投递 `Qui.one` 笔记文件，借 Microsoft OneNote 支持直接嵌入并双击触发脚本附件的特性，规避微软针对来自互联网的 Word/Excel 宏默认拦截策略。
  2. 容器内同时混入多组无实质业务功能的 `.dat`、`.info`、`.txt` 与 `.img` 填充对象路径，用于干扰静态特征分布。
* **真实诱骗原话 / 界面文案**：原文未披露外层投递邮件正文；仅在归档记录交付文件名为 `"Qui.one"`。

#### 阶段 2：伪造 Azure 云服务加密附件页面诱导点击

* **行为序列与强迫交互**：
  1. 受害者双击打开 `Qui.one` 后，OneNote 页面呈现仿冒微软 Azure 云服务的通知抬头，宣称文档包含已加密的受保护附件。
  2. 攻击者在页面中央放置“点击下方按钮查看”样式的伪造按钮图形，并将真实恶意脚本附件直接叠放在按钮图层下方，诱导受害者按提示双击触发。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 页面标题与按钮提示（本地样本实测提取）】**
> * `"AZURE CLOUD SERVICE  AprilDetails(vR9814)"`（英语，伪装云服务通知标题：“Azure 云服务四月详情（vR9814）”）
> * `"This Document contains encrypted Attachments, to receive them, Click on the button below."`（英语，按钮上方引导文案：“此文档包含加密附件，如需接收请点击下方按钮。”）
>
> **【内嵌脚本对象文件名（本地样本实测提取）】**
> * `"AprilClaim(B5691).wsf"`（伪装索赔/申领单据脚本文件）

#### 阶段 3：触发内嵌混淆 `.wsf` 脚本与 `QakBot` 投递边界

* **行为序列与强迫交互**：
  1. 受害者双击按钮区域并确认打开内嵌对象后，Windows Script Host（`wscript.exe`）接管执行隐藏在图层下的 `AprilClaim(B5691).wsf`。
  2. 脚本内部通过大量随机拼接的英语生僻词典词汇（如 `DistentionsSuhuaro...`、`horsefeathersHumblesse...`）与大数组下标还原运行时对象（含 `_WScriptCreateObject` 包装函数），进而执行后续下载加载流程以植入 `QakBot`。
  3. 静态边界说明：本地 `.one` 实样内未包含明文可验证的二阶段 C2 URL 或登录密码输入框，后续远端下载与加载行为依据原样本归档及情报家族标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段进一步界面提示（OneNote 弹出打开嵌入附件的系统确认框后即由后台脚本接管）。

---

### 真实样本静态逆向与代码对抗特征

* **OneNote 复合容器实体与混杂结构（脱敏结构摘要）**：
  * 实样全长 `1,109,595` 字节，UTF-16LE 与 ASCII 字符串流同时承载诱骗界面文案、内嵌图片资源与脚本对象引用；仅列出静态提取的结构性标识锚点（非可运行脚本载荷）：
```text
OneNote 页面标题: AZURE CLOUD SERVICE  AprilDetails(vR9814)
用户诱导提示语  : This Document contains encrypted Attachments, to receive them, Click on the button below.
内嵌执行载体    : AprilClaim(B5691).wsf -> 含 '_WScriptCreateObject' 混淆对象构造标识与生僻词典字符串噪声
伴随混杂对象    : V:\RemainderedLogarithmic\AprilClaim(B5691).img, parturience.txt, fancily.info, AtheizerChaetites.dat
```
* **对抗原理与防御缓解**：
  * **对抗原理**：利用 OneNote 图形元素叠放能力掩盖嵌入的可执行脚本附件图标，并以高密度词典乱词稀释静态字符串查杀特征，绕过传统 Office VBA 宏安全边界。
  * **防御缓解**：在邮件网关拦截外来的 `.one` 附件投递；通过攻击面减少策略禁用或拦截 `ONENOTE.EXE` 派生 `wscript.exe`、`cscript.exe`、`cmd.exe` 等脚本宿主子进程。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于原样本归档记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5/](https://bazaar.abuse.ch/sample/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5/)（来源池：`live_malwarebazaar`；家族标签：`Quakbot`；原始文件名 `Qui.one`；首次捕获 `2023-04-05`）
  * **SHA-256**：`bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5`（加密归档包 ZIP SHA-256：`ae01a2bff39fc43879599640ff0a81022cb50eda743c20a7a64ce3a51ddcc9d6`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/QakBot-AzureLure-OneNote_bbdde10ca285_bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/QakBot-AzureLure-OneNote_bbdde10ca28507f0.one`
  * **本地历史归档路径**：[bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.one](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/bbdde10ca28507f0/bbdde10ca28507f0ba7c2859874c3d295a63421d1c49dd16ec4118d51ed170e5.one)
