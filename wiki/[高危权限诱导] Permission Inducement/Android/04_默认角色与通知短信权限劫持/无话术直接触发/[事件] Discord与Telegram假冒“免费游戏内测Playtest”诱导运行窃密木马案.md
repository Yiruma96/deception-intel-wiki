# [事件] Discord与Telegram假冒“免费游戏内测Playtest”诱导运行窃密木马案

* **攻击类型**：游戏社群账号盗用裂变 + 假冒“未发布游戏内测（Playtest）”与“空投挂机外挂（Farm Bot / Autoclicker）”社工诱导 + Windows `Lumma Stealer` 窃密木马（含 FTP 加密压缩包加载器与进程镂空注入）及 Android `Ratel` 间谍木马（强制设为默认短信应用与通知隐藏窃取）
* **活跃时间与地区**：ESET 于 2024 年 7 月 23 日披露针对《Hamster Kombat》玩家的跨平台战役（C2 最早活跃于 2024 年 4 月）；Bitdefender 于 2026 年 3 月 30 日披露假游戏内测骗局持续活跃 · 全球 Discord、Steam、YouTube 及 Telegram 玩家与加密游戏社群（其中 `Ratel` 重点针对俄语区用户及俄罗斯联邦储蓄银行 `Sberbank Russia`） · 披露指标：《Hamster Kombat》热度期间（2024 年 6 月官方宣称活跃用户达 1.5 亿、X 粉丝超 1,000 万、Telegram 公告频道订阅超 5,000 万），ESET 捕获 1 个伪装 APK、18 个 Windows 恶意样本、7 个仿冒应用商店域名、19 个 Lumma Stealer 及相关 C2 端点，`Ratel` 硬编码隐藏超过 200 款应用通知；Bitdefender 披露围绕《Sand》《Battlefield 6》《Chemia》等多款游戏的假内测/Stealer 感染链
* **涉事软件与样本**：
  * **Android 间谍木马 `Android/Spy.Ratel.A`**：
    * 传播频道：`https://t[.]me/hamster_easy`（`HAMSTER EASY`）；样本：`Hamster.apk`（SHA-1：`ACD260356E3337F775E1AA6259B55E2D3BB11F80`）；C2：`http://77.91.124[.]14:260`（托管商 Daniil Yevchenko，首次发现于 2024-05-11）
    * 高危权限：通知访问权限（Notification Access）与**默认短信应用（Default SMS App）**权限；广播监听 `SMS_RECEIVED`、`SMS_DELIVER`、`PACKAGE_REMOVED`、`PACKAGE_REPLACED`、`PACKAGE_ADDED`、`PACKAGE_CHANGE`
  * **仿冒应用商店广告网站**：`www.hamsterkombat-ua[.]pro`、`hamsterkombat-win[.]pro`、`www.hamster-ua[.]pro`、`www.ua-hamster-kombat[.]pro`、`www.hamster-kombat-ua[.]pro`、`www.hamstercasino-ua-on[.]pro`
  * **Windows `Lumma Stealer` 伪装游戏辅助/内测样本（共 18 份 SHA-1）**：
    * 代表样本：`Setup.exe`（`C51266A3F6098489764579C4A62B8509249F00E5`，`Win32/Kryptik.HWZI`）、`Hamster-Kombat.exe`（`7BE8D85301C9CCE3945561878C924908A8E1F714`，`Win32/Kryptik.HXDB`）、`AUTOCLICKER.exe`（`6F14278BC5DEA7803C9D3780BCA2BDB63A854F16`，`Win32/GenKryptik.GXGC`）、`HAMSTER KOMBAT BALANCE HACK.exe`（`812799738C18ACB88D5C9987CBFBB678C35142D8`，`Win32/Kryptik.HXDV`）、`Hamster-Kombat-NEW.exe`（`B11B1CD89EA5F0D562D18278278EE247B18190E9`）、`Setup_v1.1.2.exe`（`46A83FBCF1AA068C8F6C46AE239ABE968094E0ED`，`WinGo/TrojanDropper.Agent.CW`）、`Open.exe`（`2E257D5ABB0E76AB57A0D6AE470340F71738480F`）、`update.exe`（含 `91351285CB1448D22C883BC9DC1273CA46E3C90A`、`2B17E3A93A59E4F9350FEF831456C9F02ACF9A75`、`9DEB6D5E9209A9EC2B8D12972225B6A2166387EA`、`16B815C14941ECFE164BDF074F47817DCB90CCBF`、`78F1B8C6087348EC83B7F85EEFDEEC5DB506D851`、`FE51C824245FFE8CB509B73C25CDF02871A38F1A`、`592215355FB25521FD7664B9EC017B1CA2FEA73B`、`92B028A302FAA31BDB788DA3C511983AD5B08084`）、Python 下载器 `Run.exe`（`12B0BD4B2F1EB173B782B98C89BA6880C6F88056`、`F79C575D0D887427B7B38ECBFB42046270FB89E8`）与 `Install.exe`（`3021E974D78544E62F43E5E0059EBC879594E55C`）
    * 滥用代码签名证书：`NVIDIA Corporation`（序列号 `0997C56CAA59055394D9A9CDB8BEEB56`，指纹 `15F760D82C79D22446CC7D4806540BF632B1E104`，有效期 `2023-01-13` 至 `2026-01-16`）
    * FTP 加密压缩包密码：`crypto123`；C2 基础设施：`146.19.207[.]14` 及 18 个 `.shop` 域名（`incredibleextedwj[.]shop`、`productivelookewr[.]shop`、`tolerateilusidjukl[.]shop`、`shatterbreathepsw[.]shop`、`detailbaconroollyws[.]shop`、`horsedwollfedrwos[.]shop`、`patternapplauderw[.]shop`、`understanndtytonyguw[.]shop`、`liabiliytshareodlkv[.]shop`、`notoriousdcellkw[.]shop`、`conferencefreckewl[.]shop`、`flourhishdiscovrw[.]shop`、`meltedpleasandtws[.]shop`、`varianntyfeecterd[.]shop`、`snaillymarriaggew[.]shop`、`thidrsorebahsufll[.]shop`、`distincttangyflippan[.]shop`、`greentastellesqwm[.]shop`、`considerrycurrentyws[.]shop`、`corruptioncrackywosp[.]shop`、`negotitatiojdsuktoos[.]shop`、`museumtespaceorsp[.]shop`、`stickyyummyskiwffe[.]shop`、`vivaciousdqugilew[.]shop`）
  * **假内测骗局被仿冒/波及游戏**：《Sand》（假内测重定向至高仿 Steam 登录页）、《Battlefield 6》（借泄密与社区热度散播钓鱼站）、《Chemia》（在 Steam 平台直接分发含窃密木马与后门的内测构建包，玩家需主动申请内测资格）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗号私信邀约内测或借热门“链游空投”开设伪装频道/仓库

