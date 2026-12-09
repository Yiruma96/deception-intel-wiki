# [APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控

* **攻击类型**：国家背景网络间谍行动（APT）· 攻陷合法政府/企业邮箱实施“可信关系劫持”鱼叉钓鱼，结合伪装企业云盘（Egnyte）及模糊 Office 宏诱饵文档，诱导终端安装预绑定攻击者租户的合法商业远程监控与管理（RMM）工具或定制后门实现离地远控（LOTL）
* **活跃时间与地区**：至少自 2017 年持续活跃至 2026 年 2 月（Check Point 2024-07 报告与 Unit 42 2026-03 评估覆盖）：
  * 2023 年 10 月后针对以色列攻击显著激增；2024 年 2 月至 7 月 Check Point 追踪到 **50 余封**鱼叉钓鱼邮件，波及市政、航空、教育、新闻、医疗、物流等 **10 余个行业**、**数百名收件人**，覆盖以色列、沙特阿拉伯、土耳其、阿塞拜疆、印度、葡萄牙及约旦。
  * 2025 年 4 月至 2026 年 2 月 Unit 42 追踪显示，组织在全球 **15 余起**攻击中利用被控政府/企业内部邮箱绕过过滤（包括 2025 年 8 月阿曼外交部被控邮箱群发多国外交部、2025 年 11 月以色列多机构被控邮箱事件、2026 年 1 月土库曼斯坦大型电信运营商内部邮箱事件），并在 2025 年 8 月至 2026 年 2 月针对中东某国有海事与能源服务公司发起 **4 轮连续波次攻击**，目标范围扩展至以色列、匈牙利、土耳其、沙特、阿联酋、土库曼斯坦、埃及及南美洲的外交、海事、航空、金融与能源基础设施。
* **涉事软件与样本**：
  * **滥用合法 RMM 远控工具**：`Atera Agent`、`ScreenConnect`、`SimpleHelp`（攻击者预先注册租户并生成带绑定信息的 `.msi` 安装包）
  * **滥用合法文件分享与短链平台**：`Egnyte`（大量与受害机构名称对齐的子域，如 `kinneretacil.egnyte[.]com`、`salary.egnyte[.]com`、`gcare.egnyte[.]com`、`rimonnet.egnyte[.]com`、`alltrans.egnyte[.]com`、`megolan.egnyte[.]com`、`bgu.egnyte[.]com`、`fbcsoft.egnyte[.]com`、`cnsmportal.egnyte[.]com`、`alkan.egnyte[.]com`、`getter.egnyte[.]com`、`ksa1.egnyte[.]com`、`filecloud.egnyte[.]com`、`nour.egnyte[.]com`、`airpazfly.egnyte[.]com`、`cairoairport.egnyte[.]com`、`silbermintz1.egnyte[.]com`、`airpaz.egnyte[.]com`、`airpazflys.egnyte[.]com`、`fileuploadcloud.egnyte[.]com`、`downloadfile.egnyte[.]com`）、`Onehub`（`https://ws.onehub[.]com/files/bbmiio1c`、`zgov9aqy`）、`shorturl[.]at`（`/NCxJk`、`/bYqUx`）
  * **自建群发平台与发信基础设施**：Python Web 邮件投递平台（`157.20.182[.]75:5000`）；邮件伪装域名 `smartcloudcompany[.]com`、`onlinemailerservices[.]com`、`smtpcloudapp[.]com`、`softwarehosts[.]com`
  * **定制后门与木马家族**：
    * `BugSleep`（2024 年 5 月起在以色列目标中部分替代 RMM，互斥体 `"PackageManager"` / `"DocumentUpdater"`，计划任务备注 `"sample comment"`）
    * `Phoenix` / `Phoenix v4` / `Mononoke`（`novaservice.exe`）、`UDPGangster`（UDP 通道后门，`udp_3.0.pdb`）
    * `GhostBackDoor`（2026-01 假机票文档投放）
    * `Nuso` / `HTTP_VIP`（2026-02 `Consumption Report` Excel 投放的 HTTP 状态码驱动后门）
    * `LampoRAT` / `Olalampo`（Rust 编写，伪装卡巴斯基进程 `avp.exe` 与元数据 `Kaspersky`，滥用 Telegram Bot API `8398566164:AAEJbk6EOirZ_ybm4PJ-q8mOpr1RkZx1H7Q`，展示名 `Olalampo`，用户名 `stager_51_bot`，含 AI 辅助开发特征 emoji 状态输出）
    * `BlackBeard`（Rust 编写，C++ 注入器以 Process Hollowing 内存执行，注册 `.wdlp` 扩展名关联 `HKCU\Software\Classes\.wdlp` 与启动项 `Oregon.wdlp` 启动 `C:\ProgramData\WebDeepPlayer.scr`，`stratioai[.]org`）
  * **代表性 C2 与哈希（部分枚举，完整哈希见静态逆向节）**：BugSleep C2 `146.19.143[.]14`、`91.235.234[.]202`、`85.239.61[.]97`；UDPGangster C2 `64.7.198[.]12`（端口 1269/1259）；Phoenix C2 `46.101.36[.]39`；BlackBeard C2 `159.198.68[.]25`、`159.198.66[.]153`、`bootcamptg[.]org`、`codefusiontech[.]org`、`maxisteq[.]org`、`miniquest[.]org`、`Netivtech[.]org`、`nomercys.it[.]com`、`promoverse[.]org`、`reminders[.]trahum[.]org`、`screenai[.]online`、`stratioai[.]org`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：攻陷合法机构邮箱与“可信关系劫持”精准投递

