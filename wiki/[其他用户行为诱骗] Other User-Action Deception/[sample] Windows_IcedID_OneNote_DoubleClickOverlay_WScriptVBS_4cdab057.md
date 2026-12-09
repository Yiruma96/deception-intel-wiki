# [sample] Windows IcedID OneNote 陷阱 RussvetLLC_Invoice.one（视觉遮罩隐藏 VBS 实样）

* **攻击类型**：其他用户行为诱骗 · OneNote 视觉按钮遮罩与内嵌脚本点击劫持（初始访问 / 执行 / 防御规避）
* **活跃时间与地区**：2023-04-28 首次捕获（MalwareBazaar 归档） · 面向企业财务与 Windows 办公终端用户；具体受害地区、发案数与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：原档案记录交付文件名 `RussvetLLC_Invoice#99880_GoogleSafe#Attach77452254_a1-.one`（Microsoft OneNote 容器，魔数 `e4525c7b8cd8a74d`，实测 `203,128` 字节）；容器内部包含创建标识 `Penny`、视觉遮罩图 `Untitled picture.png` 与嵌入脚本 `c0l.vbs`
  * **恶意家族与边界说明**：情报归属 `IcedID`；本地实样 UTF-16LE 页面层确存双击引导文案，内嵌脚本层通过变量切片拼接与算术隐窗参数调用 `WScript.Shell`（未提取到明文外联 URL）
  * **SHA-256**：`4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21`（MD5：`9e74202c220fd2d4f3e906d04407a2a7`；原始归档 ZIP SHA-256：`5af5ec80e59e158180f113287913334e778f0945508da4f3dd5ea2ca7bb4e9a6`，MD5：`bd338304a75b27529699b3f253b3576f`，`54,279` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID_4cdab0573e8b_4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID_4cdab0573e8b094f.one`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业发票与伪安全扫描徽章 `.one` 投递

* **行为序列与强迫交互**：
  1. 攻击者通过邮件发送伪装为商业发票附件的 OneNote 文件 `RussvetLLC_Invoice#99880_GoogleSafe#Attach77452254_a1-.one`，在文件名中叠加 `GoogleSafe#Attach` 营造已通过安全扫描的假象，同时借 `.one` 格式绕过默认封锁互联网来源 Office VBA 宏的保护策略。
* **真实诱骗原话 / 界面文案**：

> **【伪装商业发票交付文件名（原档案记录）】**
> * `"RussvetLLC_Invoice#99880_GoogleSafe#Attach77452254_a1-.one"`

#### 阶段 2：OneNote 画布视觉遮罩诱导双击触发内嵌 VBS

* **行为序列与强迫交互**：
  1. 受害者在 OneNote 中打开文档后，页面展示说明文字与 `Untitled picture.png` 按钮贴图，将内嵌脚本 `c0l.vbs` 图标隐藏于贴图正下方，诱导用户双击打开“附加 PDF”。
  2. 受害者双击并在安全提示中选择确认后，隐藏 VBS 经 `WScript.Shell` 以静默窗口执行二阶段指令，拉取并部署 `IcedID` 后门。
* **真实诱骗原话 / 界面文案**：

> **【OneNote 页面视觉引导文案（核验自本地实样 UTF-16LE 字节）】**
> * `"Thank you for your attention to the problem."`（英语：“感谢您关注此问题。”）
> * `"Attached a pdf file to a note with details."`（英语：“已在笔记中附上包含详细信息的 PDF 文件。”）
> * `"*double click to open"`（英语：“*双击打开”）

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `4cdab057...one`，`203,128` 字节）**：
  * **图层点击遮罩与算术参数混淆（初始访问 / 执行 / 防御规避）**：借助 OneNote 自由画布覆盖特性以静态图片遮挡嵌入脚本入口；内嵌 `c0l.vbs` 利用字符串切片重构系统命令名，并以等价于隐藏窗口 `0` 的算术减法表达式 `10-10` 替代常规窗口样式常量，规避对常规静默运行特征的字面匹配。
* **防御缓解措施**：在邮件网关与终端策略层拦截或剥离不可信 `.one` 笔记中嵌入的 `.vbs`/`.bat`/`.hta` 等可执行脚本对象；在行为侧严密监控 `ONENOTE.EXE` 派生 `wscript.exe` 或命令行解释器。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21/](https://bazaar.abuse.ch/sample/4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21`（MD5：`9e74202c220fd2d4f3e906d04407a2a7`；原始归档 ZIP SHA-256：`5af5ec80e59e158180f113287913334e778f0945508da4f3dd5ea2ca7bb4e9a6`，MD5：`bd338304a75b27529699b3f253b3576f`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/IcedID_4cdab0573e8b_4cdab0573e8b094fe8937a00c833cee67b8ccd9dbb5ae706624e5c12bdb7ae21.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/IcedID_4cdab0573e8b094f.one`
