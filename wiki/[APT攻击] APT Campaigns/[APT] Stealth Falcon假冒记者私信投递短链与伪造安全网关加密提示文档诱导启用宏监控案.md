# [APT] Stealth Falcon假冒记者私信投递短链与伪造安全网关加密提示文档诱导启用宏监控案

* **攻击类型**：APT 社会工程鱼叉式钓鱼（Spearphishing Link & Attachment）· 假冒记者与非政府组织（NGO）社交私信诱骗 · 恶意短链浏览器/杀软侧写（`aax.me`）· 伪造安全网关/加密软件提示图的武器化 Office 宏文档（`.docm`）· PowerShell 持久化远控与凭据窃密
* **活跃时间与地区**：2012 年 1 月 – 2016 年 5 月（Citizen Lab 于 2016 年 5 月披露；`right2fight.docm` 投递时间为 2015 年 11 月 24 日，另有一份变体于 2016 年 5 月现身 VirusTotal） · 中东阿联酋（UAE）异见人士、维权律师、学者与卡塔尔公民，以及英国伦敦相关记者 · 披露 402 条非广告 `aax.me` 诱饵短链（其中 73% 即 292 条聚焦阿联酋议题）、57 条触发端侧侧写脚本的短链、31 条公开推文（针对 27 个账号中的 30 次投递，其中 24 人明显关联阿联酋，至少 6 人事后被捕或被缺席定罪）；二阶段后门关联 67 个活跃（及 30 个历史）C2 IP 与 69 个域名，一阶段关联 14 个活跃 IP 与 11 个域名
* **涉事软件与样本**：
  * **假冒身份与诱饵载体**：虚构人权组织 `"Human Rights: The Right to Fight"`（盗用二战非裔美国人历史展览 Logo）、虚构英国记者 `"Andrew Dwight"`（Twitter `@Dwight389`）、Twitter 账号 `@a7rarelemarat`、`@FreeUAE2012`、`@um_zainab123`、Instagram 账号 `@al7ruae2014`（关联域名 `al7ruae2014.com`）；受密码保护的 ownCloud 分享链接（密码 `right2fight`）；伪装加密文件托管站 `velocityfiles.com` 与伪造反对派论坛 `call4uaefreedom.com/vb` / `uaefreedom.com`
  * **恶意短链与测绘脚本**：自定义恶意短链平台 `aax.me`（内含隐藏 iframe `redirect.php` 与探测脚本 `redirect.js`，辅以 `goo.gl` 二次套壳隐藏 `aax.me` 域名）
  * **武器化宏文档与伪造安全横幅**：
    * `right2fight.docm`（MD5 `80e8ef78b9e28015cde4205aaa65da97`、SHA-1 `f25466e4820404c817eaf75818b7177891735886`、SHA-256 `5a372b45285fe6f3df3ba277ee2de55d4a30fc8ef05de729cf464103632db40f`，内嵌伪造 `proofpoint` 加密保护提示图）
    * `message_032456944343.docm`（MD5 `87e1df6f36b96b56186444e37e2a1ef5`、SHA-1 `1c3757006f972ca957d925accf8bbb3023550d1b`、SHA-256 `4320204d577ef8b939115d16110e97ff04cb4f7d1e77ba5ce011d43f74abc7be`，伪称使用 `WordSecure` 加密）
  * **落地后门与窃密载荷**：`IEWebCache.vbs`（注册每小时执行的计划任务 `"IE Web Cache"`）、定制 PowerShell 远控后门、凭据窃密脚本 `OracleJavaUpdater.ps1`（部分 IE 密码提取代码复用自开源 `QuasarRAT`）
  * **C2 与相关基础设施**：Stage 1 `adhostingcache.com`（IP `95.215.44.37`，2015-11-30 删除后于 2015-12-03 改注册 `adhostingcaches.com`）、`optimizedimghosting.com`、`simpleadbanners.com`、`clickstatistic.com`、`bestairlinepricetags.com`、`fasttravelclearance.com`；Stage 2 `incapsulawebcache.com`、`edgecacheimagehosting.com`、`airlineadverts.com`、`ministrynewschannel.com`、`ministrynewsinfo.com`、`yeastarr.com`、`amnkeysvc.com`、`amnkeysvcs.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒记者、人权小组与异见同伴多轮接触建立信任

* **行为序列与强迫交互**：
  1. **案例 1（2013 年 12 月，假冒英国记者 `Andrew Dwight` 接触《Middle East Eye》记者 Rori Donaghy）**：攻击者使用虚构记者账号 `@Dwight389` 及同名邮箱联系长期报道阿联酋人权与政府泄密邮件的英国记者 Rori Donaghy，称正在撰写一本关于中东表面非威权政权人权状况的书籍，希望在书中引用 Donaghy 的文章并附带经 `goo.gl/60HAqJ` 跳转至 `aax.me/0b152` 的链接（最终指向 Donaghy 本人于 2013 年发表的《赫芬顿邮报》博文）。Donaghy 回复愿在英国面谈后，对方数周后再度来信称自己在纽约上州滑雪度假刚归、为贴近出版商而在美国赶稿，并顺势打听瑞士/瑞典人权机构 Al Karama 及其线人渠道。
  2. **案例 2（2012–2014 年，Twitter/Instagram 公开与私信诱捕阿联酋及卡塔尔批评人士）**：同一虚构记者 `@Dwight389` 与 `@a7rarelemarat`、`@FreeUAE2012` 等账号在 Twitter 公开点名发送嵌套 `goo.gl` 与 `aax.me` 短链，波及阿联酋博主 Obaid Yousef Al-Zaabi（`@bukhaledobaid`）、迪拜英国大学副校长 Abdullah Al-Shamsi 教授（`@shamsiuae58`）、卡塔尔网民（`@northsniper`）及活动人士 Ahmed Mansoor 等。其中 2012 年 12 月 14 日 `@WeldBudhabi` 账号被当局控制期间还曾私信向阿联酋活动人士发送指向 `a7rarelemarat.com` 的链接；`@FreeUAE2012` 曾于 2012 年 10 月向 Ahmed Mansoor 发送 Tor Metrics 截图试图说服其相信 Tor Browser 会记录用户隐私数据；Instagram 账号 `@al7ruae2014` 则私信联系 `UAE94` 案在押人员家属套取信息。
  3. **案例 3（2015 年 11 月，虚构人权组织 `"The Right to Fight"` 邀请 Donaghy 加入专家组）**：2015 年 11 月，攻击者向 Donaghy 发送英文邮件，自称正在筹建“中东人权专家委员会”，正式邀请其申请加入，并要求其就一篇评论英国首相戴维·卡梅伦中东政策的半岛电视台文章（实际附带恶意侧写短链 `http://aax.me/d0dde`）回复看法。
