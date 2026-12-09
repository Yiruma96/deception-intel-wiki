# [APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案

* **攻击类型**：高危权限诱导 · 跨平台虚假防务/退伍军人招聘门户与长线猎头社工，诱导下载伪装求职桌面应用（.NET 伪装安装器）或回传带宏恶意 Excel 表格植入间谍后门
* **活跃时间与地区**：2019 年 9 月由思科塔洛斯披露，2021 年 7 月 Meta 安全团队披露其跨平台扩展行动；目标涵盖美国现役及退伍军人、防务与航空航天企业（少量波及英国、欧洲及早期中东 IT 服务商）。未披露总感染人数，Meta 披露部分恶意工具由德黑兰 Mahak Rayan Afraz（MRA）开发并在脸书等平台封禁相关账号与域名。
* **涉事软件与样本**：
  * **攻击组织**：Tortoiseshell（伊朗背景 APT，部分工具由与 IRGC 关联的 Tehran 公司 Mahak Rayan Afraz 开发）
  * **仿冒招聘门户与钓鱼域名**：`hxxp://hiremilitaryheroes[.]com/`（仿冒合法站点 `www.hiringourheroes.org`）、`lockheedmartinjobs[.]us`、`careeronestop[.]site`（仿冒美国劳工部求职网）、`recruitme[.]international`、`findcareersatusbofa[.]com`、`fiservcareers[.]com`、`spreadme[.]international`，以及大量仿冒邮箱登录与短链接域名（`logonmicrosoftonline[.]com`、`outlook-services[.]com`、`bitly[.]cam`、`tinyurl[.]gold` 等）
  * **恶意软件与载荷**：伪装桌面求职安装器（.NET 二进制，版本号 `Version 1.6`）、信息侦察工具 `bird.exe`（内部名 `Liderc`）、Windows 远控木马 `IvizTech` RAT、`Syskit` Windows 后门，以及内嵌侦察功能的恶意 Microsoft Excel 表格
  * **硬编码外传邮箱与 C2**：载荷拉取接口 `hxxp://199[.]187[.]208[.]75/MyWS.asmx/GetUpdate?val=UID`、C2 IP `66[.]42[.]78[.]193`（`/response/`、`/statement/`）、`185[.]43[.]108[.]134`、`162[.]220[.]55[.]249`；硬编码用于外传系统画像与报错的 Gmail 凭据 `ericaclayton2020@gmail[.]com` -> `marinaparks108@gmail[.]com`
  * **样本 SHA-256 哈希**：
    * 伪装安装器：`c121f97a43f4613d0a29f31ef2e307337fa0f6d4f4eee651ee4f41a3df24b6b5`、`2a9589538c563c006eaf4f9217a192e8a34a1b371a31c61330ce2b396b67fd10`、`55b0708fed0684ce8fd038d4701cc321fe7b81def7f1b523acc46b6f9774cb7b`
    * 侦察组件（`bird.exe` / `Liderc`）：`ec71068481c29571122b2f6db1f8dc3b08d919a7f710f4829a07fb4195b52fac`
    * `IvizTech` RAT：`51d186c16cc609ddb67bd4f3ecd09ef3566cb04894f0496f7b01f356ae260424`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台虚构防务猎头人设与长线社工引流

* **行为序列与强迫交互**：
  1. 攻击者在多个社交媒体平台同步建立具备交叉背书的虚假人设账号，多冒充目标所在国家防务与航空航天公司的招聘专员或员工（部分人设声称来自酒店、医疗、新闻、NGO 或航空公司）。
  2. 团队投入数周乃至数月时间与美国军事人员及防务从业者互动建立信任，随后以“脱离平台限制”或推进求职沟通为由，将受害者引导至电子邮件、即时通讯与协作平台。
  3. 同步搭建针对美国退伍军人的主题网站 `hiremilitaryheroes[.]com`（借电影《父辈的旗帜》剧照营造爱国与退伍军人关怀氛围），并借助社交分享传播链接。
* **真实诱骗原话 / 界面文案**：原文未披露跨平台私信聊天的逐字对话记录，但明确记载账号持续以防务/航空航天猎头及退伍军人就业帮扶名义诱导点击链接并转向站外通讯。

#### 阶段 2：诱导访问克隆招聘站并强制下载桌面求职程序或带宏表格

* **行为序列与强迫交互**：
  1. 受害者访问 `hiremilitaryheroes[.]com` 门户，页面仅由三枚按 Windows 版本划分的免费桌面应用下载按钮构成（`Win 10`、`Win 8.1`、`Win 8`），不提供纯网页简历投递表单。
  2. 在其他并行分支中，攻击者通过伪造企业招聘站点或协作聊天直接发送受诱骗主题包装的带宏 Microsoft Excel 表格，或通过仿冒登录域窃取邮箱与协作账号凭据并采集设备指纹。
