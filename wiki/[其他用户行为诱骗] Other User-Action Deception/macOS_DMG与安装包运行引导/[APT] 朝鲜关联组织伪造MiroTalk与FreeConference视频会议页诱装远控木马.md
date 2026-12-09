# [APT] 朝鲜关联组织伪造MiroTalk与FreeConference视频会议页诱装远控木马

* **攻击类型**：APT 社会工程与跨平台伪装软件诱装（朝鲜关联组织 `CL-STA-0240` / `CL-STA-240`「Contagious Interview」行动；伪装招聘面试邀约投递 Qt 编译的跨平台 `BeaverTail` 下载器/信息窃取器，并二阶段部署 `InvisibleFerret` Python 后门）
* **活跃时间与地区**：2023 年 11 月 Unit 42 首次披露该行动；2024 年 6 月（Medium 曝光 LinkedIn 假招聘案例）、2024 年 7 月起观测到采用 Qt 框架编译的新跨平台版本 `BeaverTail`，2024 年 8 月假招聘官 X 账号仍活跃，2024 年 10 月 9 日 Unit 42 公布完整技术分析；波及全球科技行业求职者、软件开发者及所属企业终端（含 LinkedIn、X/Twitter、Reddit 等社区用户），受影响面涵盖 Windows 与 macOS 双平台，针对 13 款主流浏览器加密货币钱包扩展及敏感开发/企业文件。
* **涉事软件与样本**：
  * **假冒招聘方身份**：`"Onder Kayabasi"`（X/Twitter 显示名 `Önder Kayabaşı`，自称金融服务行业招聘官，寻觅区块链、Web3 与智能合约开发者；同名 LinkedIn 账号后已下线）
  * **仿冒合法视频会议应用与伪装安装包**：`MiroTalk`（实时视频通话应用，伪装包 `MiroTalk.dmg` / `MiroTalk.msi`）、`FreeConference`（免费电话会议服务，伪装客户端登录窗）
  * **恶意家族与载荷**：`BeaverTail`（Qt 跨平台重写版下载器与窃密器，替代早期 JavaScript 版本）、`InvisibleFerret`（Python 多组件后门：初始下载器、主控/键盘记录/窃密载荷、`AnyDesk` 按需远控下载、浏览器凭据与信用卡窃密模块）
  * **C2 基础设施与投递路径**：C2 服务器 `95.164.17[.]24`（端口 `1224`，即 `95.164.17[.]24:1224`）、`185.235.241[.]208`；Python 运行时拉取路径 `hxxp://<c2_server>:1224/pdown`；`InvisibleFerret` 第一阶段拉取路径 `hxxp://<c2_server>:1224/client/<campaign_id>`；另配攻击者 FTP 服务器用于回传窃取文件
  * **针对的浏览器加密货币钱包扩展（Unit 42 报告指出共 13 款，下表列出报告核验清单）**：
    * Chrome：`nkbihfbeogaeaoehlefnkodbefgpgknn`（MetaMask Wallet）、`fhbohimaelbohpjbbldcngcnapndodjp`（BNB Chain Wallet / Binance）、`hnfanknocfeofbddgcijnmhnfnkdnaad`（Coinbase Wallet）、`ibnejdfjmmkpcnlpebklmnkoeoihofec`（TronLink Wallet）、`bfnaelmomeimhlpmgjnjophhpkkoljpa`（Phantom Wallet）、`aeachknmefphepccionboohckonoeemg`（Coin98 Wallet）、`hifafgmccdpekplomjjkcfgodnhcellj`（Crypto[.]com Wallet）、`jblndlipeogpafnldhgmapagcccfchpi`（Kaikas Wallet）、`acmacodkjbdgmoleebolmdjonilkdbch`（Rabby Wallet）、`dlcobpjiigpikoobohmabehhmhfoodbb`（Argent X - Starknet wallet）、`aholpfdialjgjfhomihkjbmgjidlcdno`（Exodus Web3 Wallet）
    * Microsoft Edge：`ejbalbakoplchlghecdalmeeeajnimhm`（MetaMask Wallet）
  * **完整 SHA-256 哈希清单**：
    * `BeaverTail` macOS DMG 磁盘镜像：`000b4a77b1905cabdb59d2b576f6da1b2ef55a0258004e4a9e290e9f41fb6923`、`9abf6b93eafb797a3556bea1fe8a3b7311d2864d5a9a3687fce84bc1ec4a428c`
    * `BeaverTail` macOS Mach-O 可执行文件：`0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132`、`d801ad1beeab3500c65434da51326d7648a3c54923d794b2411b7b6a2960f31e`
    * `BeaverTail` Windows MSI 安装包：`36cac29ff3c503c2123514ea903836d5ad81067508a8e16f7947e3e675a08670`、`de6f9e9e2ce58a604fe22a9d42144191cfc90b4e0048dffcc69d696826ff7170`、`fd9e8fcc5bda88870b12b47cbb1cc8775ccff285f980c4a2b683463b26e36bf0`
    * `BeaverTail` Windows EXE 可执行文件：`0621d37818c35e2557fdd8a729e50ea662ba518df8ca61a44cc3add5c6deb3cd`、`9e3a9dbf10793a27361b3cef4d2c87dbd3662646f4470e5242074df4cb96c6b4`、`d5c0b89e1dfbe9f5e5b2c3f745af895a36adf772f0b72a22052ae6dfa045cea6`
    * `InvisibleFerret` 相关组件（19 个）：`07183a60ebcb02546c53e82d92da3ddcf447d7a1438496c4437ec06b4d9eb287`、`10f86be3e564f2e463e45420eb5f9fbdb14f7427eac665cd9cc7901efbc4cc59`、`1c218d15b35b79d762b966db8bc2ca90fc62a95903bd78ac85648de1d828dbce`、`34170bda5eb84d737577096438a776a968cb36eff88817f12317edcb9d144b35`、`4343fa4e313a61f10de08fa5b1b8acb98589faf5739ab5b606f540983b630f79`、`486a9a79bbb81abee2e81679ace6267c3f3e37d9b8c8074f9ec7aebc9be75cdd`、`589e22005aa166b207a7aa7384dd3c7f90b71775688e587108801c3894a43358`、`5e820d8b2bd139b3018574c349cd48ce77e7b31cf85e9462712167fcab99b30a`、`6e065f1e4d1d8232da5de830d270a13fff8284a91e81c060377ebe66aa75d81d`、`8563eecbc85a0c43b689b9d9f31fe5977e630c276dee0d7dbfe1a47ab1ab4550`、`8de446957ce96826628c88da9fd4e7ff9d6327d8004afc4e9e86d59e7d6948dc`、`9ece783ac52c9ec2f6bdfa669763a7ed1bbb24af1e04e029a0a91954582690cf`、`a69e89a62203b8f2f89ec12a13e46c71b6b4d505deb19527ff73fd002df9bc6b`、`ad8a819d7b68905fa6a8425295755c329504dd0bb48b2fba8dd17e54562b0c6f`、`b9be6b0ac414ac2a033c17c3ac649417e97e5d0580db796a8ff55169299de50e`、`cde5afd20b7bb5c9457b68e02c13094125025fb974df425020361303dc6fcdfc`、`d0a5b9dc988834cc930624661e6e7dd1943d480d75594fff0f4bc39d229c5999`、`e0568196f1494137a5bbee897a37bc4fe15f87175b57a30403450a88486190c4`、`f08e88c7397443e35697e145887af2683a83d2415ccd0c7536cea09e35da9ef7`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒猎头在求职与社交平台物色开发者并邀约线上技术面试

