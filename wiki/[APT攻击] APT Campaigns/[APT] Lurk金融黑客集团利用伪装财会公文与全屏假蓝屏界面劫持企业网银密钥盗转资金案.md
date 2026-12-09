# [APT] Lurk 金融黑客集团利用财会水坑漏洞、银行客户端注入与伪造授权换卡盗转企业资金案

* **攻击类型**：金融类高级持续性威胁 / 银行木马与商业窃密（财会论坛及主流新闻门户水坑攻击 + Angler 漏洞利用包无文件驻留 + 精准网银客户端进程注入与隐藏并行会话篡改付款单 + 伪造公证授权书补办 SIM 卡劫持短信验证码 + Carbanak 式银行内网渗透）
* **活跃时间与地区**：2011 年初现并持续演化活跃逾 5 年，直至 2016 年春（2016 年 6 月初俄罗斯警方抓捕该团伙约 40 名涉嫌成员，卡巴斯基历时 6 年协同调查）；**俄罗斯**（团伙亦在乌克兰通过招聘网站招募技术人员）；累计在 C2 注册约 **60,000 台** Bot 受控主机，涉嫌从商业机构及银行账户累计盗窃近 **30 亿卢布（nearly three billion rubles）**，攻击目标覆盖**俄罗斯四大银行**、IT/电信企业（用作跳板中转服务器）、大众媒体及新闻聚合站与安全机构
* **涉事软件与样本**：
  * **核心模块化载荷**：`mini` / `mini_x64`（100–400 KB 下载器，可能落地文件名含 `%APPDATA%\API32.DLL`、`dlg.dll`、`mm.dll`、`setup.dll`、`help.dll`、`mi.dll`、`http.dll`、`wapi.dll`、`ER32.DLL`、`core.dll`、`theme.dll`、`vw.dll`、`el32.dll`、`sta.dll`、`p10.dll`、`fc.dll`、`in_32.dll`、`pool.drv`、`env.dll`、`man.dll`）、加密插件存储文件（`%APPDATA%\ddd2.dat`、`pdk2.dat`、`km48.dat`、`9llq.dat`、`ddqq.dat`、`834r.dat`、`gi4q.dat`、`wu3w.dat`、`qq34.dat`、`dqd6.dat`、`w4ff.dat`、`ok4l.dat`、`kfii.dat`、`ie31.dat`、`4433.dat`）、`prescanner`（唯一导出函数 `Prescan`）、`core` / `core_x64`（8.9773 及以上版本含特定窗口名关键词按键记录与屏幕录像功能，DGA 基于 Yahoo Finance 汇率数据生成域名）
  * **功能插件集（Plugin GUID）**：
    * `module_Bifit`（`{5FBA6505-4075-485b-AEC4-75767D9054C9}`，篡改 iBank 2 正常操作的 `.class` 文件集）
    * `module_Bifit_admin`（`{0F3E7AFA-1F2B-4b0e-99D6-3716A4C3D6DE}`，改造的 iBank 2 管理 Applet，窃取凭据与密钥文件）
    * `module_ibank`（`{04DB063E-1454-4a73-B2CC-4DB6D4BB6AA1}`，向运行于 `Java.exe` 的 iBank 2 注入恶意 Applet）
    * `module_w3bank`（`{AABA3126-14E2-443b-A11B-FB6C1F793103}`，针对远程网银网页实施浏览器 Web 注入）
    * `module_w3bank_scripts`（`{5C345F77-B111-4a85-B6D6-EC8F27F993C4}`，注入脚本 `content.min.js`）
    * `module_spider`（`{50D13F6C-FC46-4fdf-A294-E149D36E54D4}`，在 `iexplore.exe`、`firefox.exe`、`chrome.exe`、`opera.exe`、`jp2launcher.exe`、`java.exe` 启动前预加载其余 Lurk 模块）
    * `module_vnc`（`{52F1F7D8-4BCC-4498-AC86-3562F81990F6}`，VNC 远程控制与隐藏并行浏览器会话启动）
    * `rdp-plugin-x86`（`{A06B5020-0DF3-11E5-BE38-AE5E4B860EDE}`，开启目标机器 RDP）
    * `highLauncher`（`{9F786E98-3D4C-4020-8819-B97D9D4DBCC0}`，高完整性级别插件加载器）
    * `launcher`（`{968A2A9A-7DF4-4E69-BF81-563AF8FFB7DC}`，监听 IPC 消息 `<LurkDll>` 并在提权时加载 `mini`）
    * `lsa-plugin-x86`（`{5B3957F2-AAAF-4FF8-94B8-83C52AFCD2A9}`，集成 `mimikatz` 抓取管理员与域账号）
  * **分发工具与靶向软件**：Angler 漏洞利用包（地下代号 `XXX`）、横向工具 `psexec`；针对 BIFIT 公司开发的远程银行服务（RBS）系统 **iBank 2** 及俄罗斯大型银行自研网银客户端
  * **注册表持久化键**：`HKCU/HKLM\Software\Classes\CLSID\{118BEDCC-A901-4203-B4F2-ADCB957D1887}`、`HKCU/HKLM\Software\Classes\Drive\ShellEx\FolderExtensions\{118BEDCC-A901-4203-B4F2-ADCB957D1887}`
  * **C2 域名（22 个）**：`3d4vzfh68[.]com`、`43xkchcoljx[.]com`、`carlton69f[.]com`、`diameter40i[.]com`、`elijah69valery[.]com`、`embassy96k[.]com`、`evince76lambert[.]com`、`globe79stanhope[.]com`、`groom58queasy[.]com`、`hackle14strand[.]com`、`hotbed89internal[.]com`、`mechanic17a[.]com`、`paper17cried[.]com`、`plaguey42u[.]com`、`possum89hilarity[.]com`、`rhythmic81o[.]com`、`ri493hfkzrb[.]com`、`roomful44e[.]com`、`s8f40ocjv[.]com`、`scale57banana[.]com`、`wing97pyroxene[.]com`、`yf3zf90kz[.]com`
  * **MD5 哈希**：
    * `mini`：`185C8FFA99BA1E9B06D1A5EFFAE7B842`、`2F3259F58A33176D938CBD9BC342FDDD`、`217DAB08B62B6F892A7D33E05E7F788C`、`3387E820F0F67FF00CF0C6D0F5EA2B75`、`36DB67CCADC59D27CD4ADF5F0944330D`、`6548D3304E5DA11ED2BED0551C3D6922`、`72D272A8198F1E5849207BC03024922D`、`85B66824A7F2787E87079903F0ADEBDF`、`B4FFAD760A52760FBD4CE25D7422A07B`、`C461706E084880A9F0409E3A6B1F1ECD`、`D0B4C0B43F539384BBDC103182E7FF42`、`E006469EA4B34C757FD1AA38E6BDAA72`、`E305B5D37B04A2D5D9AA8499BBF88940`、`E9CAB9097E7F847B388B1C27425D6E9A`、`E9DA19440FCA6F0747BDEE8C7985917F`、`F5022EAE8004458174C10CB80CCE5317`
    * `prescanner`：`A802968403162F6979D72E04597B6D1F`
    * `core`：`C15E18AFF4CDC76E99C7CB34D4782DDA`、`8643E70F8C639C6A9DB527285AA3BDF7`
    * `ibank.dll`：`A6C032B192A8EDEF236B30F13BBFF204`、`4CB6CA447C130554FF16787A56A1E278`、`BFE73DE645C4D65D15228BD9A3EBA1B6`、`CC891B715C4D81143491164BFF23BF27`
    * `module_vnc`：`601F0691D03CD81D94AD7BE13A10A4DB`、`6E5ADF6246C5F8A4D5F4F6BBFC5033B9`、`78EDD93CEA9BEDB90E55DE6D71CEA9C4`
    * `w3bank.dll`：`1B84E30D4DF8675DC971CCB9BEE7FDF5`、`3A078D5D595B0F41AD74E1D5A05F7896`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：财会门户水坑挂马与欺诈性软件分发（及地下开发招募）

