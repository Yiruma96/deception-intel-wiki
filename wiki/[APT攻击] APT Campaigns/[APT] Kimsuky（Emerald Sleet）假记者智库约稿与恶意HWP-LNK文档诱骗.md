# [APT] Kimsuky（Emerald Sleet）假记者智库约稿与恶意HWP-LNK文档诱骗

* **攻击类型**：APT 多轮社会工程学鱼叉攻击（无毒破冰建立信任 + 冒充记者/学者/智库/官员约稿与问卷投毒 + 恶意 HWP/DOCX 宏/LNK/云盘链接诱导 + 邮箱自动转发窃密）
* **活跃时间与地区**：2012 年起长期活跃（2020-10 CISA 披露、2023-06 美韩联合通告、关联本地在野样本持续捕获至 2026-06 至 2026-12） · 韩国、日本、美国及全球关注朝鲜半岛外交、核政策与制裁议题的智库、高校学者、媒体记者与政府机构 · CISA AA20-301A 披露近百个仿冒钓鱼域名（如仿 Naver、Daum、韩媒及智库域名），美韩联合通告披露 14 组真实鱼叉话术范例并悬赏最高 500 万美元征集相关情报
* **涉事软件与样本**：
  * **攻击组织与别名**：朝鲜侦察总局（RGB）下属网络间谍组织 Kimsuky（又名 Emerald Sleet、Thallium、APT43、Velvet Chollima、Black Banshee；美政府代号 HIDDEN COBRA）
  * **核心诱饵与载体**：无附件破冰邮件（如 `"Skype Interview requests of [Redacted TV Show] in Seoul"`）、带恶意宏的 `.docx` 问卷/协议文档、武器化 `.hwp`（Hangul Word Processor）文档、`.lnk` 快捷方式及 `.lnk`+PDF/HWP 多态文档、`password.txt` 配合加密压缩包、Google Drive / Microsoft OneDrive 云盘恶意链接、仿冒门户登录页（Naver、Daum、Gmail、Outlook）及恶意 Chrome 网上应用店扩展
  * **核心恶意软件与利用工具**：`BabyShark`（VBS/HTA 远控木马，经 `mshta.exe` 加载）、`GREASE`（2018-05 STOLEN PENCIL 行动中用于新增管理员账号并开启 RDP）、`MECHANICAL`（PowerShell 键盘记录器兼挖矿脚本，写入 `%userprofile%\appdata\roaming\apach.{txt,log}`）、HWP 文件关联劫持窃密模块、基于 Metasploit `Win7Elevate` 的 `explorer.exe` DLL 注入器、`ProcDump`、Nirsoft `SniffPass`、魔改 `PHProxy`、魔改 `TeamViewer` 5.0.9104（`vcmon.exe` / `netsvcs.exe`，服务名 `Remote Access Service`）及 macOS Python 植入体（`filedown.php`）
  * **代表性钓鱼与 C2 域名**：`login.bignaver[.]com`、`nytimes.onekma[.]com`、`beyondparallel.sslport[.]work`、`comment.poulsen[.]work`、`myaccounts.gmail.kr-infos[.]com`、`intranet.ohchr.account-protect[.]work`、`login.daum.kcrct[.]ml`、`login.outlook.kcrct[.]ml`、`sankei.sslport[.]work`、`eastsea.or[.]kr` 等（完整列表见 CISA AA20-301A）
  * **关联本地样本（SHA-256）**：`56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5`（`Shadows of BlackwoodHotel.pdf.lnk`，`Kimsuky-LNKPDF-Polyglot`）、`dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00`（`ynteok4g.idw.ps1`，`Kimsuky-DualCaesar-PS1`）、`62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63`（`국세환급금지급통지서.lnk`，`Kimsuky-LNK`）、`18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55`（`ATTACH_83920174.lnk`，`Kimsuky-LNK`），均归档于 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与无毒破冰（情报踩点与多身份伪装建联）

* **行为序列与强迫交互**：
  1. Kimsuky 先利用公开信息或先前攻陷的政策专家邮箱（搜刮邮件签名、通讯录、历史往来会话与日程安排）筛选高价值目标，涵盖韩、日、美智库学者、高校教授、新闻记者及涉朝事务政府雇员。
  2. 攻击者注册与真实记者、学者或媒体极度相似的仿冒域名邮箱（如用 `@XYZkoreas.news` 仿冒 `@XYZnews.com`，或仿冒大学名录姓名微调拼写），甚至动用已被盗用的专家账号直接发信或创建第二邮箱跟进。
  3. **首轮邮件通常完全不含任何恶意附件或链接**：攻击者冒充记者邀约 Skype 电视节目访谈、冒充智库研究员征求政策短评、或冒充高校教授/政府秘书邀请撰写约稿、参与有偿问卷调查（开价 `300,000` 韩元或 `480` 美元稿酬）。若目标未回复，攻击者会在 `2–3` 天内持续追发提醒；部分变体采用「双角色配合」（A 角色破冰、B 角色跟进或「转发/重发」受信任第三方邮件）。