* **行为序列与强迫交互**：
  1. **劫持高信誉内部/外交邮箱**：伊朗情报与安全部（MOIS）下属 MuddyWater（又称 Boggy Serpens）事先控制政府部门、外交机构或商业公司的合法电子邮件账号，使其发出的钓鱼邮件在收件端获得负垃圾邮件置信度评分（`SCL -1`），直接绕过邮件网关与反垃圾邮件过滤。攻击者亦部署自建 Web 化 Python 群发平台（`157.20.182[.]75:5000`，支持上传目标列表、自定义发件人/主题/正文、SMTP 服务器端口与附件预览及群发）。
  2. **2024 年行业定制与通用化“在线课程/研讨会”诱饵（Check Point 披露）**：
     * **2024 年 2 月—6 月多行业定向攻击**：依次袭击航空（2 月 26 日）、以色列市政当局（3 月 7—8 日，以“国际母亲节特别优惠”推销市政自动化效率软件）、教育（3 月 11 日）、新闻媒体（4 月 8 日）、医疗（4 月 9 日）与物流（6 月 6 日），共发信 50 余波、波及数百人。
     * **2024 年 6 月 5 日沙特 vs. 以色列“同模板分流”案例**：使用完全相同的英文 `"Online Courses"`（“全人教育 / 防范网络攻击”）邮件模板，分别于 `1:21 PM` 从某被控沙特企业邮箱发往沙特公司（正文直接附带指向 Egnyte 子域的链接，最终投放 **Atera RMM**），并于 `2:48 PM` 从某被控以色列企业邮箱发往以色列公司（正文引导查看 `194 KB` 的 PDF 附件 `getter.pdf`，最终投放定制后门 **BugSleep**）。
     * **阿塞拜疆目标网络研讨会诱饵**：投递阿塞拜疆语 PDF，冒充跨国企业 CASPEL 邀请参加网络安全专题在线研讨会并要求下载“研讨会软件”。
  3. **2025—2026 年外交与中东能源/海事多波次靶向攻击（Unit 42 披露）**：
     * **2025 年 8 月外交跨国渗透**：利用被控的阿曼外交部（Omani Ministry of Foreign Affairs）官方邮箱向多国驻外使馆、政府部委与国际组织发送伪装官方外交函件 `Online Seminar.FM.gov.om.doc`（以地区冲突后的“可持续和平 Sustainable Peace”研讨会邀请为饵）。
     * **2025 年 8 月—2026 年 2 月针对中东某国有海事与能源服务公司的 4 轮连续攻击**：
       * 第 1 波（2025-08-16，工程主题）：面向项目工程师投递含海底管道专业术语的模糊 Word 文档 `DPR for dredging in FreeSpan_16082025.2.doc`；
       * 第 2 波（2026-01-30，财务欺骗）：转向财务与供应链部门，投递伪造内部现金流与阿联酋迪拉姆（AED）薪资支付记录（含 `"Engineering, Construction & Marine Services"` 与 `"Payroll Payments via WPS"` 字样）的 Excel 文件 `Transaction Volumes Sheet_Filled.xls`；
       * 第 3 波（2026-01-30，个人化机票）：利用前期失陷邮箱窃取的真实差旅情报，向特定个人发送包含真实乘客姓名、航线与 `"Corporate Fare"` 舱位信息的伪造 `Air Arabia` 航班预订单 Word 文档 `Sajeev Saliha Beevi.doc`（投放 `GhostBackDoor`）；
       * 第 4 波（2026-02-11，后勤物流）：投递名为 `Consumption Report (Jan 21 2025 – Feb 20 2026).xls` 的模糊表格（投放定制 HTTP 后门 `Nuso`）。
     * **2026 年 1 月 6 日土库曼斯坦电信内部欺骗**：利用被控内部邮箱 `info@<company_name>.tm` 向员工发送主题为 `"New Cybersecurity Guidelines"` 的邮件及附件 `Cybersecurity.doc`（类似 2025 年 11 月 17 日针对以色列机构的 HR/Webinar 内部账户劫持行动）。