* **真实诱骗原话 / 界面文案**：

> **【虚假退伍军人招聘站点 hiremilitaryheroes[.]com 页面文案】**
> * `"HIRE MILITARY HEROES"`（雇佣军事英雄）
> * `"We make America safer."`（我们让美国更安全。）
> * `"Try our desktop app for free:"`（免费试用我们的桌面应用：）
> * 按钮选项：`"Win 10"` / `"Win 8.1"` / `"Win 8"`

![阶段 2 实景（报告原图）：仿冒美国退伍军人招聘网站 hiremilitaryheroes.com 首页，以《父辈的旗帜》照片作背景，仅提供三枚对应不同 Windows 版本的免费桌面应用下载按钮](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-b50f4a88da_34c311aa.png)

#### 阶段 3：端内运行“连接数据库失败”的伪装安装向导

* **行为序列与强迫交互**：
  1. 受害者主动运行下载的求职桌面安装器；由于用户明确预期“正在安装求职客户端”，该安装器无需静默隐藏界面，而是高调弹出包含盾牌徽标与红绿灯图标的安装进度窗口。
  2. 进度条加载至接近满格时，界面故意弹出报错提示，欺骗用户称有因素阻止了程序访问职位数据库，从而合理化“客户端未能正常打开岗位列表”的异常现象，掩盖后台恶意载荷已部署的事实。
  3. 若采用恶意 Excel 表格变体，程序将侦察输出写入工作表隐藏区域，再由社工话术诱骗受害者保存并将表格文件发回攻击者。
* **真实诱骗原话 / 界面文案**：

> **【伪装桌面安装程序界面及伪造报错文案】**
> * `"Hire Military Heroes is a new resource for hiring armed forces."`（Hire Military Heroes 是面向武装部队人员招聘的新资源平台。）
> * `"Version 1.6"`（版本 1.6）
> * `"Please wait (step two)"`（请稍候（第二步））
> * `"Connecting to database..."`（正在连接数据库……）
> * **【原文转述话术】**：进度条接近满格时弹出错误提示，暗示程序访问数据库受阻（`"the error message is always displayed to suggest something has 'stopped' the app from accessing its database"`）。

![阶段 3 实景（报告原图）：伪装安装程序 Version 1.6 图形界面，显示“Please wait (step two)”与“Connecting to database...”进度条以拖延掩盖后台加载流程](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-b50f4a88da_6abf90ae.png)

#### 阶段 4：后台部署侦察工具与服务化远控后门窃密

* **行为序列与强迫交互**：
  1. 安装器首先探测 Google 是否可达，若连通则从 `199[.]187[.]208[.]75/MyWS.asmx/GetUpdate?val=UID` 拉取两段 Base64 编码的恶意二进制；若中途出错则通过硬编码 Gmail 凭据向攻击者发信告警。
  2. 首先运行侦察组件 `bird.exe`（内部名 `Liderc`）全面采集系统补丁级别、处理器数量、网络配置、硬件与固件版本、域控信息、管理员与账户列表及屏幕尺寸（用于识别沙箱环境），并将画像通过内置 Gmail 账号外传。
  3. 随后将远控木马 `IvizTech` 注册为 Windows 服务（先以 `-install` 安装，再启停服务并将 C2 服务器 IP 作为服务启动参数传入），借此实现无须重编译即可切换 C2 及持久化远控（支持文件下载、PowerShell 解压执行、任意命令执行及服务自毁）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **非静默伪装与安装器传参防分析机制**：
  * 安装器为 .NET 编写，包含完整 WinForms 进度条与数据库连接假报错 UI，利用用户主动安装求职软件的心理降低警觉；安装流程显式向 `IvizTech` 服务命令行传入 C2 IP 地址，脱离安装器单独分析 RAT 二进制时无法直接获知 C2。
  * 安装器内硬编码明文 Gmail 账号密码（`ericaclayton2020@gmail[.]com`）用于异常回传与 `bird.exe` 侦察结果发送。
* **`IvizTech` RAT 核心指令集与隐藏表格侦察**：
  * `IvizTech` 提供四项核心远控能力：`kill_me`（停止服务并移除自身）、`Upload`（从网络下载文件）、`Unzip`（调用 PowerShell 解压并执行代码）及任意系统命令执行。
  * Meta 安全团队另披露该组织使用长期维护的 `Syskit` Windows 木马及内嵌侦察逻辑的恶意 Excel 文档，能够执行系统命令并将主机信息隐蔽写入表格隐藏区域，依赖后续社工诱导受害者保存并回传文档完成窃密。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tortoiseshell targets US military veterans in fake job campaign - Cisco Talos](https://blog.talosintelligence.com/tortoiseshell-fake-veterans)
  * [Taking Action Against Hackers in Iran (Tortoiseshell) - Meta Security](https://about.fb.com/news/2021/07/taking-action-against-hackers-in-iran)
