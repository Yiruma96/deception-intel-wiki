# [事件] Stargazers Ghost Network三千虚假GitHub刷星账号分发窃密木马网络

* **攻击类型**：高危权限诱导 · 开源托管平台信誉伪造与恶意软件分发即服务（DaaS），利用自动化幽灵账号群刷星造假、加密压缩包免杀投放多家族窃密木马
* **活跃时间与地区**：核心幽灵账号 `@StarGhostSG` 创建于 2022 年 8 月 31 日（推测 2022 年 8 月起小规模测试运营）；2023 年 7 月 8 日首次在暗网论坛公开售卖服务；2024 年 1 月 `Atlantida Stealer` 活动在不到 4 天内感染超 1,300 名受害者；2024 年 5 月底至 6 月中旬大规模活跃（`Rhadamanthys` 活动 2 周内感染超 1,050 名受害者，下载器俄文统计面板记录累计启动 1,123 次）；2024 年 7 月 24 日由 Check Point Research 披露 · 波及全球开发者、社媒创作者、游戏玩家、加密货币用户及安全研究人员 · 规模与获利：网络包含逾 3,000 个活跃 GitHub 幽灵账号（其中超 1,100 个带有特征验活仓库），短期监测发现逾 2,200 个恶意仓库（2024 年 5 月以来 GitHub 已封禁约 1,559 个仓库及关联账号，6 月初仍有 211 个持续活跃）；仅 2024 年 5 月中旬至 6 月中旬单月可测算获利约 $8,000，全周期预估总收入约 $100,000
* **涉事软件与样本**：
  * **运营组织与商业模式**：`Stargazer Goblin` 运营的 `Stargazers Ghost Network`（暗网提供 GitHub 刷 Star/Fork/Follow/Watch 与高信誉老号服务：100 Star 定价 $10，老号带历史仓库 $2，满 $500 享折扣；幽灵号生态延伸至 YouTube、Twitter、Discord、Instagram 与 Facebook）。
  * **分发恶意软件家族**：`Atlantida Stealer`、`Rhadamanthys`、`Lumma Stealer`、`RedLine Stealer`、`RisePro`。
  * **典型伪装与涉事仓库/账号**：涵盖社媒涨粉脚本（Twitch/YouTube/Instagram/TikTok/Trovo）、热门软件破解版（Adobe Photoshop、Microsoft Office 2024、ZBrush、SolidWorks、ESET NOD32）、游戏外挂、加密交易机器人、Windows 错误修复工具（如 `jzhou8881/Fixing-Error-*`）乃至黑产工具破解版（`Essence-Of-Slimez-37/RisePro-Stealer-HVNC-Crack`）；典型仓库包括 `sexydrift1/TWT-vWS`、`buttercupserial/HubSpot-activation-by-nuat`、`teenjay/ZBrush-Crack`、`valiso0/Mail-Ac-Generator`、`V-arc/Silverfish`（2021 年真实老仓库于 2024-06-02 被劫持篡改）；核心刷星账号如 `@StarGhostSG`（253 星），被盗用真实账号如 `@V-arc`、`@ANGEOM21`；广泛借助 `goo.su`（`goo.su/n8J4mOH`、`goo.su/rH3n`、`goo.su/gisof1sda`）与 `bit.ly` 短链（涉及约 400 个仓库）。
  * **关键恶意基础设施、C2 与 SHA-256 哈希**：
    * **Atlantida 活动**：失陷 WordPress 站点 `carson.org.uk/gg1/index.php`、`astrahebz.com/te/g.mhtml` / `useless.txt` / `tetete.bin`；C2 `185.172.128[.]95`（端口 6666/6665）；载荷 `Impress_V1.0.2.hta`（`2B6C8AA2AC917D978DFEC53CEF70EACA36764A93D01D93786CC0D84DA47CE8E6`）、MHTML（`385EBE3D5BD22B6A5AE6314F33A7FA6AA24814005284C79EDAA5BDCF98E28492`）、PowerShell（`2EBF051F6A61FA825C684F1D640BFB3BD79ADD0AFCFF698660F83F22E6544CBA`）、.NET Injector（`AB59A8412E4F8BF3A7E20CD656EDACF72E484246DFB6B7766D467C2A1E4CDAB0`）。
    * **Rhadamanthys 活动**：外链压缩包 `maestrascreciendoenamor.com/Loader-Installers.zip`（含 `Loader Installer.exe` `060DE3B4CF3056F24DE882B4408020CEE0510CB1FF0E5007C621BC98E5B4BDF3`、`DriverUP.dll` `B624949DF8B0E3A6153FDFB730A7C6F4990B6592EE0D922E1788433D276610F3`、`CFG.ini` `802CBDBB7C195DAD3F763C38F21900A9006DB3292FFFC723B3CF75C10D239EA9`）；统计及二级载荷服务器 `147.45.44[.]73:1445/1488`（`Tricky2.rar` 含 `withya_MrAnon.cmd` `938554DB472202C51069B3590820456EB37EC3680B555D1DE532623E01468D47`）及 `89.23.98[.]116:1444`（`Tricky.rar` 含 GO Loader `prezi-desktop-6-26-0.exe` `64A49FF6862B2C924280D5E906BC36168112C85D9ACC2EB778B72EA1D4C17895`），解压密码均为 `yanabibika`；C2 `147.78.103[.]199:2529`。
    * **Lumma & RedLine 活动**：加密 Release `Git_softwares_v1.1.2.7z` 内含 GO 下载器 `Setup_v1.1.2.exe`（`98B7488B1A18CB0C5E360C06F0C94D19A5230B7B15D0616856354FB64929B388`）；YouTube 伪装免费 Photoshop 引导从 `clouds-folder[.]com` 下载（解压密码 `2424`）；Lumma 其余 SHA-256 为 `148C456E83E746A63E54EC5ABDA801731C42F3778E8EB0BF5A5C731B9A48C45D`、`2F5624DCDA1D58A45491028ACC63FF3F1F89F564015813C52EEBD80F51220383`、`A484FA09BE45608E23D8E67CD28675FA3E3C4111AF396501385256CE34FF1D95`，C2 涵盖 `considerrycurrentyws[.]shop`、`deprivedrinkyfaiir[.]shop`、`sideindexfollowragelrew[.]pw` 等 19 个域名；RedLine SHA-256 为 `8D8D7EB1180C13ED629DCEAC6C399C656692A6476C49047E0822BEC6156A253A`，C2 `147.45.47[.]64:11837`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地下商业化接单、账户劫持与角色隔离建仓