* **真实诱骗原话 / 界面文案**：

> **【以色列市政当局钓鱼邮件原话（Check Point 翻译自希伯来语原文）】**
> * `Subject: Special Offer: New App for Municipalities – Limited Time Only!`（"主题：特惠：市政专用新应用——限时免费！"）
> * `Dear Customer, in celebration of International Mother’s Day, we are excited to announce the launch of our latest municipal app. This innovative tool is meticulously designed to automate tasks, enhance efficiency, and ensure maximum safety in operations.`（"尊敬的客户，值此国际母亲节之际，我们很高兴宣布推出最新市政应用。该创新工具旨在自动化任务、提升效率并确保最高运行安全性。"）
> * `For today only, we are offering this app as a free download. Empower your municipality to streamline workflows and securely prepare for future tasks. Download Now`（"仅限今日，我们免费提供该应用下载。助力贵市政简化工作流程并安全筹备未来任务。立即下载"）
>
> **【2024 年 6 月 5 日沙特与以色列同源“在线课程”钓鱼邮件原话（英文原文）】**
> * `Subject: Online Courses`（"主题：在线课程"）
> * `Dear All, We offer flexible online courses to enhance career and Improving the scientific level.`（"各位好，我们提供灵活的在线课程以促进职业发展并提升学术/科学水平。"）
> * `At [...] Communications / [...] Group, we offer a holistic approach to you support, well-being, and success. We call it "Whole Human Education", and it means we'll be side-by-side with you every step of the way.`（"在……公司/集团，我们为您提供支持、福祉与成功的全面方案。我们称之为‘全人教育’，意味着我们将在每一步陪伴您左右。"）
> * `In order to facilitate and provide better services and prevent cyberattacks, we have designed a program to hold online courses.`（"为提供更优质的服务并防范网络攻击，我们设计了一项在线课程项目。"）
> * 沙特版引导点击链接：`Visit app for register and details: [...]-Communications-online-courses`（"访问应用以注册并查看详情：……"）
> * 以色列版引导查看附件：`Visit file for details.`（"请查看附件文件了解详情。"）
>
> **【阿塞拜疆 CASPEL 网络研讨会 PDF 诱饵原话（Check Point 翻译自阿塞拜疆语）】**
> * `International company CASPEL organizes an online webinar on information technologies and network solutions. The purpose of this international webinar is to prevent any cyber vandalism and build deep relationship with information technology companies in Africa and the Middle East.`（"跨国公司 CASPEL 举办信息技术与网络解决方案在线研讨会，旨在防范网络破坏行为并与非洲及中东 IT 企业建立深度合作。"）
> * `To participate in the webinar, visit the link below and download the webinar software.`（"如需参加本次研讨会，请访问下方链接并下载研讨会软件。"）