* **行为序列与强迫交互**：
  1. **Discord / Steam / YouTube 假内测线（Bitdefender 披露）**：攻击者冒充游戏开发工作室，或直接利用已被盗取的好友账号，通过 Discord 私信、Steam 消息或 YouTube 评论区主动搭讪玩家，甚至先花费数月与目标建立“线上好友”关系以消除戒心，随后声称某款尚未公开发售的独立游戏或热门大作（如《Sand》《Battlefield 6》）正在招募早期封闭测试（Playtest / Beta Access），提供“名额有限”的内部试玩邀请。
  2. **Telegram 与 GitHub 假外挂/安装包线（ESET 披露）**：2024 年中，借助 Telegram 点击类链游《Hamster Kombat》计划在 TON 网络发币空投的 1.5 亿玩家热潮，攻击者一方面开设非官方 Telegram 频道 `t[.]me/hamster_easy` 分发冒牌安卓客户端 `Hamster.apk`，同时搭建一批仿冒应用商店下载页（`hamsterkombat-ua[.]pro` 等）诱导点击 `Install` / `Open` 跳转广告；另一方面在 GitHub 批量创建不含源代码的仓库，声称提供能够自动挂机刷金币（提高“每小时收益”）的《Hamster Kombat》Farm Bot 与 Autoclicker 工具（如 `AUTOCLICKER.exe`、`HAMSTER KOMBAT BALANCE HACK.exe`），利用 Release 或外部网盘链接分发 Windows 载荷。
