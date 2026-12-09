# [sample] Windows_202611_AsyncRAT_SpanishTransfer_PDFFLNK_EdgeDistraction_HiddenAttrib_21f0a132（2026-11 AsyncRAT 西班牙语银行转账快捷方式与 Edge 掩护静默下载 LNK 实样）

* **攻击类型**：其他用户行为诱骗（Initial Access / Execution / Defense Evasion） · 双扩展名银行汇款快捷方式伪装、浏览器前台掩护与隐藏属性载荷投递
* **活跃时间与地区**：2026-11-24 首次捕获（MalwareBazaar 归档标签 `AsyncRAT`） · 面向西班牙语财务转账场景（Windows 终端）；文件体积 `2,426` 字节，原档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：记录交付文件名 `Transferencia_231162026.pdff.lnk`（本地实样不含假密码框或前端 UI） · 图标伪装 `C:\Program Files (x86)\Microsoft\Edge\Application\msedge[.]exe` · 调用目标相对路径 `..\..\..\Windows\System32\WindowsPowerShell\v1.0\PowErshElL.exe` · 远端载荷端点（已去活）：`hxxps://www[.]bagsrad[.]com/contentcgbnv/utyhrgtbdfcontrnvectrnmyjupilehgibvrthddbrun/contentual[.]exe`（落地文件名 `kohjgn[.]exe`） · 内嵌构建主机 SID：`S-1-5-21-452933482-4274146396-3969911406-1001` · 情报归属恶意家族 `AsyncRAT`（`AsyncRAT-Transfer-LNK`） · 实样 SHA-256：`21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305`（加密归档 ZIP SHA-256：`9d3ce93429d26d8454fe3020c23ef091b4b9eeab0ef1b90f48f7204c1656ce7d`） · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-Transfer-LNK_21f0a1326abe_21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-Transfer-LNK_21f0a1326abec042.lnk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：西班牙语转账单双扩展名快捷方式投递与图标伪装

* **行为序列与强迫交互**：
  1. 依据原档案及 MalwareBazaar 收录情报，攻击者面向财务或企业收件人投递伪造的银行转账回单快捷方式 `Transferencia_231162026.pdff.lnk`（`2,426` 字节）。
  2. 该 `.lnk` 刻意在文件名中保留 `.pdff` 仿 PDF 视觉后缀，并将 `IconLocation` 指向本机 Microsoft Edge 浏览器可执行文件，配合 Windows 默认隐藏 `.lnk` 扩展名制造“由 Edge 打开的 PDF 转账水单”假象。
* **真实诱骗原话 / 界面文案**：（投递邮件正文未披露，仅记录附件文件名伪装）

> **【原文转述话术】**
> * 以西班牙语银行转账回单命名双扩展名快捷方式进行投递：`Transferencia_231162026.pdff.lnk`（西班牙语，“转账/汇款”）。

#### 阶段 2：触发大小写混排 PowerShell 并拉起 Edge 前台掩护

* **行为序列与强迫交互**：
  1. 受害者双击快捷方式后，ShellLink（`LinkFlags = 0x40e9`，Unicode 编码字符串）通过相对路径调用系统 `PowErshElL.exe`（大小写混排），并附加绕过策略与大小写混写的隐藏窗口参数（`-ExecutionPolicy Bypass -WindowStyle HiDdEN`）。
  2. 执行指令首步即拉起 `msedge.exe`，利用前台浏览器窗口作为视觉干扰以掩盖后台脚本活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：外网下载可执行体、静默执行与隐藏属性伪装

* **行为序列与强迫交互**：
  1. 同一命令行随即通过 .NET 网络客户端接口向外部站点 `hxxps://www[.]bagsrad[.]com/contentcgbnv/utyhrgtbdfcontrnvectrnmyjupilehgibvrthddbrun/contentual[.]exe` 发起下载，将载荷落地保存为 `kohjgn[.]exe` 并直接启动执行。
  2. 启动后脚本进一步修改落地文件属性（追加 `HidDen` 隐藏标志），使该可执行体在默认资源管理器视图下不可见，规避受害者人工排查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：下游远控归属与静态边界说明

* **行为序列与强迫交互**：
  1. 依据 MalwareBazaar 情报标签，下载执行的二阶段可执行体对应 `AsyncRAT` 远控木马。
  2. 静态边界说明：本地 `.lnk` 的 UTF-16LE 参数字段已完整实证“Edge 前台掩护—PowerShell 外联下载—落地执行—隐藏属性设置”全链；远端载荷本身未包含于单包实样内，家族归属依托源情报池标注。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ShellLink 结构特征与混排绕过机制**：
  * **二进制结构锚点**：样本大小 `2,426` 字节，`LinkFlags = 0x40e9`（启用相对路径、命令行参数、图标位置与 Unicode 字符串标志），`ShowCommand = 1`，有效字段截止于偏移 `1,441` 字节，尾部附带 `985` 字节扩展块（含构建主机 SID `S-1-5-21-452933482-4274146396-3969911406-1001`）。
  * **混合规避设计**：通过 `PowErshElL.exe` 与 `HiDdEN` 等大小写混写对抗精确大小写匹配的命令行检测规则，利用 `msedge.exe` 启动形成前端行为掩护，并在载荷落地后立即篡改文件隐藏属性降低端侧可见性。
* **防御缓解措施**：
  * 邮件网关与文件传输边界阻断外部 `.lnk` 附件；静态解析器必须按 ShellLink 规范同时读取 ANSI 与 UTF-16LE（`IsUnicode`）参数字段，重点拦截快捷方式调用脚本解释器下载外网 `.exe` 并篡改文件属性的组合行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地落盘实样二进制结构解析整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305/](https://bazaar.abuse.ch/sample/21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305/)（来源池：`live_malwarebazaar` · 记录交付名 `Transferencia_231162026.pdff.lnk`）
  * **SHA-256**：`21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305`（加密归档 ZIP SHA-256：`9d3ce93429d26d8454fe3020c23ef091b4b9eeab0ef1b90f48f7204c1656ce7d`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/AsyncRAT-Transfer-LNK_21f0a1326abe_21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/AsyncRAT-Transfer-LNK_21f0a1326abec042.lnk`
  * **关联本地历史归档路径**：[21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.lnk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21f0a1326abec042/21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.lnk)；[21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/21f0a1326abec042ad456782cbe42a1ffe8fdc0d83d09be52aeb14faffa98305.zip)