* **真实诱骗原话 / 界面文案**：

> **【媒体访谈破冰邮件主题与话术（CISA AA20-301A / 美韩联合通告 Sample 1 & 2）】**
> * `"Skype Interview requests of [Redacted TV Show] in Seoul"`（首尔 [某电视节目] Skype 采访邀约）
> * `"Greetings, My name is < name of writer >, and I am a writer for < name of legitimate Korean journal program >. I am writing to you today because I am currently preparing for a program related to North Korean issues. Professor < name of professor > of < actual Korean university >, whom I contacted earlier, recommended you as an expert on this issue. I would be grateful if you could spare some time to answer a few questions."`（您好，我是 <韩国知名节目名称> 的撰稿人 <撰稿人姓名>。今天写信是因为我正在筹备一档涉朝议题节目，此前联系过的 <真实韩国大学> 的 <教授姓名> 教授向我推荐您是该领域的专家。若您能抽空回答几个问题，我将不胜感激。）
> * `"I hope you've been well! This is < name of real journalist > with < legitimate U.S. news organization >. North Korea Fires Powerful Missile on 4 Oct using Old Playbook in a New Worlds... 1) Would Pyongyang conduct its next nuclear test soon after China’s Communist Party Congress in mid-October? ... I would be very grateful if you could send me your answers within 5 days."`（希望您一切安好！我是 <美国正规媒体> 的 <真实记者姓名>……1）平壤是否会在10月中旬中共二十大后不久进行下一次核试验？……如能在5天内发来您的回复，我将非常感谢。）
>
> **【有偿学术调研与智库征稿诱饵（美韩联合通告 Sample 3, 5, 6）】**
> * `"Our goal is to find ways to resolve North Korean nuclear issues and achieve denuclearization on the Korean Peninsula. Rest assured that all answers will be kept confidential and used solely for research purpose. As a token of appreciation, we would like to offer 300,000 won to those who participate in the survey. If you’re interested in participating, please reply to this message, and we will send you the survey questionnaire."`（我们的目标是探索解决朝核问题与实现韩半岛无核化的途径。请放心，所有回答都将严格保密并仅用于研究目的。为表谢意，我们将向参与调研者提供 30 万韩元报酬。如果您有意参与，请回复此邮件，我们将发送调查问卷。）
> * `"Your earlier article caught my attention, and I found myself nodding in agreement with each sentence. That is why I feel confident in asking for your opinion."`（您此前的文章引起了我的注意，我逐句阅读并深表认同，因此非常期待能征求您的意见。）
> * `"On behalf of < another think tank >, it is my pleasure to invite you to write a 1,200-word piece on the recent NK's provocation... We can provide you with a small honorarium of around USD 480.00."`（谨代表 <某智库>，荣幸邀请您就近期朝鲜挑衅行动撰写一篇 1200 字的评论文章……我们可提供约 480 美元的微薄稿酬。）

#### 阶段 2：诱导进入与投递（回复后投喂加密文档、云盘链接或伪冒政务/安全警报）

* **行为序列与强迫交互**：
  1. 一旦目标学者或记者回复同意受访、参与调研或发表评论，Kimsuky 随即在 `RE: RE:` 跟进邮件中投递真正武器化的载荷：包括附带恶意宏的 Word 问卷（`questionnaire.docx`）、`PersonalInformationUsageAgreement` 稿酬/讲课费结算表（诱导同时填写身份证号与银行账号）、`.hwp` 韩文文档、`Shadows of BlackwoodHotel.pdf.lnk` 等多态 `.lnk` 快捷方式，或上传至 Google Drive / Microsoft OneDrive 的外链文档。
  2. 为绕过邮件网关扫描，附件常设解压密码，有时直接明文附在正文，有时另附 `password.txt` 文件。
  3. 对未走约稿路线的目标，Kimsuky 亦直接使用执法/国安协查或门户账号异常冻结话术制造紧迫感：冒充调查人员指控有人利用目标邮箱在 YouTube 发布违反《国家安全法》或诽谤脱北者的视频，要求 24 小时内提交 MAC 地址或运行 `<check tool.zip>`；或冒充 Naver/Daum 管理员发送「华盛顿 IP 异常登录/账号涉嫌欺诈注册/密码已泄露」警报，诱导点击链接进入高仿门户登录页。