* **真实诱骗原话 / 界面文案**：

> **【假游戏内测话术关键词与仿冒按钮文案】**
> * 假内测常见诱饵短语：`"early access"`（“抢先体验”）、`"limited slot"`（“名额有限”）、`"playtest"` / `"beta access"`（“封闭测试 / Beta 测试资格”）
> * 仿冒《Hamster Kombat》商店页按钮：`Install`（“安装”）、`Open`（“打开”）
>
> **【原文转述话术】**
> * Bitdefender 报告指出，诈骗分子会以随意且私人化的口吻私信玩家，模仿真实开发者的沟通方式，告知其“有一个新的独立游戏项目正在寻找测试人员”，或提供早期版本的“有限名额（'limited slot'）”邀约；在部分攻击中，还会将玩家拉入充斥着机器人和虚假活跃度的 Discord 服务器，或跳转至高仿 Steam 的网站以营造真实游戏社区的假象。

#### 阶段 2：诱导运行未签名安装器、加密压缩包或登录高仿 Steam 钓鱼页

* **行为序列与强迫交互**：
  1. **Playtest 安装包与假 Steam 登录页**：在 Discord/Steam 私信诱导下，受害者点击链接打开高仿 Steam 的游戏介绍与登录页（输入账号密码及会话令牌直接被钓鱼页面窃取），或下载包装为 ZIP 压缩包/安装器的所谓“playtest build”。在《Chemia》案例中，玩家甚至在 Steam 平台内申请并下载到包含窃密木马与后门的内测构建。
  2. **Windows Python 假安装器引导**：运行从 GitHub 仓库下载的《Hamster Kombat》自动化脚本后，Python 打包的假安装器（PyInstaller 或 Nuitka 编译）弹出图形安装界面，诱导受害者点击 `I agree`（我同意）按钮；点击后程序静默连接 FTP 服务器，下载带密码保护的 ZIP 压缩包（密码为 `crypto123`），并在本地解压出内嵌 `Lumma Stealer` 的 C++ 或 Go 加密加载器，窗口关闭时向 C2 上报点击 `I agree` 与运行时间戳（代码注释为 `report to telegramm`）。
* **真实诱骗原话 / 界面文案**：

> **【Windows 假安装器界面按钮文案】**
> * `I agree`（“我同意”）

#### 阶段 3：端内无游戏界面强索默认短信/通知权，或进程镂空释放窃密载荷

* **行为序列与强迫交互**：
  1. **Android `Ratel` 无界面强迫授权**：受害者从 Telegram 频道安装 `Hamster.apk` 并打开后，发现应用**完全没有《Hamster Kombat》游戏界面与功能**，而是立即连续弹出系统授权框，强迫用户授予**通知访问权限（Notification Access）**并将该恶意应用设为**默认短信应用（Default SMS App）**。
  2. **Windows `Lumma Stealer` 多语言免杀加载**：
     - **C++ 加载器**：将 RC4 加密的 `Lumma Stealer` 载荷内嵌于可执行文件中，运行时创建合法进程 `C:\Windows\Microsoft.NET\Framework\v4.0.30319\RegAsm.exe` 并实施进程注入；部分样本甚至滥用了有效期内（2023-01-13 至 2026-01-16）的 `NVIDIA Corporation` 代码签名证书以绕过信任校验。
     - **Go 加载器**：内嵌 AES-GCM 加密的 `Lumma Stealer`，利用魔改混淆的 `go_libpeconv` 库对 `C:\Windows` 目录下找到的第一个 `.exe` 文件执行进程镂空（Process Hollowing）。
* **真实诱骗原话 / 界面文案**：原文未披露 `Ratel` 在权限引导框中附带的自定义说明文案（应用本身无正常游戏 UI，启动即直接拉起系统级通知读取与默认短信接管请求）。

#### 阶段 4：短信控制与银行查余盗刷、全量凭据外传及好友账号裂变扩散

