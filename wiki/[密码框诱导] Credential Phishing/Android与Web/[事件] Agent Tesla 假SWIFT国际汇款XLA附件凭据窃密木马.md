# [事件] Agent Tesla 假SWIFT国际汇款XLA附件凭据窃密木马

* **攻击类型**：商业钓鱼窃密木马（Agent Tesla .NET RAT/Infostealer）· 仿冒银行 SWIFT 汇款水单附件诱骗 · Office 历史漏洞链利用（`CVE-2017-0199` + `CVE-2017-11882`）· 进程镂空（Process Hollowing）
* **活跃时间与地区**：2024 年 5–6 月（FortiGuard Labs 于 2024 年 6 月 7 日披露，样本测试时间记录为 2024 年 5 月 17 日）· 重点面向西班牙语用户及外贸/商业收款对象（Windows 平台）
* **涉事软件与样本**：
  * **诱饵附件与漏洞文档**：`transferencia_swift_87647574684.xla`（SHA-256: `8406A1D7A33B3549DD44F551E5A68392F85B5EF9CF8F9F3DB68BD7E02D1EABA7`）、下载的恶意 RTF 文档（SHA-256: `208AF8E2754A3E55A64796B29EF3A625D89A357C59C43D0FF4D2D30E20092D74`）
  * **无文件加载器与核心载荷**：`morningdatingroses.js`（落盘于 `%AppData%\Roaming\`）、`js.jpg` 隐写提取的 .NET 加载器模块 `PROJETOAUTOMACAO.VB.Home`（SHA-256: `7230CC614270DCA79415B0CF53A666A219BEB4BEED90C85A1AC09F082AEA613B`）、Agent Tesla 32 位 .NET 主程序（SHA-256: `A1475A0042FE86E50531BB8B8182F9E27A3A61F204700F42FD26406C3BDEC862`，注入 `AddInProcess32.exe`）
  * **分发与回传通道**：`hxxps[:]//ilang[.]in/QqBbmc`、`hxxp[:]//equalizerrr[.]duckdns[.]org/eveningdatingforeveryone.js`、`hxxps[:]//paste[.]ee/d/yWWXG`、`hxxps[:]//uploaddeimagens[.]com[.]br/images/004/773/812/original/js.jpg?1713882778`、`hxxp[:]//equalizerrr[.]duckdns[.]org/droidbase64controlfire.txt`、FTP 回传服务器 `ftp[.]fosna.net`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行 SWIFT 跨境汇款凭证钓鱼邮件投递

* **行为序列与强迫交互**：
  1. 攻击者向西班牙语目标用户发送伪装成大型金融机构标准 SWIFT 转账通知的钓鱼邮件。
  2. 邮件正文以极简的商业收款口吻通知受害者「客户已按指示向其账户完成付款」，并随信附带名为 `transferencia_swift_87647574684.xla` 的伪装 Excel 加载项文档，诱导财务或收款人员双击查收汇款水单。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件正文话术（FortiGuard 报告提供的英文译文，原邮件为西班牙语）】**
> * "Good day
>   Attached is proof of payment made to your account according to your client's instructions."（您好，随信附上根据您客户指示向您账户付款的凭证。）

#### 阶段 2：Office 双漏洞链触发与多阶段脚本无文件加载

* **行为序列与强迫交互**：
  1. 受害者打开 `transferencia_swift_87647574684.xla`（OLE 格式）后，文档内嵌对象自动触发 `CVE-2017-0199` 漏洞，沿内嵌 OLE 超链接 `hxxps[:]//ilang[.]in/QqBbmc` 自动拉取远程 RTF 文档并唤起 Microsoft Word 打开。
  2. RTF 文档内含特制公式对象，利用公式编辑器（`EQNED32.EXE`）栈缓冲区溢出漏洞 `CVE-2017-11882` 劫持返回地址并执行栈上 Shellcode。
  3. Shellcode 调用 `URLDownloadToFileW()` 从 `hxxp[:]//equalizerrr[.]duckdns[.]org/eveningdatingforeveryone.js` 下载 JavaScript 文件保存为 `%AppData%\Roaming\morningdatingroses.js`，再通过 `ShellExecuteW()` 调起 `WScript.exe` 执行后退出原进程。
  4. `morningdatingroses.js` 反转字符串拼接 URL 请求 `hxxps[:]//paste[.]ee/d/yWWXG` 并执行返回的混淆脚本，解码运行 `powershell.exe`；PowerShell 从 `uploaddeimagens[.]com[.]br` 下载伪装为 `js.jpg` 的图片文件，从中提取并 Base64 解码 .NET 加载器模块直接载入内存（不落盘）。
  5. 加载器调用 `PROJETOAUTOMACAO.VB.Home.VAI()` 方法，从 `droidbase64controlfire.txt` 下载 Agent Tesla 核心载荷至内存，随后以 `CREATE_SUSPENDED`（`0x80000004`）标志挂起启动 `AddInProcess32.exe`，并实施进程镂空完成内存替换与恢复执行（本变体第二参数为 `"desativado"`，未写入自启动注册表持久化项）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：环境反分析检测与 80+ 终端软件凭据及通讯录全量采集