* **真实诱骗原话 / 界面文案**：

> **【约稿/报酬跟进投毒邮件（美韩联合通告 Sample 1, 3, 4, 5, 6, 7）】**
> * `"As promised, I am sending you a questionnaire. It would be greatly appreciated if you could answer each question in 4-5 sentences. Thank you for your cooperation. @ attached file: [< name of legitimate Korean journal program >] questionnaire.docx"`（如约向您发送调查问卷，烦请每题作答 4 至 5 句，感谢配合。附件：[节目名] questionnaire.docx）
> * `"We will send you a document form for payment, which includes a personal information usage agreement. If possible, please fill out your affiliation, name, ID number, bank account, and signature, and attach copies of your bankbook and ID card... P.S. The attached document is password-protected, and I will send you the password in a ‘password.txt file’"`（我们将向您发送含个人信息使用同意书的付款表格。如方便请填写单位、姓名、身份证号、银行账号并签名，附存折与身份证复印件……附注：附件已设密码保护，密码将通过 password.txt 文件发送。）
> * `"Sorry for my late response because of the Profs busy time and thanks so much for replying me your kind answers. I did confer with <legitimate U.S. University Professor >about it and modified a bit. Please find the link below and let me know if you have the different opinions. https: < malicious drive link > PWD: < redacted >"`（抱歉因教授事务繁忙回复较晚，非常感谢您友善的回答。我已与 <美国高校教授> 商议并略作修改，请查看下方链接并告知您是否有不同意见。）
> * `"To ensure security in the face of increasing hacking activity, we have set a password (< password string >) for the attached file."`（鉴于黑客活动日趋频繁，为确保安全，我们为附件设置了密码。）
> * `"Additionally, we would greatly appreciate it if you could fill out the attached form and send it back to us. This will serve as an evidence document for the speaking fee payment procedure. Password: < redacted >"`（此外，如能填写附件表格并回传将不胜感激，该表将作为演讲酬金支付流程的凭证文件。）
>
> **【冒充执法机关与门户安全警报话术（美韩联合通告 Sample 8, 9, 14）】**
> * `"I’m writing to inform you that someone has published content on YouTube using your email account that violates the National Security Law... 1. Provide us with your computer media access control address (MAC address) and Ethernet hardware address... 2. If you cannot locate these addresses in your computer system, please run the program below and send us the resulting document: <check tool.zip> 3) Please respond to this email within 24 hours and delete it immediately after sending your reply."`（特此通知，有人使用您的电子邮箱账号在 YouTube 发布了违反《国家安全法》的内容……1. 请提供您电脑的 MAC 地址与以太网硬件地址；2. 若无法在系统中查到，请运行以下程序并回传生成文档：<check tool.zip>；3. 请于 24 小时内回复本邮件并在回复后立即删除。）
> * `"Your Password for < legitimate portal site > Account Has Been Compromised. We regret to inform you that we have detected an attempt to log into your account from an unauthorized application... Please note that if you fail to change your password, we may have to permanently delete or close your account in accordance with our security policy."`（您的 <正规门户网站> 账号密码已泄露。我们检测到未经授权的应用程序尝试登录您的账号……请注意，若您未能及时更改密码，我们可能依据安全政策永久删除或关闭您的账号。）

#### 阶段 3：端内强迫交互与执行触发（启用宏、安装伪装扩展或双击多态 LNK）

* **行为序列与强迫交互**：
  1. 受害者下载附件或访问云盘链接后，恶意文档通过提示必须点击「启用宏（`Enable Macros`）」才能查看完整内容，诱导解除 Office 安全限制。
  2. 在浏览器钓鱼分支中，恶意站点先展示一份无法正常查看的良性 PDF 占位页，再将受害者重定向至 Google Chrome 官方应用商店安装恶意扩展（该扩展利用被盗 Google+ 账号刷出五星好评掩护，安装后从第三方站点拉取 `jQuery.js` 窃取 Cookie 与密码）。
  3. 在 LNK/HWP 多态分支中，受害者双击伪装为评审文稿（`Shadows of BlackwoodHotel.pdf.lnk`）、国税退税通知（`국세환급금지급통지서.lnk`）或普通附件（`ATTACH_83920174.lnk`）的快捷方式，前台展示正常诱饵 PDF/HWP 文档属性或文件，后台无声拉起 `mshta.exe`、`conhost.exe --headless` 或 `powershell.exe` 执行解码载荷。