* **行为序列与强迫交互**：
  1. `Stargazer Goblin` 自 2023 年 7 月 8 日起在暗网论坛发布英俄双语广告，按需向其他黑产出售 GitHub 刷星、关注、Fork、Watch 及带历史仓库的「可信老号」分发服务。
  2. 运营方除自建僵尸号外，还批量纳入经窃密木马盗取的真实 GitHub 账号（部分失陷账号会在自动化测试凭据与权限时生成名为 `{username}1` 的验活仓库），甚至直接篡改失陷账号原有的高星项目（例如 2021 年创建的 `V-arc/Silverfish` 于 2024 年 6 月 2 日被覆盖 `README.md` 植入 Rhadamanthys 钓鱼链接，原 25 个 Fork 中有 2 个随之同步更新）。
  3. 为对抗平台封禁，团伙将单次分发拆分为互不重叠的四类角色账号：**仓库账号**（承载钓鱼 `README.md`）、**图床账号**（托管模板截图）、**提交账号**（与仓库账号一对一绑定，负责修改链接）以及**发布账号**（托管加密恶意压缩包 Release 并每日更新免杀）。一旦高风险的发布账号遭封禁，系统自动调度提交账号仅替换 `README.md` 中的下载链接——如 `buttercupserial/HubSpot-activation-by-nuat` 在 2024 年 5 月 28 日至 6 月 10 日间即连续完成 6 次链接热切换。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 暗网英俄双语服务广告宣称，可针对任意 GitHub 账号和仓库提供刷星（Starring）、关注（Following）、派生（Forking）、订阅（Watching）等全套互动操作，并提供带有历史沉淀的「可信老号仓库」，单价低至 100 星 $10、老号 $2，消费满 $500 享批量折扣。

#### 阶段 2：数千幽灵账号协同刷星造势与跨平台引流