* **行为序列与强迫交互**：
  1. **定向网站水坑与定时挂马**：Lurk 团伙专门挑选俄企业会计及目标受众高频访问的网站（如会计杂志留言板、俄新社 `RIA.ru`、`Gazeta.ru` 及广告联盟系统 `AdFox.ru`），隐蔽植入跳转链接或利用广告横幅交换系统漏洞，将访问者无感重定向至 **Angler 漏洞利用包（Exploit Pack）** 着陆页（利用 Java 等软件零日或已知漏洞自动触发下载）。为躲避排查，某著名会计杂志留言板的恶意跳转链接仅在工作日午餐时段精确出现两小时后即自动撤下。
  2. **失陷官网“分区域”投毒**：攻击者入侵合法软件下载站点，仅向来自 **RU 地区（俄罗斯 IP 段）** 的访客提供捆绑木马的安装文件，而向其他地区访客返回正常干净软件。
  3. **企业内网横向摆渡**：一旦同网段/同域内任一终端沦陷，攻击者便利用 Sysinternals `psexec` 工具与专用 `mini` 释放器向同局域网内其他核心财务主机横向扩散。
  4. *(团伙自身运作机制)*：该团伙（规模从约 15 人扩至约 40 名全职成员）以正规软件公司模式运作，甚至在乌克兰热门求职网站发布月薪 `$2,500` 的远程 Java/Flash 工程师招聘启事，招聘描述完全隐瞒违法性质，直至面试环节才试探候选人道德底线并告知真实用途；在网银软件商停止公开提供试用版（demo）后，团伙还专门注册空壳公司直接采购获取新版 RBS 软件用于逆向研发。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 对目标受众而言，被入侵的合法软件站点与俄新社、`Gazeta.ru` 及会计行业论坛表面完全正常，仅在访问或下载时通过隐蔽广告位跳转（如 `RIA.ru` 加载 `AdFox.ru`）或区域差异化投毒静默触发载荷；而在团伙面向乌克兰求职网站招募开发者的招聘广告中，雇主公开承诺提供远程全职工作及 `$2,500` 月薪，刻意不提任何违法任务内容。