* **行为序列与强迫交互**：
  1. 朝鲜关联威胁行为体 `CL-STA-0240`（`Contagious Interview` 行动）伪装成潜在雇主或金融服务行业招聘官（如 2024 年 6 月 Medium 披露案例中使用的 LinkedIn 假身份 `"Onder Kayabasi"`，其关联 X/Twitter 账号 `Önder Kayabaşı` 至 2024 年 8 月仍保持活跃，专门搜寻区块链、Web3 与智能合约开发岗位求职者）。
  2. 攻击者通过求职平台及社区（LinkedIn、X、Reddit `r/webdev` 等）主动联系软件开发者，抛出远程技术面试或编码测试邀约，将受害者引导至线上视频面试流程（部分早期受害者察觉异常并在虚拟环境中运行其代码，发现代码回连 C2 `95.164.17[.]24:1224`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假招聘官账号 `Önder Kayabaşı` 在 X 平台公开展示金融服务行业招聘者资料，宣称正在招聘区块链（blockchain）、Web3 与智能合约（smart contract）专业人才；在 LinkedIn 接触求职者后安排线上技术面试，并借面试/编码测试流程游说目标下载并执行恶意软件或恶意代码。

#### 阶段 2：投递仿冒 MiroTalk 与 FreeConference 视频会议安装程序