![阶段 1 实景（报告原图）：2024 年 2 月至 6 月 MuddyWater 针对航空、市政、教育、新闻、医疗与物流行业的钓鱼波次时间线](../../assets/report_screenshots/p1_perm/research-checkpoint-com-2633db9f6a_8228bed5.png)

![阶段 1 实景（报告原图）：2024 年 6 月 5 日同一“Online Courses”话术发往沙特（上，直连 Egnyte 下发 RMM）与以色列（下，附带 getter.pdf 下发 BugSleep）的对比截图](../../assets/report_screenshots/p1_perm/research-checkpoint-com-2633db9f6a_e73c3b90.png)

#### 阶段 2：诱导访问高仿企业网盘（Egnyte）或打开 PDF / 模糊 Office 文档

* **行为序列与强迫交互**：
  1. **白域网盘下载路径**：在 RMM 与 BugSleep 战役中，受害者点击邮件正文链接，或打开附件 PDF（如 `getter.pdf`）并点击其中的超链接（如 `getter-online-courses`），跳转至攻击者注册的 `*.egnyte[.]com` 合法企业文件分享子域（域名与发信伪装企业名高度吻合；部分分享页面会伪造贴近当地命名习惯的“文件所有者”姓名，如在一次针对沙特运输企业的攻击中，分享界面直接显示了前哈马斯领导人 `Khaled Mashal` 的姓名）或 `ws.onehub[.]com`，下载内含 `.msi` 安装包或加载器的 ZIP 压缩包。
  2. **模糊 Office 文档路径**：在 2025—2026 年的宏投递链中，受害者打开从内部可信邮箱收到的 `.doc` 或 `.xls` 附件后，界面显示一片模糊失真的正文图像，并在顶部或弹窗区域提示“该文档由早期版本的 Microsoft Word 或 Excel 创建，需启用宏/内容以正常查看”。
* **真实诱骗原话 / 界面文案**：

> **【以色列 `getter.pdf` 附件内嵌页面原话（Foxit PDF Reader 实拍界面）】**
> * `In order to facilitate and provide better services and prevent cyber attacks, we have designed a program to hold online courses.`（"为提供更优质的服务并防范网络攻击，我们设计了一项在线课程项目。"）
> * `Visit app for register and details:`（"访问应用以注册并查看详情："）
> * 超链接锚文本：`getter-online-courses`
>
> **【原文转述话术（模糊 Office 文档界面提示）】**
> * Unit 42 指出，大量 `.doc`/`.xls` 诱饵在打开时故意呈模糊状态，并显示提示信息声称文档是在早期版本的 Microsoft Word 或 Excel 中创建的，以此迫使收件人点击授权。

![阶段 2 实景（报告原图）：以色列目标收到的 getter.pdf 附件内容及伪装注册超链接 getter-online-courses](../../assets/report_screenshots/p1_perm/research-checkpoint-com-2633db9f6a_1ad25531.png)

#### 阶段 3：端内强迫交互——安装合法 RMM 客户端或点击“启用内容（Enable Content）”

