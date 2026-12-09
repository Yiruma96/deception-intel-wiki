# [事件] Snake Keylogger 假SWIFT回单XLS附件键盘记录窃密木马

* **攻击类型**：商业化信息窃密木马（Keylogger / Infostealer）与恶意文档漏洞投递
* **活跃时间与地区**：2024 年 8 月披露（报告发布于 2024 年 8 月 28 日） · 面向全球 Microsoft Windows 用户 · 危险等级 High
* **涉事软件与样本**：恶意家族 `Snake Keylogger`（又名 `404 Keylogger`、`KrakenKeylogger`，早年以订阅制形式在黑客论坛售卖）；诱饵文件 `swift copy.xls`（SHA-256: `8406A1D7A33B3549DD44F551E5A68392F85B5EF9CF8F9F3DB68BD7E02D1EABA7`，利用 `CVE-2017-0199`）；中间载荷 `107.hta`（SHA-256: `6F6A660CE89F6EA5BBE532921DDC4AA17BCD3F2524AA2461D4BE265C9E7328B9`）；Loader 模块 `sahost.exe` / `WeENKtk.exe` / 原始名 `utGw.exe`（SHA-256: `484E5A871AD69D6B214A31A3B7F8CFCED71BA7A07E62205A90515F350CC0F723`）；核心模块原始名 `lfwhUWZlmFnGhDYPudAJ.exe`（SHA-256: `207DD751868995754F8C1223C08F28633B47629F78FAAF70A3B931459EE60714`）；内存提取组件 `FGMaker.dll`、`Q`、`Gammar.dll`、`Tyrone.dll`；涉案恶意链接 `hxxp://urlty[.]co/byPCO`、`hxxp[:]//192.3.176[.]138/xampp/zoom/107.hta`、`hxxp[:]//192.3.176[.]138/107/sahost.exe`；目标凭据范围覆盖 50+ 款软件（41 款 Chromium 系浏览器、6 款 Mozilla 系浏览器、Opera、Firefox、FoxMail、Thunderbird、FileZilla、Pidgin、Discord）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：外贸汇款主题钓鱼邮件投递恶意附件

* **行为序列与强迫交互**：
  1. 攻击者向目标 Windows 用户发送商贸主题钓鱼邮件，谎称已有款项汇入收件人账户，附带名为 `swift copy.xls` 的恶意 Excel 表格。
  2. 邮件正文诱导收件人双击打开该附件以核对所谓“尾款支付（balance payment）”明细。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼邮件声称资金已汇入收件人账户，诱导其打开附件 `swift copy.xls` 查看“尾款支付（balance payment）”明细。

#### 阶段 2：利用 OLE 漏洞静默拉取并多阶段解密部署

* **行为序列与强迫交互**：
  1. 受害者在 Excel 中打开 `swift copy.xls` 后，表面展示表格内容，同时文件内嵌的恶意 `\x01Ole` 链接对象触发 `CVE-2017-0199` 漏洞，在后台向 `hxxp[:]//urlty[.]co/byPCO` 发起请求并经 `Location` 响应头重定向获取 `107.hta`。
  2. 系统默认宿主 `mshta.exe` 自动加载执行 `107.hta` 内高度混淆的 JavaScript，逐层解码释放 VBScript 与 PowerShell 逻辑，下载可执行加载器 `sahost.exe` 至 `%AppData%` 目录并启动。
  3. Loader 从自身资源节提取并解密部署模块 `Tyrone.dll`，校验并将自身重命名为 `%AppData%\WeENKtk.exe`（附加隐藏、只读与系统文件属性），创建系统计划任务以实现开机持久化，随后通过进程镂空技术将核心 .NET 载荷隐蔽注入新进程运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（恶意漏洞触发与后续多阶段解包均在后台静默完成）。

#### 阶段 3：反沙箱检测与全量应用凭据搜刮

* **行为序列与强迫交互**：
  1. 核心模块启动后首先收集受感染主机的设备名称、系统时间、公网 IP、国家、地区、城市及所在时区等基础环境指纹。
  2. 内置 `anti_bot()` 检测模块比对当前外网 IP 是否属于硬编码的自动化分析环境地址；若判定为 `BotDetected`，则仅在本地执行采样而不对外回传数据。
  3. 本次捕获变种在功能开关中专一启用了凭据采集（家族亦支持击键记录、截屏与剪贴板监听）：程序遍历逾 50 款常见软件的本地配置目录（含 Chrome、Edge、Firefox、Opera、FoxMail、Thunderbird、FileZilla、Discord 等），批量提取其中保存的 `URL`、`Login ID` 与 `Login Password` 并暂存于全局变量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取凭据经 SMTP 邮件外传

* **行为序列与强迫交互**：
  1. 核心模块将此前搜集的主机基础指纹与全部软件凭据拼接组装为电子邮件正文内容。
  2. 程序调用 .NET SMTP 客户端接口将数据外传至攻击者控制的收件箱（Snake Keylogger 家族其他变种亦支持 FTP 上传或 Telegram Bot HTTP POST 回传）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层资源拆分与位图隐写**：Loader 模块（原始文件名 `utGw.exe`）采用多层加密与混淆保护核心载荷：首先从自身资源节 `siri` 解密加载 `FGMaker.dll`，再协同内存中间模块 `Q` 与 `Gammar.dll` 读取名为 `KKki` 的 Bitmap 位图资源，将按字节拆分并加密嵌入其中的 `Tyrone.dll` 还原后通过 `Assembly.Load()` 在内存执行。
* **进程镂空与持久化隐藏**：部署模块 `Tyrone.dll` 从资源 `I7O14IyvsdO` 使用硬编码密钥 `YRDdITlYRXI` 解密出核心程序 `lfwhUWZlmFnGhDYPudAJ.exe`，通过系统计划任务建立持久化后，以 `0x08000004`（挂起且无窗口）标志创建宿主进程并结合标准进程镂空 API 链路替换内存镜像执行。
* **反分析与行为开关控制**：核心模块代码、类名与方法名经全面混淆，各功能由独立 Timer 定时驱动并受配置标志位控制；内置 IP 黑名单用于静默阻断沙箱侧的外传回连。
* **检测标识（源自 FortiGuard 报告）**：IPS 特征 `MS.Office.OLE.autolink.Code.Execution`；AV 特征包括 `MSExcel/CVE_2017_0199.DDOC!exploit`、`VBS/SnakeKeylogger.119B!tr.dldr`、`MSIL/SnakeKeylogger.FQQD!tr`、`MSIL/SnakeKeylogger.AES!tr.spy`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Deep Analysis of Snake Keylogger New Variant - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/deep-analysis-of-snake-keylogger-new-variant)