#### 阶段 2：无文件内存探测与高价值网银终端精准筛选（`mini` + `prescanner`）

* **行为序列与强迫交互**：
  1. 漏洞利用成功后，Lurk 第一阶段下载器 `mini` 在系统内存中以**无文件（fileless）**方式运行（2012 年版本甚至不在硬盘留下任何痕迹，仅驻留 RAM 直至重启），避免引起安全产品与执法人员注意。
  2. `mini` 通过 HTTP GET 请求从硬编码服务端下载经 `xor-next` 算法加密的 `prescanner` 模块并在内存中调用其唯一导出函数 `Prescan`。
  3. `prescanner` 采集宿主机环境信息、抓取本地 FTP 客户端存储的密码，并核心核查该终端是否安装了俄罗斯研发的远程银行服务（RBS）客户端（如 **iBank 2** 或俄大型银行自研网银）。
  4. **严格静默筛选**：若判定该电脑无目标网银系统或不符合攻击规则，`mini` 与 `prescanner` 会**静默终止并自动卸载自身**（这直接解释了为何五年间 C2 仅注册约 60,000 台主机）；只有命中财务/网银目标时，`mini` 才会下载经 Blowfish（ECB）加密的主体核心 `core` 并建立注册表与 `%APPDATA%` 加密存储持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐蔽潜伏监控、网银客户端劫持与伪造公证授权换卡

* **行为序列与强迫交互**：
  1. `core` 通过基于 **Yahoo Finance 汇率数据** 的 DGA 算法动态计算 C2 域名，每 5 分钟以加密 JSON 通道回报数据并拉取指令；其内置键盘记录与屏幕录像功能仅在窗口标题匹配 C2 下发的特定金融关键词时才触发录制。
  2. **针对 iBank 2（`Java.exe` 环境）劫持**：辅助模块 `module_spider` 在浏览器或 `java.exe` 启动前预注入；当会计启动 iBank 2 Java Applet 时，`ibank.dll` 询问 C2 是否放行，若收到放行指令即下发恶意 Java `.class` 文件（`module_Bifit` / `module_Bifit_admin`）替换原版 Applet 类文件，窃取凭据与密钥文件。
  3. **针对网页版网银（`w3bank` + `module_vnc`）**：`w3bank` 注入脚本 `content.min.js`，在用户登录网银时截获账号密码；随后调用 `module_vnc` 以独立用户配置参数（Firefox `-profile`、Chrome `--user-data-dir=`、IE `-nomerge`）在后台拉起**完全隔离的隐藏并行浏览器会话**，既不在受害者正常浏览器留下任何历史记录，又能同步扫描网银页面收集持卡人姓名及绑定手机号，回传至 C2 下发进一步转账脚本。
  4. **2014–2015 年实体换卡绕过短信验证码（SIM Swap）**：面对银行普遍推行短信一次性密码（OTP）及“自动资金流”防御升级，Lurk 从受控计算机收集受害者完整个人资料，联合地下论坛“文档造假伙伴”伪造**虚假授权委托书（fake letter of attorney）**，利用偏远地区移动运营商审核不严的漏洞补办受害者同号新 SIM 卡，拦截银行交易确认短信。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 2014 年下半年至 2015 年初，团伙成员在地下论坛使用熟面孔马甲招募文件造假专家协作，利用从失陷电脑窃取的机主个人身份信息伪造授权委托书，向偏远地区移动运营商提交申请以在不惊动机主的情况下补发新 SIM 卡并接管银行短信验证码。