* **行为序列与强迫交互**：
  1. **合法 RMM 远控安装分支**：受害者解压来自 Egnyte 的压缩包并运行其中的合法商业远程管理安装包（`Atera Agent`、`ScreenConnect` 或 `SimpleHelp` 的 `.msi` 安装包）。由于安装程序本身拥有官方合法数字签名且属于正常商业运维软件，终端杀毒软件通常不予拦截；安装完成后，终端自动注册并接入攻击者预先绑定的 RMM 管理后台，攻击者直接获得无阻碍的系统管理员级远程控制权。
  2. **“启用内容”解除模糊与后台静默释放分支**：在宏投递链中，受害者点击 Microsoft Office 安全警告栏上的 **`"Enable Content"`**（启用内容）按钮后，嵌入式 VBA 宏代码首先立即执行界面清理例程——删除覆盖在正文上方的模糊遮罩层，露出下方清晰可辨的业务文档或财务表格（通过即时视觉正反馈坐实文档“合法性”），与此同时在后台静默解密载荷（`UserForm1.TextBox1` 十六进制属性或旋转移位编码）、以 `.txt`/`.log` 无害扩展名落盘至 `C:\Users\Public\`（如 `novaservice.txt`），再重命名为 `.exe`（如 `novaservice.exe`）并通过 `ShellExecuteA` / `ShellExecuteEx` / WMI `Win32_Process.Create` / `CreateProcessW` 脱离 Office 父进程树启动，或由定制加载器通过 `WriteProcessMemory` + `CreateRemoteThread` 将 `BugSleep` Shellcode 注入已运行的 `msedge.exe`、`opera.exe`、`chrome.exe`、`anydesk.exe`、`Ondedrive.exe` 或 `powershell.exe` 进程空间。
* **真实诱骗原话 / 界面文案**：

> **【Office 宏解锁诱骗按钮】**
> * `"Enable Content"`（"启用内容"）

#### 阶段 4：长期隐蔽远控、人工交互侦察与多家族载荷持久化收割

* **行为序列与强迫交互**：
  1. **RMM 离地持续控机（LOTL）**：已安装 `Atera Agent`、`ScreenConnect` 或 `SimpleHelp` 的主机直接通过官方云端远控通道接受攻击者命令行执行、文件窃取及内网横向渗透（常配合 `LaZagne`、`CrackMapExec` 等公开工具）。
  2. **BugSleep 持久化与指令执行**：`BugSleep` 创建互斥体（`"PackageManager"` 或 `"DocumentUpdater"`）与同名计划任务（附带备注 `"sample comment"`），每 30 分钟触发一次；连接 C2 后发送 `[computer_name][username]` 标识并执行 11 项指令（含 `1` 上传文件、`2` 写入文件、`3` 通过 `cmd` 管道持续执行命令直至收到 `terminate`、以及管理计划任务与休眠周期等）。
  3. **UDPGangster 人工实时排查**：Unit 42 在受控测试环境中观测到，在首次 UDP 心跳建立约 12 小时后（`~07:30 CST` / 德黑兰时间 `17:00` 下班时段），操作员下发 `0x0A` 字节指令创建命名管道，并手动键入 `nslookup ad`、`ipconfig /all`、`dir C:\users`、针对具体回显用户名目录的 `dir C:\users\[REDACTED]\Desktop` 以及 `Quser` 开展人工分诊侦察。
  4. **LampoRAT / Nuso / BlackBeard 隐蔽回传与防卸载**：
     * `LampoRAT` 伪装为卡巴斯基进程 `avp.exe`，轮询 Telegram Bot `stager_51_bot` 并调用 `cmd.exe /e:ON /v:OFF /d /c <payload>` 执行回传；
     * `Nuso` 利用 HTTP 响应状态码作为控制指令（`201/204` 启动远控 Shell、`210/222` 修改心跳间隔、`350/404` 退出），并将主机名与用户名经位旋转编码放入自定义 HTTP 头 `X-Computer-Name` 与 `X-Username`；
     * `BlackBeard` 启动后扫描 `%PROGRAMDATA%` 下 15 款以上安全产品，将接收载荷落地至 `C:\ProgramData\WebDeepPlayer.scr`，并在注册表 `HKCU\Software\Classes\.wdlp` 注册自定义扩展名关联，同时在启动文件夹释放 `Oregon.wdlp` 实现开机自启，系统信息经 AES-256-GCM 加密后藏匿于 `HTTP Expires` 响应头中传输。

---

### 真实样本静态逆向与代码对抗特征

* **BugSleep 对抗与加解密细节（Check Point 披露）**：
  * **EDR 缓解策略滥用**：样本启用 `ProcessSignaturePolicy` 结构体的 `MicrosoftSignedOnly` 标志，阻止未由微软签名的第三方 DLL（含安全软件挂钩 DLL）注入自身进程；同时启用 `ProcessDynamicCodePolicy` 的 `ProhibitDynamicCode` 标志（ACG 任意代码防护），防止进程生成或篡改可执行代码以干扰 EDR 用户态 API Hook 检测。
  * **沙箱绕过与加解密缺陷**：启动时大量调用 `Sleep`；字符串与网络通信均采用“每字节加/减硬编码偏移量模 256”算法（通信报文格式 `[size_of_data][data]`，每字节加 `3` 模 `256`；加载器解密 Shellcode 偏移为 `6`），但部分早期迭代样本存在加解密方向写反（发送前误执行减 `3` 解密）、API 名漏加密以及无意义的 `C:\users\public\a.txt` 检测创建后删除等试错残留。
* **VBA 宏构建器双线演进（Unit 42 披露）**：
  * `Phoenix` 与 `UDPGangster` 两条投递线共享 VBA 构建器代码，均利用 `DSDSDSDS` 解密函数从 `UserForm1.TextBox1` 属性提取由 `4A4163` 开头的十六进制编码路径（解码为 `C:\Public\Downloads\novaservice.exe` 或 `C:\Users\Public\Documents\novaservice.exe` / `.txt`），采用 `drop-rename`（先写 `.txt`/`.log` 后改 `.exe`）并引入 `laylay` 嵌套空循环消耗超过 1 亿次 CPU 运算以触发自动化沙箱超时。
* **AI 辅助开发特征与 PDB 归因路径**：
  * `LampoRAT`（Rust）分发器在向 Telegram Bot 回传状态时使用了大模型生成 CLI 代码常见的 Emoji 标识符（`✅ CD to` 与 `❌ CD error:`），而非传统恶意代码惯用的 `[+]` / `ERROR:` ASCII 日志。
  * 典型未剥离 PDB 路径包括：`C:\Users\gangster\source\repos\udp_3.0 - Copy - Copy\x64\release_86\udp_3.0.pdb`（以色列航空目标）、`C:\Users\piper\source\repos\udp_3.0 - Copy\x64\release_86\udp_3.0.pdb`（阿塞拜疆金融目标）、`C:\Users\surge\source\repos\udp_3.0 - Copy\x64\release_86\udp_3.0.pdb`（以色列电信目标）、`C:\Users\nuso\source\repos\http_vip\http_vip\f*ckAnalyzor.pdb` / `http_last_ver\f*ckAnalyser.pdb`（Nuso）、`D:\phonix\phoenixV3\...\phoenix.pdb` 与 `C:\Users\win10\Desktop\phonix\...\phoenix.pdb`（Phoenix / BlackBeard 加载器）。
* **两份权威报告披露的关键 SHA-256 样本哈希汇总**：
  * **RMM MSI 安装包（10 个，Check Point）**：`39da7cc7c627ea4c46f75bcec79e5669236e6b43657dcad099e1b9214527670e`、`c23f17b92b13464a570f737a86c0960d5106868aaa5eac2f2bac573c3314eb0f`、`fb58c54a6d0ed24e85b213f0c487f8df05e421d7b07bd2bece3a925a855be93a`、`7e6b04e17ae273700cef4dc08349af949dbd4d3418159d607529ae31285e18f7`、`ff2ae62ba88e7068fa142bbe67d7b9398e8ae737a43cf36ace1fcf809776c909`、`e2810cca5d4b74e0fe04591743e67da483a053a8b06f3ef4a41bdabee9c48cf7`、`90f94d98386c179a1b98a1f082b0c7487b22403d8d5eb3db6828725d14392ded`、`20aaeac4dbea89b50d011e9becdf51afc1a1a1f254a5f494b80c108fd3c7f61a`、`55af6a90ac8863f27b3fcaa416a0f1e4ff02fb42aa46a7274c6b76aa000aacc2`、`f925d929602c9bae0a879bb54b08f5f387d908d4766506c880c5d29986320cf9`
  * **BugSleep（5 个，Check Point）**：`73c677dd3b264e7eb80e26e78ac9df1dba30915b5ce3b1bc1c83db52b9c6b30e`、`960d4c9e79e751be6cad470e4f8e1d3a2b11f76f47597df8619ae41c96ba5809`、`b8703744744555ad841f922995cef5dbca11da22565195d05529f5f9095fbfca`、`94278fa01900fdbfb58d2e373895c045c69c01915edc5349cd6f3e5b7130c472`、`5df724c220aed7b4878a2a557502a5cefee736406e25ca48ca11a70608f3a1c0`
  * **钓鱼文档与压缩包（Unit 42 / Check Point）**：`Online Seminar.FM.gov.om.doc`（`b2c52fde1301a3624a9ceb995f2de4112d57fcbc6a4695799aec15af4fa0a122`）、`DPR for dredging in FreeSpan_16082025.2.doc`（`2c92c7bf2d6574f9240032ec6adee738edddc2ba8d3207eb102eddf4ab963db0`）、`Cybersecurity.doc`（`f38a56b8dc0e8a581999621eef65ef497f0ac0d35e953bd94335926f00e9464f`）、`Transaction Volumes Sheet_Filled.xls`（`0ce54a5a6f061b158e3891aadd03773d0bae220b0316e84fc042a741924b3525`）、`Sajeev Saliha Beevi.doc`（`167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409`）、`Consumption Report (Jan 21 2025 – Feb 20 2026).xls`（`4d2958d93d4650fc4a70f70663fe6943e8c11d61b2824512da296e8fd84e5bb9`）
  * **核心载荷（Unit 42）**：`LampoRAT`（`81a6e6416eb7ab6ce6367c6102c031e2ae2730c3c50ab9ce0b8668fec3487848`）、`GhostBackDoor`（`8d2227f2c53d7e22a57e12c45cecdd43dbec08dbc3ab93e74e6df52cdf80548b`）、`UDPGangster`（`fc4a7eed5cb18c52265622ac39a5cef31eec101c898b4016874458d2722ec430`）、`Nuso`（`1b9e6fe4b03285b2e768c57e320d84323ac9167598395918d56a12e568b0009a`、`9c207c51c448f96eaae91241a39c8bb85e2307f2d2a99244763a53176cf4c02f`、`c91413ad7c94c0e2694862b9d671d1204873bf65576ba2cb91fbd562a4ccf79b`）、`BlackBeard`（`156b325231742a73ded4104fbde1c55ad3913d2eaf09b5194ef74c81ee3ba393`、`cc2ec568f978f328b6de112670a1b35ca1f9db377ff32cb9d313a5b2ac3c127b`、`7523e53c979692f9eecff6ec760ac3df5b47f172114286e570b6bba3b2133f58`、`0be499354dc498248d27f6d186eb3bb75a607ae4a2c0a6734c76f1a1b7b1d316`、`a2001892410e9f34ff0d02c8bc9e7c53b0bd10da58461e1e9eab26bdbf410c79`、`1bcd8d7dc7bed5873bbdd2822e84e19773a33d659b16587ca9dc6db204447a86`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New BugSleep Backdoor Deployed in Recent MuddyWater Campaigns - Check Point Research](https://research.checkpoint.com/2024/new-bugsleep-backdoor-deployed-in-recent-muddywater-campaigns)
  * [Boggy Serpens Threat Assessment - Unit 42](https://unit42.paloaltonetworks.com/boggy-serpens-threat-assessment)