* **行为序列与强迫交互**：
  1. Agent Tesla 在 `AddInProcess32.exe` 内存空间运行后先执行 5 重反分析检查：调用 `CheckRemoteDebuggerPresent()`、对比 10ms 休眠前后时钟滴答数、检测进程是否加载沙箱/安全软件 DLL（`SbieDLL.dll`、`SxIn.dll`、`Sf2.dll`、`snxhk.dll`、`cmdvrt32.dll`）、通过 WMI 查询硬件制造商/型号/显卡名称以匹配 `VMware`/`VirtualBox`/`VBox` 等关键字，以及访问 `ip-api[.]com/line/?fields=hosting` 判断是否处于数据中心环境；任一项命中即终止进程。
  2. 通过检测后，木马扫描并读取 28 款 Chromium 内核浏览器（Chrome、Edge、Opera、Brave 等）配置目录中的 `Login Data` 凭据库、12 款 Mozilla 内核浏览器（Firefox、Thunderbird 等）及 6 款其他浏览器保存的账号密码。
  3. 同步从 12 款邮件客户端（Outlook、Thunderbird 等）、9 款 FTP 客户端（FileZilla、WinSCP 等）、6 款 VPN/远程桌面工具（NordVPN、OpenVPN、VNC 等）、5 款即时通讯工具（Discord、Pidgin 等）以及 MySQL Workbench、Microsoft Credentials、IDM 等共计 80 余款软件中提取已保存凭据。
  4. 针对 Thunderbird 用户额外解析配置文件下的 `global-messages-db.sqlite` 数据库，全量提取历史邮件往来联系人地址（报告指出本样本将键盘记录、屏幕截图、剪贴板与 Cookie 采集开关默认设为 `false`），并采集设备主机名、用户名、公网 IP、OS、CPU 与内存信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃密HTML报告与联系人列表经 FTP 明文配置回传

* **行为序列与强迫交互**：
  1. 不同于常见使用 HTTP POST 或 SMTP 的变体，该波次 Agent Tesla 将 FTP 服务器地址 `ftp[.]fosna.net` 与凭据以全局字符串形式硬编码在模块中。
  2. 木马通过 FTP `STOR` 指令将采集的凭据生成 HTML 报告文件 `PW_{User name-Computer name_System Date&Time}.html` 上传至攻击者服务器，并将 Thunderbird 联系人列表保存为 `Contacts_Thunderbird.txt_{User name-Computer name_System Date&Time}.txt` 一并回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键对抗与载荷投递机制**：
  * **OLE 超链接与内存加载分离**：`.xla` 文件利用 `CVE-2017-0199` 自动跳转外部 RTF，再经 `CVE-2017-11882` 触发 `EQNED32.EXE` 溢出；JS 与 PowerShell 阶段普遍采用字符串反转（`.split("").reverse().join("")`）、Base64 编码及 JPG 图床附加载荷实现中间阶段无文件化。
  * **进程镂空调用链**：.NET 加载器 `PROJETOAUTOMACAO.VB.Home.VAI()` 通过 `CreateProcessA`（`CREATE_SUSPENDED`）挂起 `AddInProcess32.exe` 后，依次调用 `GetThreadContext()`、`VirtualAllocEx()`、`WriteProcessMemory()`、`SetThreadContext()` 与 `ResumeThread()` 将高度混淆的 32 位 Agent Tesla 注入合法 .NET 宿主进程。
  * **高阶行为分类映射**：初始访问（鱼叉式钓鱼附件）、执行与防御规避（漏洞利用与进程注入/镂空）、凭据访问（浏览器与本地应用密码库窃取）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Agent Tesla Campaign Targeting Spanish-Speaking People - FortiGuard Labs](https://www.fortinet.com/blog/threat-research/new-agent-tesla-campaign-targeting-spanish-speaking-people)