* **行为序列与强迫交互**：
  1. **Android `Ratel` 通知屏蔽与短信指令窃资**：
     - 连入 C2（`http://77.91.124[.]14:260`）获取控制端手机号后，自动向外发送 `"Привет! Набери мне: logID"` 完成上线注册。
     - 借助默认短信应用权限，接受攻击者短信指令对外发送短信或拨打电话；还会向 `900` 号码发送俄语指令 `"баланс"` 查询受害者俄罗斯联邦储蓄银行（Sberbank Russia）账户余额，以此筛选高价值目标。
     - 滥用通知访问权限，依据硬编码列表静默拦截并隐藏超过 200 款常用应用（涵盖 Telegram、WhatsApp、短信、社交、支付与系统工具等）的通知横幅，使受害者在资金被用于代付付费订阅或服务扣费时无法察觉确认短信；同时将列表外应用的通知悉数转发至 C2 以便持续扩充屏蔽名单。
  2. **Windows `Lumma Stealer` 秒级窃密与社交裂变**：
     - 窃密载荷在几秒内提取浏览器保存的密码、会话 Cookie、双因素认证（2FA）浏览器扩展数据、身份验证令牌、电子邮件、财务信息及加密货币钱包资产，回传至 Cloudflare 掩护下的 `.shop` 域名 C2 集群。
     - 攻击者随即接管受害者的 Discord、Steam 或社交账号，向其好友列表与联系人批量发送相同的“免费游戏内测”私信，形成自动化盗号裂变传播。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的额外诱骗文案（后台静默屏蔽通知、查余扣费与好友列表自动发信裂变）。

---

### 真实样本静态逆向与代码对抗特征

* **`Android/Spy.Ratel.A`（`Hamster.apk`）核心对抗逻辑与通知屏蔽特征**：
  * **持久化广播监听**：注册 `SMS_RECEIVED`、`SMS_DELIVER`、`PACKAGE_REMOVED`、`PACKAGE_REPLACED`、`PACKAGE_ADDED`、`PACKAGE_CHANGE` 系统广播自唤醒。
  * **C2 上线与 Sberbank 余额探测指令**：
    - 上线短信模板：`"Привет! Набери мне: logID"`（意为“你好！给我回电”）
    - 余额查询短信：向号码 `900` 发送 `"баланс"`（意为“余额”）
  * **200+ 应用通知隐藏硬编码名单（节选）**：包含 `org.telegram.messenger`、`org.telegram.plus`、`com.whatsapp`、`com.whatsapp.w4b`、`com.discord`、`com.google.android.apps.messaging`、`com.android.messaging`、`com.android.incallui`、`com.android.settings`、`com.android.vending` 等 200 余个包名，命中则仅拦截隐藏而不向用户显示，未命中则转发至 `http://77.91.124[.]14:260`。
* **Windows `Lumma Stealer` 三形态加密加载器（ESET 逆向披露）**：
  * **C++ 形态**：RC4 解密内嵌载荷后注入新建的 `C:\Windows\Microsoft.NET\Framework\v4.0.30319\RegAsm.exe`。
  * **Go 形态**：AES-GCM 解密后调用混淆版 `go_libpeconv` 对 `C:\Windows\*.exe` 首个匹配文件实施进程镂空（`T1055.012`）。
  * **Python 形态（PyInstaller / Nuitka）**：GUI 诱导点击 `I agree` 后通过 FTP 拉取密码为 `crypto123` 的加密 ZIP（内含 C++/Go 载荷），并在窗口关闭时上报点击与运行时间戳（源码内含拼写错误注释 `report to telegramm`）。
  * **伪造/盗用数字签名**：使用 `NVIDIA Corporation` 签名证书（Serial `0997C56CAA59055394D9A9CDB8BEEB56`，Thumbprint `15F760D82C79D22446CC7D4806540BF632B1E104`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Fake Game Playtest Scam Explained - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/fake-game-playtest-scam)
  * [The tap-estry of threats targeting Hamster Kombat players - ESET](https://www.eset.com/blog/en/research/tap-estry-threats-targeting-hamster-kombat-players)