#### 阶段 4：自动篡改付款单盗转资金与地下钱骡洗钱套现（及后期银行渗透）

* **行为序列与强迫交互**：
  1. **“自动资金流（Auto money flow）”付款单篡改**：被替换的 iBank 2 恶意 Applet 或 `w3bank` 网页注入脚本，在会计人员生成并签发合法对公付款指令的瞬间，**静默篡改付款单中的收款方与银行账户信息**（或预注册在受害者下次登录时自动执行的恶意付款），而**在打印输出或界面回显的回执中依然保留原始正常交易信息**，使企业财务人员无法从票据表面察觉异常。
  2. **全链条洗钱分赃**：盗转出的大额资金（单笔可达数十万卢布）由团伙“资金流管理员（money flow manager）”操控，或经由木马直接转入预设的“钱骡账户（drop project）”银行卡，再由钱骡（money mules）在 ATM 机取现并逐级上交，用于支付程序员“薪资”、维持每月数万美元的服务器/VPN 网络设施开销及核心成员分红；2014 年后团伙亦通过出租 Angler 漏洞利用包变现。
  3. **2015–2016 年转向 Carbanak 式银行渗透**：随着银行及 BIFIT 加强服务端风控（BIFIT 测试显示仅银行服务端控制对 Lurk 有效，客户端防护均被 Lurk 绕过），Lurk 于 2015 年起效仿 Carbanak 雇佣精通目标银行 IT 架构与日常业务流程的内部专家，将高隐蔽性的 Lurk 作为潜伏后门直接刺入银行内部基础设施实施人工快速盗转，直至 2016 年春季后期因使用少数空壳公司收款暴露匿名痕迹，并于 2016 年 6 月初遭俄警方集中收网抓捕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化加密存储与进程注入架构**：
  * `mini` 硬编码 C2 地址与伪密钥（pseudo key），对下载的 `prescanner` 采用 `xor-next` 解密；对其他模块采用 Blowfish（ECB 模式）解密，其中真实密钥通过在硬编码伪密钥基础上暴力遍历搜索单字符推导生成。
  * 本地缓存存储于 `%APPDATA%\*.dat`（Blowfish 加密，密钥依赖于 `Windows` 文件夹创建时间），存储结构内包含目标进程名校验和列表，用于精准匹配注入宿主（浏览器 Web 注入进程或运行 iBank 2 的 `Java.exe`）。
  * 主配置与部分存储写入系统注册表，大体积数据（如屏幕录像视频与 Web 注入脚本 `content.min.js`）落盘存储并在注册表保留指针。
* **不可预测的 DGA 机制**：`core` 模块不硬编码 C2 地址，而是将从 **Yahoo Finance** 获取的实时外汇行情报价数据作为 DGA（域名生成算法）输入参数之一，使安全研究人员无法提前预测其 C2 域名。
* **隐藏并行浏览器会话命令行参数**：`module_vnc` 启动独立无痕并行浏览器进程时采用以下特定参数以隔离历史记录并维持双会话并行：
  * Mozilla Firefox：`-profile`
  * Google Chrome：`--user-data-dir=`
  * Internet Explorer：`-nomerge`
* **官方披露 IDS 网络检测规则**：
```snort
alert tcp $HOME_NET any -> $EXTERNAL_NET $HTTP_PORTS (msg:"Bot.Lurk.HTTP.C&C"; flow:established,to_server; content:"POST"; pcre:"/\?hl=[a-z]+&source=[^\r\n&]+&q=[^\r\n&]+/msi";)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lurk Banker Trojan: Exclusively for Russia - Kaspersky Securelist](https://securelist.com/lurk-banker-trojan-exclusively-for-russia/75040)
  * [The Hunt for Lurk - Kaspersky Securelist](https://securelist.com/the-hunt-for-lurk/75944)