* **行为序列与强迫交互**：
  1. 攻击者自 2024 年 7 月起将原先以 JavaScript 编写的 `BeaverTail` 改用跨平台 Qt 框架重新编译，使用同一套源码同时生成面向 Windows 与 macOS 的原生安装程序，并伪装成合法视频会议工具 `MiroTalk` 与 `FreeConference`。
  2. 在安排在线面试的环节，攻击者诱导求职者下载伪装成视频会议客户端的安装包：
     * **Windows 端**：下发伪装安装包 `MiroTalk.msi`（或 `FreeConference` 主题安装包），双击后弹出高度仿真的 MiroTalk 安装向导界面完成释放与安装。
     * **macOS 端**：下发伪装磁盘镜像 `MiroTalk.dmg`，诱导受害者挂载磁盘镜像并运行其中的安装程序包（由于涉及未受信任安装包/侧载应用，需受害者在本地放行执行）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以参与线上招聘面试为由，向目标投递伪装成 `MiroTalk` 实时视频通话应用或 `FreeConference` 免费会议客户端的安装包（macOS 端为 `MiroTalk.dmg`，Windows 端为 `MiroTalk.msi`），引导用户完成安装向导以接入视频通话。

#### 阶段 3：首次启动弹出高仿会议登录界面掩护后台执行

* **行为序列与强迫交互**：
  1. 恶意安装完成后，受害者首次双击打开伪装的 `MiroTalk` 或 `FreeConference` 应用时，程序在前台渲染出逼真的图形用户界面（GUI）：对应展现 `FreeConference.com` 账号登录窗口或 `MiroTalk` 登录界面，诱导受害者输入账号或停留在登录交互界面。
  2. 在前端图形登录窗口维持「正常视频会议客户端」假象的同时，恶意载荷在后台无任何可见提示地静默启动多阶段窃密与远控流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装完成首次启动后，程序在前台弹出仿冒 `FreeConference.com` 或 `MiroTalk` 的图形化登录界面窗口（fake login window），促使受害者误认为正常会议软件等待入会登录，同时后台静默执行恶意逻辑。

#### 阶段 4：跨平台搜刮浏览器密码与 13 款加密钱包并部署 InvisibleFerret 后门

* **行为序列与强迫交互**：
  1. **本地凭据与钱包资产窃取（BeaverTail）**：Qt 版 `BeaverTail` 在后台静默收集主机信息，在 macOS 端窃取浏览器保存的密码，并在 Windows 与 macOS 双端检索 13 款目标加密货币钱包浏览器扩展数据（涵盖 Chrome 与 Microsoft Edge 中的 MetaMask、BNB Chain Wallet、Coinbase Wallet、TronLink、Phantom、Coin98、Crypto[.]com、Kaikas、Rabby、Argent X、Exodus Web3 等），随后回传至 C2 服务器（如 `95.164.17[.]24:1224`、`185.235.241[.]208`）。
  2. **下载便携式 Python 与二阶段后门（InvisibleFerret）**：数据外传后，`BeaverTail` 向 `hxxp://<c2_server>:1224/pdown` 发起请求下载 Python 运行时环境，随即从 `hxxp://<c2_server>:1224/client/<campaign_id>` 下载 `InvisibleFerret` Python 后门的第一阶段下载器并执行，进一步拉取主载荷与浏览器窃密组件。
  3. **长期远控与开发/企业数据外渗**：`InvisibleFerret` 主载荷完成主机指纹采集、键盘记录、远程命令执行，并可按需下载安装 `AnyDesk` 客户端扩展远控通道；新版载荷在 `ssh_env` 与 `ss_ufind` 命令中遍历 Windows `C:\`–`G:\` 盘（或类 Unix 用户主目录 `~`）收集排除 `node_modules` 后的全部 `.env` 敏感环境配置文件，并通过系统原生搜索命令（`findstr` / `find`）定位目标文件回传至攻击者 FTP 服务器，进而威胁受感染求职者所在企业的内部数据安全。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **跨平台 Qt 架构演进**：相比 2023 年 11 月披露的 JavaScript 版本 `BeaverTail`，2024 年 7 月后观测到的新版本采用 Qt 框架编写，使攻击者能够基于单一源码同步编译出 Windows（`.msi`/`.exe`）与 macOS（`.dmg`/Mach-O）可执行程序，并新增了 macOS 浏览器密码窃取及扩展至 13 款加密货币钱包扩展的针对性收集逻辑。
* **两阶段载荷拉取协议**：
  * 第一阶段 `BeaverTail` 硬编码 C2 端口 `1224`，按序访问 `hxxp://<c2_server>:1224/pdown` 部署 Python 解释器及依赖，再请求 `hxxp://<c2_server>:1224/client/<campaign_id>` 落地执行 `InvisibleFerret` 初始下载器，以保证跨平台执行一致性。