* **真实诱骗原话 / 界面文案**：

> **【2013 年 12 月假记者邮件原文（Andrew Dwight 首封来信）】**
> * Subject: `"FW: Correspondence Request"`
> * `"Greetings Mr. Donaghy, I have been trying to reach you for comment and I am hoping that this e-mail reaches the intended recipient. My name is Andrew Dwight and I am currently writing a book about my experiences in the Middle East. My focus is on human factors and rights issues in seemingly non-authoritarian regimes (that are, in reality, anything but). I was hoping that I might correspond with you and reference some of your work, specifically this piece (http://goo.gl/60HAqJ), for the book. I’m quite impressed with the way you articulate this complex issue for the masses, and hope to have a similar impact with my book. Happy New Year, Andrew"`（“Donaghy 先生您好，我一直在尝试联系您获取评论……我叫 Andrew Dwight，目前正在撰写一本关于我在中东经历的书……希望能与您通信并在书中引用您的一些作品，特别是这篇（`http://goo.gl/60HAqJ`）……”）
>
> **【2013 年假记者二轮跟进回复原文】**
> * Subject: `"RE: Correspondence Request"`
> * `"Hello Rori, Happy New Year! I apologize for the delay in getting back to you. I was on a ski holiday in upstate New York for the New Year and just returned to my current accommodations in the city. ... I am currently situated in the US. while I complete my book to be closer to my publisher and editor. ... Have you heard of a Swedish organization named Al Karama? ... I have spoken to one of their junior editors and I am hoping to obtain input from some of their sources as well."`（“Rori 你好，新年快乐！抱歉延迟回复，我元旦去纽约上州滑雪度假刚返回住处……目前在美国完成书稿以便离出版商和编辑更近……你听说过一家名为 Al Karama 的瑞典组织吗？……我已和他们的一位初级编辑聊过，也希望能从他们的一些消息源获取信息。”）
>
> **【2015 年 11 月人权专家组邀约邮件原文】**
> * Subject: `"Current Situation of Human Rights in the Middle East"`
> * `"Mr. Donaghy, We are currently organizing a panel of experts on Human Rights in the Middle East. We would like to formally invite you to apply to be a member of the panel by responding to this email. You should include your thoughts and opinions in response to the following article about what more David Cameron can be doing to help aid the Middle East. http://aax.me/d0dde Thank you. We look forward to hearing back from you, Human Rights: The Right to Fight"`（“Donaghy 先生，我们目前正在筹组一个中东人权专家小组。诚挚邀请您通过回复本邮件申请成为小组成员。请在回复中附上您对以下关于戴维·卡梅伦还能为援助中东做些什么的文章的看法与观点。`http://aax.me/d0dde`……”）