* **行为序列与强迫交互**：
  1. 钓鱼仓库套用高度自动化模板，只需替换目标软件或社媒名称、堆砌大量 SEO 话题标签并嵌入伪造软件界面截图，即可批量覆盖游戏外挂、软件破解、加密交易机器人、社媒刷量工具等受众。
  2. 仓库上线后，运营方迅速调度数十至数百个幽灵账号执行 Star、Fork、Watch 及 Release 点赞，人为营造高人气开源项目假象：在 Atlantida 活动中，逾 380 个幽灵账号对约 30 个仓库刷星并产生近 2,000 次交互事件（5 月 27 日 621 次、5 月 31 日 555 次）；在 Rhadamanthys 活动中，约 120 个账号协作运营 142 个仓库分发相同短链。
  3. 引流通道同时结合 Discord 频道外推与跨平台「幽灵宇宙」联动——例如 GitHub 仓库嵌入未列出（Unlisted）的 YouTube 教程视频演示如何安装「免费 Adobe Photoshop」，同时由 YouTube 幽灵账号在评论区自评烘托可信度（甚至引出被盗 GitHub 账号 `@ANGEOM21` 的原号主在评论区互动）。
* **真实诱骗原话 / 界面文案**：

> **【GitHub 钓鱼仓库 README 模板原话（Twitch / Trovo 涨粉工具伪装）】**
> * `"DOWNLOAD"`（直译：「下载」）
> * `"ViewBot is a tool designed to increase views and engagement on social platforms through an automated system. The software product is designed to help promote content for both individual users and organizations looking to expand their online influence. ViewBot utilizes modern social media API techniques to provide native and natural looking interactions."`（直译：「ViewBot 是一款通过自动化系统提升社交平台观看量与互动率的工具。本软件旨在帮助个人与机构扩大线上影响力，利用现代社交媒体 API 技术提供原生、自然的互动效果。」）
> * `"Warning: The use of bots to artificially boost social media statistics may be against the terms of use of the respective platforms and may result in account lockout."`（直译：「警告：使用机器人人为刷高社交媒体数据可能违反各平台服务条款并导致账号被锁定。」——以假装客观的免责声明增强工具真实感）
>
> **【定向黑产/安全研究者钓鱼仓库标题】**
> * `"RisePro Stealer + HVNC Crack: The Ultimate Cybersecurity Threat"`（直译：「RisePro 窃密木马 + HVNC 破解版：终极网络安全威胁」）

![阶段 2 实景（报告原图）：幽灵账号 StarGhostSG 个人主页展示 253 个加星项目，集中为 ZBrush-Crack（134 星）等破解与作弊钓鱼仓库刷星造势](../../assets/report_screenshots/p1_perm/research-checkpoint-com-7ce267120b_da26f190.png)

![阶段 2 实景（报告原图）：恶意钓鱼仓库 sexydrift1/TWT-vWS 界面，以 62 个虚假星标、伪造软件界面截图、醒目 DOWNLOAD 按钮及大量 Twitch SEO 话题标签伪装正规开源工具](../../assets/report_screenshots/p1_perm/research-checkpoint-com-7ce267120b_3f9e661f.png)

#### 阶段 3：诱骗点击下载与加密压缩包/外链投递

* **行为序列与强迫交互**：
  1. 受害者被高星标、精致界面截图与「MIT 许可证」标识迷惑，点击 `README.md` 顶部的 `DOWNLOAD` 链接或按 YouTube 教程操作。
  2. 链接将受害者导向三类受控投递入口：
     * **加密 GitHub Release 模式**：跳转至第三方「发布账号」托管的密码保护压缩包（如 `Git_softwares_v1.1.2.7z`），或经 YouTube 视频指引前往 `clouds-folder[.]com` 下载密码保护包并手动输入密码 `2424` 解压，利用加密压缩规避托管平台与端侧防病毒扫描。
     * **失陷 WordPress 条件投递模式（Atlantida）**：点击后请求失陷 WordPress 站点 `carson.org.uk/gg1/index.php`，服务端校验 HTTP `Referer` 是否来自 GitHub 并过滤 Tor 出口及黑名单 IP，通过后再重定向至 `download.php` 下载恶意 HTML 应用程序 `Impress_V1.0.2.hta`。
     * **短链跳转模式（Rhadamanthys）**：点击 `goo.su/n8J4mOH` 或 `goo.su/rH3n` 短链，跳转下载外部站点托管的 `Loader-Installers.zip`（内含 `Loader Installer.exe`、`DriverUP.dll` 与 `CFG.ini`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * YouTube 教程视频向受害者逐步演示如何访问 `clouds-folder[.]com` 下载所谓的「免费版 Adobe Photoshop」加密压缩包，输入预设密码 `2424` 解压并运行其中的安装程序。

#### 阶段 4：端侧静默执行、进程注入与凭据资产收割