* **真实诱骗原话 / 界面文案**：

> **【文档内提示与假扩展评价特征（美韩联合通告 / CISA AA20-301A）】**
> * 文档界面要求受害者点击 `"Enable Macros"`（启用宏）方能浏览加密/受保护文档正文。
> * 钓鱼网站展示无法打开的 PDF 预览，随后跳转 Chrome Web Store 引导安装携带五星虚假好评的恶意浏览器扩展。

#### 阶段 4：窃密、持久化、横向掩护与采访取消收尾

* **行为序列与强迫交互**：
  1. **执行与驻留**：`mshta.exe` 下载并执行远程 `.hta` 文件以释放并解码 `BabyShark`（VBS），写入注册表 `Run` 自启动键；或利用 Metasploit `Win7Elevate` 绕过 UAC 向 `explorer.exe` 注入 DLL（解密释放至临时目录如 `dfe8b437dd7c417a6d.tmp`）、创建 `Remote Access Service`（运行 `vcmon.exe` 并将 Windows 防火墙及安全中心注册表归零，随后加载含预置 `SecurityPasswordAES` 哈希的魔改 `TeamViewer` 5.0.9104 `netsvcs.exe`）。
  2. **HWP 劫持与全量窃密**：HWP 窃密模块篡改系统默认文件关联，使每次打开 `.hwp` 文档时先由恶意程序读取并通过邮件外传全文再交由正版 Hancom HWP 打开；同时配合 `MECHANICAL`（PowerShell 键盘记录与挖矿）、`ProcDump` 内存转储、Nirsoft `SniffPass` 嗅探及邮件系统 `C:\Program Files\Common Files\System\Ole DB\msolui80.inc` / `C:\WINDOWS\setup.log` 键录收集。
  3. **邮箱控制与掩护收尾**：一旦攻陷目标网页邮箱，Kimsuky 立即配置**静默自动转发规则**将所有收件副本转发至攻击者邮箱；部分案例中，攻击者在目标设备感染完成后仍继续发送「感谢回信」邮件保持沟通，并在原定采访日期临近时发送邮件**取消采访**，防止目标起疑并掩盖长达数周的潜伏期。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（CISA AA20-301A / 美韩联合通告）】**
> * 当原定采访日期临近时，Kimsuky 发送邮件取消采访（`"When the date of the interview drew near, Kimsuky sent an email canceling the interview."`）；即便在窃取账号并植入恶意软件后，仍会继续发送「感谢」或「已完成修改并准备一周内上线」的跟进邮件稳住受害者（`"We're planning to upload it on our website within a week after final review."`）。

---

### 真实样本静态逆向与代码对抗特征