#### 阶段 2：点击 `aax.me` 短链触发静默端侧测绘，并通过加密网盘绕过邮箱拦截投递武器化文档

* **行为序列与强迫交互**：
  1. 当目标点击阶段 1 邮件中的 `http://aax.me/d0dde` 短链后，网页显示 `"Loading the website: ... This may take a few seconds."`，同时在页面内加载隐藏的 1×1 像素 `iframe`（`http://aax.me/redirect.php` -> `redirect.js`），静默采集目标浏览器的插件清单、IE ActiveX 组件（Flash/Java/Office 版本）、屏幕尺寸、时区，并尝试利用旧版 Tor Browser 的安装路径信息泄露漏洞对匿名用户去匿名化，同时通过向 `127.0.0.1` 特定端口发起 `XMLHttpRequest` 计时旁路探测受害机安装的杀毒软件（Avast、Avira、ESET、Kaspersky、Trend Micro、McAfee），20 秒后再重定向至半岛电视台网页。
  2. Donaghy 按 Citizen Lab 指引回信索要机构资料后，攻击者在第二封邮件中附上武器化 `.docm` 文档，并声称为了保护附件内容而“必须启用宏安全保护”。
  3. 该附件被 Donaghy 邮箱防护程序识别为恶意文件而拦截后，Citizen Lab 指导其再度回信请求更换方式发送。攻击者随即发来第三封邮件，为附件投递失败致歉，转而提供经 `http://aax.me/a6faa` 302 跳转至 ownCloud 的受密码保护下载链接（`https://cloud.openmailbox.org/index.php/s/ujDNWMmg8pdG3AL/authenticate`），并在邮件正文中直接给出解锁密码 `right2fight`，成功引导下载 `right2fight.docm`。
* **真实诱骗原话 / 界面文案**：

> **【短链过渡页界面文案】**
> * `"Loading the website: http://www.aljazeera.com/indepth/opinion/2015/11/british-pm-middle-east-human-rights-151103070038237.html. This may take a few seconds."`（“正在加载网站：……这可能需要几秒钟。”）
>
> **【第二轮随附件投递邮件原文】**
> * `"Mr. Donaghy, Thank you for getting back to us. We are very interested in you joining our panel. The information you requested is in the attached document. In order to protect the content of the attachment we had to add macro enabled security. Please enable macros in order to read the provided information about our organization. We hope you will consider joining us. Thank you."`（“Donaghy 先生，感谢您的回复……您所请求的资料位于附件文档中。为保护附件内容，我们不得不添加了需要启用宏的安全保护。请启用宏以阅读关于我们组织的资料。”）
>
> **【第三轮改用带密网盘链接绕过拦截邮件原文】**
> * `"Mr. Donaghy, We apologize for having problems with our attachment. Please follow this link to download our organizational information. http://aax.me/a6faa The link has been password protected. The password is: right2fight In order to protect the content of the attachment we also had to add macro enabled security. Please enable macros in order to read the provided information about our organization."`（“Donaghy 先生，抱歉我们的附件出现问题。请点击此链接下载我们的组织资料：`http://aax.me/a6faa`。该链接已设密码保护，密码为：`right2fight`。为保护附件内容，我们同样不得不添加了需要启用宏的安全保护。请启用宏以阅读关于我们组织的资料。”）

#### 阶段 3：文档内嵌伪造 Proofpoint / WordSecure 安全提示横幅诱导点击“启用宏”

* **行为序列与强迫交互**：
  1. 在 `right2fight.docm` 案例中，目标打开 Word 文档后，正文首页并不显示机构介绍，而是赫然呈现一张冒充知名 Office 365 邮件安全厂商 `"proofpoint"` 的提示图，宣称文档已受加密保护，要求用户点击 Office 顶部的“启用内容/启用宏”以继续浏览。若用户启用宏，文档画面随即切换为虚构机构 `"The Right To Fight"` 的简介页面，并再次催促目标打开初始邮件中的链接（即阶段 2 的 `aax.me/d0dde`）。
  2. 在 2016 年 5 月现身 VirusTotal 的同类变体 `message_032456944343.docm` 中，诱饵文档改用伪造加密软件 `"WordSecure"`（宣称 HIPAA 级安全文件共享方案）的障眼法，在正文显示一行疑似编码出错或受保护的英文提示语，诱导收件人启用宏以“解锁/正确解码文档”。
* **真实诱骗原话 / 界面文案**：

> **【`right2fight.docm` 伪造 Proofpoint 安全横幅图片原文】**
> * `"This Document Is Secured"` / `"Please enable macros to continue."`（“此文档已受安全保护” / “请启用宏以继续。”）
>
> **【`message_032456944343.docm` 伪造 WordSecure 提示正文原文】**
> * `"MESSAGE_ERROR: 0E684AD042_(LANGUAGE NOT SUPPORTED)"`（“消息错误：0E684AD042_（不支持的语言）”）