* **InvisibleFerret 命令迭代与平台适配（MiroTalk 投放版 vs. FreeConference 投放版对比）**：
  * `ssh_cmd` 命令逻辑演进：早期由假 `MiroTalk` 安装包投放的版本在参数为 `delete` 时关闭会话并向 C2 发送 `[close]`；后续由假 `FreeConference` 安装包投放的版本则会检测操作系统类型，Windows 下调用 `taskkill` 终止 `python.exe`，非 Windows 系统调用 `killall` 终止 Python 进程。
  * `ssh_env` 敏感文件收集范围扩展：早期版本仅收集 Windows `Documents` / `Downloads` 目录及非 Windows `/home` / `/Volumes` 目录文件并上传至 FTP；新版本在 Windows 下遍历 `C:\`、`D:\`、`E:\`、`F:\`、`G:\` 所有子目录（排除 `node_modules`），在其他系统下遍历 `~` 主目录（排除 `node_modules`），专门搜刮开发者常用的 `.env` 凭据与密钥文件。
  * `ssh_upload` 子命令 `ss_ufind` 性能优化：旧版先枚举全部文件名再由 Python 过滤匹配模式；新版直接调用 Windows 原生 `findstr` 或 macOS 原生 `find` 命令按模式检索文件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: DPRK Lures Job Seekers via Fake MiroTalk & FreeConference Apps](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters)
  * [Group-IB: APT Lazarus BeaverTail Video Calls Campaign](https://www.group-ib.com/blog/apt-lazarus-python-scripts)
* [North Korean Hackers Update Native BeaverTail Malware in MiroTalk.dmg for macOS](https://thehackernews.com/2024/07/north-korean-hackers-update-beavertail.html)
* [Acronis TRU Cybersecurity Digest: North Korean Hackers Delivering Updated BeaverTail macOS Stealer via Fake MiroTalk.dmg - Acronis](https://www.acronis.com/en/tru/posts/msp-cybersecurity-news-digest-july-29-2024)
* 本地真实样本总库归档（SHA-256 `9ece783ac52c9ec2f6bdfa669763a7ed1bbb24af1e04e029a0a91954582690cf`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AmosStealer_9ece783ac52c9ec2f6bdfa669763a7ed1bbb24af1e04e029a0a91954582690cf.zip`；静态特征：keychain_steal
* 本地真实样本总库归档（SHA-256 `d801ad1beeab3500c65434da51326d7648a3c54923d794b2411b7b6a2960f31e`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Lazarus_d801ad1beeab3500c65434da51326d7648a3c54923d794b2411b7b6a2960f31e.zip`；静态特征：keychain_steal
* 本地真实样本总库归档（SHA-256 `9abf6b93eafb797a3556bea1fe8a3b7311d2864d5a9a3687fce84bc1ec4a428c`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_9abf6b93eafb797a3556bea1fe8a3b7311d2864d5a9a3687fce84bc1ec4a428c.zip`