* **CISA AA20-301A 披露机制与主机痕迹**：
  * **鱼叉邮件生成器界面字段（美韩联合通告披露工具截图文字）**：包含 `Subject`、`Recipient Address`、`Sender Address`、`Sender Name`、`Date and Time`、`Destination Link`、`Creator Name` 以及提示 `Caution: Check input settings for errors. Input Settings – Set specific input.`。
  * **恶意组件与主机落地路径**：
    * `BabyShark`：`mshta.exe` 下载执行 HTA -> 释放 VBS -> 注册表 `Run` 键持久化 -> `ProcDump` 转储高 CPU 进程至 Word 文档。
    * `MECHANICAL`：记录键击至 `%userprofile%\appdata\roaming\apach.{txt,log}` 兼作门罗币等加密货币挖矿。
    * 传统键盘记录与目录探测落地路径：`C:\WINDOWS\msdatl3.inc`、`C:\Program Files\Common Files\System\Ole DB\msolui80.inc`、`C:\WINDOWS\setup.log`；外传前以 MD5 生成 RC4 密钥或随机 117 字节缓冲区并用 1120 位 RSA 公钥加密暂存于 `C:\Program Files\Common Files\System\Ole DB\`。
    * 魔改 `TeamViewer` 5.0.9104：注册表篡改 `SecurityPasswordAES` 写入预置口令哈希，配合 `vcmon.exe` 禁用防火墙与 Windows Security Center。
    * 涉案受损域名 WebShell 常包含 `"Dinosaur"` 字样标记；macOS 针对性 Python 后门通过 `filedown.php` 按 C2 参数下发模块。
* **关联本地实样逆向实证（实盘字节核验）**：
  * **`Shadows of BlackwoodHotel.pdf.lnk`（`56a90f24...`，`94,489` B）**：标准 ShellLink 头（`4c000000`）内嵌大段 PowerShell 与 `New-Object Microsoft.PowerShell...` 逻辑，采用格式化字符串分片拼接下载端点（如 `'http','://','c','h[.]100','0','1mb'`）；报告同时披露其在 `.lnk` 尾部夹带 `/ObjStm /FlateDecode` PDF 掩护体与 `New-ScheduledTaskAction -Execute ('{0}{1}{2}{3}{4}' -f 'ws','crip','t','.ex','e')` 拆词计划任务。
  * **`ynteok4g.idw.ps1`（`dfef3646...`，`40,134` B）**：全明文 PowerShell 侦察与加载器，同脚本内混用 `+19` 与 `+22` 双偏移凯撒解码（`ToCharArray()|%{$c=[int]$_;...($c-97+19)%26}`），解码并拼接 `vmtoolsd`、`vboxservice`、`vmwaretray` 等反虚拟机进程检测串，尾部携带移位浏览器 UA、`-WebSession` 调用与分片 URL（`hxxp://','uni[.]sit','e[.]j','e'`）。
  * **`국세환급금지급통지서.lnk`（`62fd766e...`，`8,607` B）**：目标路径指向 `C:\WINDOWS\System32\conhost.exe`，命令行以 `conhost.exe --headless cmd /c powershell -command $KMWSDKMOg='<多层十六进制串>'` 隐藏控制台执行；多层十六进制解码后显露 `DownloadString(`、`System.Net.Web`、`set-content`、`-ExecutionPolicy Bypass`、`-File`、`-w[indowstyle]` 及 `$env:userdomain`/`$env:username` 环境参数化回传路径。
  * **`ATTACH_83920174.lnk`（`18e8b4e0...`，`8,914,686` B）**：体积膨胀至 8.91 MB（常规 `.lnk` 的约 4000 倍）以逃避体积敏感网关检测；目标路径明文为 `%windir%\system32\WindowsPowerShell\v1.0\powershell.exe`，体内部署大段空格分隔数值偏移编码序列 `$VIUSBvejbawf = "139 39 43 39 32 70 26 38 ..."`，并混杂 `CType: Hangul Document`、`Size: 2.84 KB`、`Date modified: 10/20/2023 11:23` 等伪装韩文 HWP 文档属性字符串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [North Korean Advanced Persistent Threat Focus: Kimsuky - CISA AA20-301A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-301a)
  * [North Korea Using Social Engineering to Enable Hacking of Think Tanks, Academia, and Media - US/ROK Joint CSA](https://media.defense.gov/2023/Jun/01/2003234055/-1/-1/0/JOINT_CSA_DPRK_SOCIAL_ENGINEERING.PDF)
* **真实下载样本**：
  * [MalwareBazaar: 56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5](https://bazaar.abuse.ch/sample/56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5/) | SHA-256: `56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5` (`Shadows of BlackwoodHotel.pdf.lnk`, `Kimsuky-LNKPDF-Polyglot`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNKPDF-Polyglot_56a90f247ccf_56a90f247ccffb63543d99a659f9517edde587f6e85752c82a9919e325de3ee5.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNKPDF-Polyglot_56a90f247ccffb63.lnk`
  * [MalwareBazaar: dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00](https://bazaar.abuse.ch/sample/dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00/) | SHA-256: `dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00` (`ynteok4g.idw.ps1`, `Kimsuky-DualCaesar-PS1`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-DualCaesar-PS1_dfef36469751_dfef36469751fbd84b2009a869a05ea71f1b4c3f808ace18d405a15c8d17ae00.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-DualCaesar-PS1_dfef36469751fbd8.ps1`
  * [MalwareBazaar: 62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63](https://bazaar.abuse.ch/sample/62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63/) | SHA-256: `62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63` (`국세환급금지급통지서.lnk`, `Kimsuky-LNK`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_62fd766e66c1_62fd766e66c120dde5a468210c581d54498b119bf5edffcc50d477f36c69dd63.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_62fd766e66c120dd.lnk`
  * [MalwareBazaar: 18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55](https://bazaar.abuse.ch/sample/18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55/) | SHA-256: `18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55` (`ATTACH_83920174.lnk`, `Kimsuky-LNK`) | 本地归档: `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky-LNK_18e8b4e09db3_18e8b4e09db3559593703bba7941b5c7e0eaa67dd0c26fdf4e7823fb29d14e55.zip` ; `样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky-LNK_18e8b4e09db35595.lnk`