#### 阶段 4：宏执行多阶段 PowerShell 建立每小时持久化后门并窃取浏览器/系统凭据

* **行为序列与强迫交互**：
  1. 一旦用户点击启用宏，宏代码立即向 Windows PowerShell 传入 Base64 编码的第一阶段脚本，通过 WMI 采集系统环境并查询注册表判断 .NET 安装版本，随后将信息回传至 Stage 1 C2（`http://adhostingcache.com/ehhe/eh4g4/adcache.txt` 或变体中的 `http://optimizedimghosting.com/wddf/hrrw/ggrr.txt`）并直接执行服务端返回的 PowerShell 响应。
  2. 服务端下发的第二阶段命令在磁盘落地 `IEWebCache.vbs`，并创建名为 `"IE Web Cache"` 的计划任务实现每小时自动触发；`IEWebCache.vbs` 再次启动 Base64 编码的 PowerShell 循环，忽略 TLS 证书校验并伪装成 Internet Explorer 10.6 的 User-Agent，向 Stage 2 C2（`https://incapsulawebcache.com/cache/cache.nfo` 或 `https://edgecacheimagehosting.com/images/image.nfo`）定时以 RC4 加密通信拉取任意命令并回传执行状态与结果。
  3. 在 2016 年 5 月变体的实测交互中，Stage 2 C2 向受控端一次性下发了包含 7 个指令的任务包：依次采集 WMI 系统信息、ARP 表、运行进程列表，将 `OracleJavaUpdater.ps1` 写入磁盘并执行以窃取 Windows Credential Vault、Internet Explorer、Firefox、Chrome 与 Outlook 中的全部保存密码与浏览器数据，随后立即删除 `OracleJavaUpdater.ps1` 并再次枚举进程后回传战果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`aax.me` 内嵌浏览器侧写与本地端口旁路探测逻辑（`redirect.php` / `redirect.js`）**：
  * 外层重定向页嵌入 1×1 `iframe` 并在 20 秒后跳转新闻网页：
    ```html
    <iframe src='redirect.php' height='1' width='1' border='0' scrolling='no' frameborder='0' unselectable='yes' marginheight='0' marginwidth='0' onload='setTimeout("document.location =\"http://www.aljazeera.com/indepth/opinion/2015/11/british-pm-middle-east-human-rights-151103070038237.html\"", 20000)'></iframe>
    ```
  * `redirect.php` 检测是否处于 `iframe` 中（`window!=window.top` 传参 `?inFr=1`），确认嵌套后加载 `redirect.js` 并将探测数据通过隐藏表单 `POST` 至 `?stats=1`：
    ```html
    <html><body><script type="text/javascript">if(window!=window.top){inFr="1"}else{inFr="0"}document.location=document.location+"?inFr="+inFr;</script><noscript><img src="?jSc=0"/></noscript></body></html>
    ```
  * `redirect.js`（最后修改于 2013-05-07）复用了 `JS-Recon`（BlackHat Abu Dhabi 2010）的 `scan_xhr` / `check_ps_xhr` 技术，利用 Windows TCP 协议栈对关闭端口发送 3 次 SYN/RST-ACK 耗时约 1000ms 的特性，逐一发起 `GET XMLHttpRequest` 探测 `127.0.0.1` 的 7 个杀软特征端口（若 `readyState==4` 在 20ms 内到达，6646 端口为 200ms 内，则判定端口开放）：`12993`（Avast Mail Shield）、`44080`（Avira Web Protection）、`24961`（未知）、`1110`（Kaspersky）、`6646`（疑似 McAfee）、`6999`（Trend Micro `tmproxy`）、`30606`（ESET）。同时检测 `navigator.buildID == 0`（早期 Tor Browser）以尝试利用安装路径泄露缺陷暴露本机用户名。
* **Office 宏与多阶段 PowerShell 持久化架构**：
  * 宏执行 Stage 1 PowerShell 采集 WMI 与 .NET 注册表版本，上报 Stage 1 HTTP 接口；响应落地 `IEWebCache.vbs` 与每小时计划任务 `"IE Web Cache"`。
  * Stage 2 通信采用 HTTPS POST 但强制禁用服务器证书校验，伪造 IE 10.6 UA 头，通信载荷均使用硬编码密钥的 RC4 算法加密并附带硬编码前缀。
  * 2016 年 5 月样本 `message_032456944343.docm` 下发的 `OracleJavaUpdater.ps1` 中，IE 密码提取逻辑直接摘自 GPLv3 开源项目 `QuasarRAT` 的 `InternetExplorer.cs`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Keep Calm and Don't Enable Macros: Stealth Falcon Targets UAE Dissidents - Citizen Lab](https://citizenlab.ca/research/stealth-falcon)