* **行为序列与强迫交互**：
  1. **Atlantida Stealer 链路**：受害者双击运行 `Impress_V1.0.2.hta` 后，脚本无窗口拉取并内存中加载 `.NET` 注入器，启动合法进程 `regasm.exe` 注入窃密载荷；木马随后通过明文通信向 `185.172.128[.]95` 回传本机 IP、桌面截屏 `Screenshot.jpeg`、`User Infromation.txt`、`Geo Information.txt`、`BrowserInfo.txt`、各浏览器 Cookies/历史记录、个人身份信息（PII）及加密货币钱包数据。
  2. **Rhadamanthys 链路**：受害者运行 `Loader Installer.exe` 后，Go 下载器向统计端上报感染并拉取两份密码为 `yanabibika` 的加密 RAR（`Tricky2.rar`、`Tricky.rar`），解压释放 `prezi-desktop-6-26-0.exe` 并注入系统合法程序 `BitLockerToGo.exe`，与 C2 `147.78.103[.]199:2529` 建立连接窃取敏感信息。
  3. **Lumma / RedLine 链路与账号反哺**：YouTube 假 Photoshop 及加密 Release 执行后落地 Lumma Stealer 或 RedLine Stealer；窃取所得的 GitHub、YouTube 与各类社媒账号凭据被进一步回流至黑市或直接并入 `Stargazers Ghost Network`，形成自我扩张闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **幽灵账号自动化验活与账户劫持特征**：
  * 逾 1,100 个幽灵账号名下存在同名规律仓库 `{username}1`，仅含 `LICENSE` 与内容固定为 `# {username}1\n1` 的 `README.md`，Check Point 判定其用于批量测试被盗账号凭据与写权限。
  * 对劫持仓库 `V-arc/Silverfish` 的提交元数据溯源显示：2021 年 2 月合法提交均位于 `UTC+8` 时区，而 2024 年 5 月 31 日账号资料更新（疑似生成新 GPG 密钥）后，6 月 2 日的恶意 `README.md` 提交时区突变为 `UTC+3`，证实真实开发者老号遭窃取并被编入网络。
* **Atlantida 多阶段无文件加载架构（HTA → MHTML → VBScript → PowerShell → .NET 注入）**：
  * `Impress_V1.0.2.hta` 在 HTML 正文中混杂大量截取自 StackOverflow 导航栏的无关 DOM 噪声以干扰静态查杀，核心通过带 `application="yes"` 属性的 `iframe` 加载托管于 `astrahebz.com/te/g.mhtml` 的远程文件。
  * MHTML 内嵌经混淆的 VBScript，通过 WMI `Win32_Process` 接口静默拉起 PowerShell 获取远程脚本 `useless.txt`。
  * PowerShell 阶段动态声明并调用 Windows API（`kernel32.dll!GetConsoleWindow` 与 `user32.dll!ShowWindow`）隐藏控制台窗口，随后借助 `System.Reflection.Assembly.Load` 从 `astrahebz.com/te/tetete.bin` 直接在内存反射加载 `.NET` 注入器。
  * `.NET` 注入器派生系统 `regasm.exe` 进程执行 Shellcode 注入释放 Atlantida Stealer；其网络协议采用未加密明文，先后连接 C2 `185.172.128[.]95` 的 `6666`（上报主机信息）与 `6665`（上传窃密压缩包）端口。
* **Rhadamanthys Go 下载器与进程注入特征**：
  * `Loader-Installers.zip` 解压后的 Go 下载器（`Loader Installer.exe`）先向 `147.45.44[.]73:1445/bibika1337?reason=` 发起 GET 请求登记感染（该面板以俄文展示「总启动 / 两周 / 一周 / 2日 / 单日」启动计数），再分别从 `147.45.44[.]73:1488/moa/Tricky2.rar` 与 `89.23.98[.]116:1444/Tricky.rar` 下载并以硬编码口令 `yanabibika` 解压出 `withya_MrAnon.cmd` 与 `prezi-desktop-6-26-0.exe`。
  * 二阶段 Go 加载器将 Rhadamanthys 载荷注入至系统合法路径 `C:\Windows\BitLockerDiscoveryVolumeContents\BitLockerToGo.exe` 后回连 C2 `147.78.103[.]199:2529`。
* **Lumma 打包路径泄露特征**：
  * Check Point 对 YouTube 伪装免费 Photoshop 视频画面逐帧审视，识别出攻击者构建目录路径 `C:\Users\Peresvet\DevelNextProjects\test\build\dist`，表明其借助 DevelNext 工具打包安装器外壳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: Stargazers Ghost Network](https://research.checkpoint.com/2024/stargazers-ghost-network)
