# [APT] 朝鲜APT虚假面试与仿冒会议软件命令执行诱骗

* **攻击类型**：招聘社工诱骗 / ClickFix 命令诱导与跨平台端侧恶意软件投递
* **活跃时间与地区**：2022 年 12 月起持续活跃，2024–2026 年密集演进 · 全球范围（重点波及北美、欧洲、日本、拉美及斯里兰卡等地的 Web3、加密货币 CeFi/DeFi、AI 研发与软件开发从业者，覆盖 Windows、macOS、Linux）· 定量指标：2024 年朝鲜威胁行为体涉加密窃密总额约 13 亿美元；Sekoia 统计 184 份虚假面试邀请涉及 14 家加密机构（其中 9 家为 Coinbase、Kraken、Bybit 等 CeFi 平台）；Silent Push 查明 `blocknovas[.]com` 宣称 14 名成员、关联 17 个 GitHub 恶意评估仓库及 19 个 Astrill VPN 出口 IP；NVISO 追踪到单条 Pastebin 中转载荷浏览超 400 次、内嵌 1,000 个编码 URL；Mandiant 在单起 UNC1069 入侵中于单台宿主机检出 7 个独立恶意软件家族。
* **涉事软件与样本**：归因团伙为朝鲜关联集群 Contagious Interview（Famous Chollima / CL-STA-240 / DeceptiveDevelopment / UNC1069 / Lazarus / DEV#POPPER / Void Dokkaebi）；伪造企业与招聘站包括 `blocknovas[.]com`（BlockNovas LLC，注册于新墨西哥州，登记南卡罗来纳州废弃空地地址 `2001 Augusta Rd, Warrenville, SC`）、`apply-blocknovas[.]site`、`angeloper[.]com` / `angeloperonline[.]online`、`softglide[.]co`、`lenvny[.]com`、`advisorflux[.]com`、`assureeval[.]com`、`carrerlilla[.]com`、`vid-crypto-assess[.]com`、`zoom[.]uswe05[.]us`；仿冒会议应用与开发诱饵包括 `MiroTalk.dmg` / `MiroTalk.msi`（克隆自合法 `meet.no42.org`）、FreeConference、Zoom、Web3 游戏 `Chessfi`、恶意 npm 包 `node-nvm-ssh`、VS Code 扩展 Mercer Onboarding Helper、`DriverPackX.app` / `RDriverUpdate`；核心恶意载荷家族包括 BeaverTail（JavaScript 与 Qt/C++ 跨平台版）、InvisibleFerret、OtterCookie（v1–v5）、GolangGhost / PylangGhost / WeaselStore / FlexibleFerret / FrostyFerret、TsunamiKit、Tropidoor、AkdoorTea、Beaconing agent，以及 UNC1069 链路中的 WAVESHAPER、HYPERCALL、HIDDENCALL、SUGARLOADER、SILENCELIFT、DEEPBREATH、CHROMEPUSH；关键 C2 与中转基础设施包括 `95.164.17[.]24:1224`、`185.235.241[.]208`、`37.211.126[.]117` / `37.221.126[.]117`、`172.86.88[.]188`、`23.227.202[.]244:1224`、`146.70.253[.]107:1224`、`lianxinxiao[.]com`、`api.smartdriverfix[.]cloud`、`easydriver[.]cloud`、`api.camdriversupport[.]com`、`mylingocoin[.]com`、`supportzm[.]com`、`zmsupport[.]com`、`support-zoom[.]us`、`cmailer[.]pro` 及滥用的合法服务（GitHub、GitLab、Bitbucket、JSON Keeper、JSONsilo、`npoint[.]io`、Pastebin、Dropbox、Tor `.onion`）；代表性 SHA-256：`9abf6b93eafb797a3556bea1fe8a3b7311d2864d5a9a3687fce84bc1ec4a428c`、`0f5f0a3ac843df675168f82021c24180ea22f764f87f82f9f77fe8f0ba0b7132`、`ef9f49f14149bed09ca9f590d33e07f3a749e1971a31cb19a035da8d84f97aa0`、`ba81429101a558418c80857781099e299c351b09c8c8ad47df2494634a5332dc`、`b7b9e7637a42b5db746f1876a2ecb19330403ecb4ec6f5575db4d94df8ec79e8`、`9d9a25482e7e40e8e27fdb5a1d87a1c12839226c85d00c6605036bd1f4235b21`、`83c145aedfdf61feb02292a6eb5091ea78d8d0ffaebf41585c614723f36641d8`、`d19ac8533ab14d97f4150973ffa810e987dea853bb85edffb7c2fcef13ad2106`、`b525837273dde06b86b5f93f9aec2c29665324105b0b66f6df81884754f8080d`、`c8f7608d4e19f6cb03680941bbd09fe969668bcb09c7ca985048a22e014dffcd`、`b452c2da7c012eda25a1403b3313444b5eb7c2c3e25eee489f1bd256f8434735`、`1a30d6cdb0b98feed62563be8050db55ae0156ed437701d36a7b46aabf086ede`、`603848f37ab932dccef98ee27e3c5af9221d3b6ccfe457ccf93cb572495ac325`、`c3e5d878a30a6c46e22d1dd2089b32086c91f13f8b9c413aa84e1dbaa03b9375`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高薪招聘建联、伪造空壳生态与沉没成本铺垫

* **行为序列与强迫交互**：
  1. **多平台招聘人设触达**：攻击者利用伪造或被劫持账号在 LinkedIn、X、Telegram、Freelancer、Upwork、Fiverr、CryptoJobsList、Guru 等平台冒充招聘官、Web3 投资人或企业高管（如 Unit 42 追踪的 `Onder Kayabasi`、Silent Push 披露的 `Mehmet Demir` / `Bigrocks918` 与 `Ramon Mckenzie`、NVISO 追踪的 `Dr. med Hubert Buschmann`），以高薪远程岗位或外包项目接洽软件工程师、AI 研究员及 CeFi/DeFi 业务人员。
  2. **成建制空壳公司与仿冒招聘平台背书**：以 `blocknovas[.]com` 为例，团伙在美注册空壳公司并使用 Remaker AI 生成及盗用真实人物头像伪造团队履历；在 `lenvny[.]com` 上完整仿冒 Lever 招聘系统，展示 AI 行业徽章、竞品对比图及 Anthropic、Yuga Labs、Anchorage Digital 等知名机构虚假职位，借所谓“AI 简历解析”收集真实简历与 GitHub/LinkedIn 账号。
  3. **多起已证实诱骗样本与受害经过**：
     * **开发者“topninja”被盗案（2024-09-18）**：在 Freelancer 承接带有“已验证付款”标识的 Web3 后端合同后，受邀拉取 GitLab 仓库并运行代码，导致 MetaMask 钱包被盗。
     * **开发者 Junaid Khan 遇袭案（2024-09-23）**：自称 BlockNovas 员工 `Ramon Mckenzie` 邀其对 `gitlab.blocknovas[.]com/super/nyx1.2upgrade-test-public` 代码微调做技能测试，受害者运行后察觉异常隐藏载荷。
     * **斯里兰卡某机构渗透案（Talos，2025-10）**：员工疑在 Fiverr 接单或参与虚假面试时克隆 Bitbucket 上被篡改的 `Chessfi` 多人加密棋牌项目并运行 `npm install`，触发 `node-nvm-ssh` 恶意依赖链。
     * **UNC1069 劫持高管 Telegram 案（Mandiant，2026-02）**：攻击者劫持某加密公司高管 Telegram 账号建立信任，通过 Calendly 预约 30 分钟会议并导向仿冒域名 `zoom[.]uswe05[.]us`。
  4. **沉没成本筛选漏斗**：在 ClickFake Interview（`apply-blocknovas[.]site`、`lenvny[.]com` 等）中，候选人先需签署“通话录制与外部评估同意书”，填写英语水平、工作经历、过往雇主及 3 道开放性行业问题，最后进入“1–3 分钟自我介绍视频录制”环节。
* **真实诱骗原话 / 界面文案**：

> **【虚假招聘平台与视频录制前置引导文案（`apply-blocknovas[.]site` / `gitlab.blocknovas[.]com` / `lenvny[.]com`）】**
> * `"Apply for Exciting Opportunities in Blockchain and Crypto"`（申请区块链与加密货币领域的精彩职位机会）
> * `"In the next step, you will be asked to create a short video introduction of yourself, so please be prepared to share a little about your background and why you’re interested in this role. Make sure you’re in a quiet environment and ready to focus."`（在下一步中，您将被要求录制一段简短的自我介绍视频，请准备好介绍您的个人背景以及对该职位感兴趣的原因。请确保处于安静环境并集中注意力。）
> * `"We will review your application carefully. Take a break and have a coffee, We'll get in touch with you soon to let you know the status."`（我们会仔细审阅您的申请。请休息片刻喝杯咖啡，我们很快会联系您告知进展。）
> * `"Record Your Video Introduction"` / `"Keep your introduction between 1-3 minutes"` / `"Ensure good lighting and clear audio"`（录制您的视频介绍 / 时长保持在 1–3 分钟 / 确保光线充足、音频清晰）
>
> **【仿冒会议客户端宣传文案（`mirotalk[.]net` 克隆站）】**
> * `"start your next video call with a single click. No download, plug-in, or login is required."`（一键开启您的下一次视频通话。无需下载、插件或登录。）

---

#### 阶段 2：诱导运行笔试代码库或触发“音视频故障”

* **行为序列与强迫交互**：
  1. **技术评估投毒路径（Code-Repo / IDE）**：针对研发人员，引导其克隆 GitHub/GitLab/Bitbucket 仓库（如房地产租售、DeFi 平台、`Chessfi`、`GoldenCity` 等演示项目）执行 `npm install` 启动测试，或在 Visual Studio Code 中打开仓库并点击“信任作者（Trust Repository Author）”，触发 `.vscode/tasks.json` 自动运行预置任务脚本。
  2. **仿冒视频会议软件路径（Trojanized App）**：引导受害者从克隆站 `mirotalk[.]net/app/MiroTalk.dmg`（或 Windows 版 `MiroTalk.msi`、FreeConference 仿冒客户端）下载并安装会议程序，macOS 下甚至需用户右键选择“打开”以绕过 Gatekeeper 未签名拦截；首次启动后展示正常登录界面作为掩护。
  3. **网页视频面试 / AI 假通话故障路径（ClickFix 前置触发）**：在仿冒面试网站点击 `Record Now` 等按钮，或在 UNC1069 伪造的 Zoom 会议中（受害者称画面出现疑为 AI 深度伪造的另一家加密公司 CEO 视频），页面故意制造“摄像头或麦克风访问受阻”、“驱动缓存竞态条件（race condition）”或“音频异常”假故障，提供 `How to fix` 修复引导弹窗。
* **真实诱骗原话 / 界面文案**：

> **【ClickFake Interview 摄像头/麦克风阻塞故障诱骗弹窗（Sekoia / Validin / Silent Push）】**
> * `"Access to your camera or microphone is currently blocked."`（当前访问您的摄像头或麦克风已被阻止。）
> * `"The camera drive discoverer on Windows has a race condition in its cache usage. This means multiple processes or threads accessing the cache at the same time can cause problems like: Devices may not show correctly, or the cache might contain invalid data. Cameras might not appear, or detection might fail when multiple devices are connected."`（Windows 上的摄像头驱动发现程序在缓存使用中存在竞态条件，这意味着多个进程或线程同时访问缓存可能导致设备显示异常、缓存数据无效或连接多设备时检测失败。）
> * `"The Camera drive discoverer on macOS has a race condition in its cache usage. ... Poor handling of concurrent access could slow things down or cause deadlocks. Connected devices might be skipped, misidentified, or duplicated during discovery."`（macOS 上的摄像头驱动发现程序在缓存使用中存在竞态条件……并发访问处理不当会导致系统变慢或死锁，已连接设备在发现过程中可能被跳过、误识别或重复识别。）

---

#### 阶段 3：端内强迫交互、剪贴板劫持与系统密码框诱导

* **行为序列与强迫交互**：
  1. **分步诱导本地终端执行（ClickFix 交互）**：弹窗针对浏览器 `User-Agent` 下发平台专属“驱动修复步骤”。Windows 端诱导按下 `Win + R` 调出“运行”框并打开 `cmd` 或 PowerShell 粘贴执行；macOS 端诱导按下 `Command + Space` 打开 Spotlight 启动 Terminal 粘贴执行。部分变体在正常硬件自检命令（如 `system_profiler`、`softwareupdate` 或 `pnputil`）夹层中混入一条远程加载管道，或用 `echo` 命令显示伪造的合法微软驱动更新地址作障眼法，实则借助 `&` 强制执行后续远程归档拉取与脚本释放。
  2. **浏览器 `copy` 事件无感剪贴板替换（`lenvny[.]com` 等）**：页面注册全局 `copy` 监听脚本；一旦用户选中页面上看似无害的说明文本并复制，脚本立即拦截并调用 `clipboardData.setData("text/plain", ...)` 将剪贴板静默替换为针对 Windows 或 macOS 的恶意下载执行命令序列。
  3. **高仿原生系统权限密码弹窗（FrostyFerret / ChromeUpdateAlert）**：macOS 链路运行 `DriverPackX.app` 后，仿冒 Google Chrome 系统图标弹出原生风格提示框，谎称 Chrome 需要访问摄像头/麦克风权限并要求输入本机开机密码；无论用户首次输入正确还是留空，界面均伪报密码错误以诱使重复核对并把明文密码外传。
* **真实诱骗原话 / 界面文案**：

> **【Windows / macOS 终端操作引导原文（Sekoia）】**
> * `"Here is the solution identified for the issue."`（以下是针对该问题的已识别解决方案。）
> * `"Open Command Prompt on Windows: Press Windows Key + R to open the Run dialog. Type cmd and press Enter. This opens the Command Prompt. To automatically update the latest drivers for Windows, use the following curl command."`（在 Windows 上打开命令提示符：按 Win+R 打开“运行”对话框，输入 cmd 并回车。要自动更新最新版 Windows 驱动，请使用以下 curl 命令。）
> * `"Open Terminal on MacOS: Press Command (⌘) + Space on your keyboard. This opens Spotlight Search. In the search bar that appears, type 'Terminal' Enter, and the Terminal application will open. To automatically update the latest FFMPEG Drivers for MacOS, use the following curl command."`（在 macOS 上打开终端：按 Command+Space 打开聚焦搜索，输入 Terminal 并回车打开终端。要自动更新最新版 macOS FFMPEG 驱动，请使用以下 curl 命令。）
>
> **【FrostyFerret macOS 假密码弹窗文案（Sekoia）】**
> * `"Please enter your password to proceed."`（请输入您的密码以继续。）
> * `"The password you entered is incorrect. Please try again."`（您输入的密码不正确，请重试。）

---

#### 阶段 4：多平台载荷驻留、凭据与钱包窃密及远控收割

* **行为序列与强迫交互**：
  1. **浏览器扩展与桌面钱包收割**：BeaverTail（JS 与 Qt 版）及 OtterCookie 精准扫描 Chrome、Brave、Edge、Opera、Firefox 配置文件，锁定 MetaMask、BNB Chain Wallet、Coinbase Wallet、TronLink、Phantom、Coin98、Crypto.com、Kaikas、Rabby、Argent X、Exodus Web3 等 13+ 款加密钱包插件目录（`.ldb`、`.log`）与本地助记词/私钥文件。
  2. **系统凭据库、隐私绕过与开发秘钥窃取**：
     * macOS 端提取 `login.keychain-db` 钥匙串、Telegram 会话与 Apple Notes；UNC1069 部署的 DEEPBREATH 借助拥有完全磁盘访问权限的 Finder 暂存并篡改用户 `TCC.db` 授权自身访问桌面/文档/下载目录，CHROMEPUSH 则注册为 Chromium 原生消息宿主（`Google Chrome Docs`）持久化窃取 Cookie 与键盘记录。
     * Windows/Linux/macOS 全平台通配扫描 `.env`、`*mnemonic*`、`*seed*`、`*keypair*`、KeePass、1Password 凭据及源代码文档，并启用键击记录、每 4 秒桌面截屏（`1.tmp` / `2.jpeg`）及剪贴板监听（`pbpaste` / `Get-Clipboard`）。
  3. **多阶段远控驻留与算力/衍生恶意软件投递**：按操作系统写入持久化启动项（Windows `HKCU\...\Run` 或计划任务、macOS `LaunchAgents`/`LaunchDaemons`、Linux `.desktop` 自启动），按需拉取 Python 运行环境与 InvisibleFerret / GolangGhost / PylangGhost / SILENCELIFT / HIDDENCALL / Tropidoor / AkdoorTea 等远控木马，或经 Pastebin/Tor `.onion` 投递 TsunamiKit（含 XMRig/NBMiner 挖矿及添加 Defender 排除项），并可通过 AnyDesk 接管桌面。所窃身份与凭据进一步回流支撑朝鲜 IT 人员（WageMole / UNC5267）伪造身份应聘海外岗位或实施二次勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的施害方交互文案（全程在后台静默或借助伪造驱动更新进度条掩饰运行）。

---

### 真实样本静态逆向与代码对抗特征

* **高隐蔽前端与仓储投毒架构**：
  * **ReactJS 动态邀请路由与剪贴板劫持**：ClickFake 站点通过混淆 JS 文件（`/assets/index-[RANDOM].js`）内嵌约 10 组 `inviteUUID` 配置对象（含 `companyName`、`BackendURL`、`redirectURL`）；当缺乏合法邀请码或请求 `User-Agent` 异常时服务端返回无害驱动包或图片作反分析掩护，正常命中则挂载 `document.addEventListener("copy", ...)` 在复制瞬间替换剪贴板载荷。
  * **空白符右移隐藏与异常流加载**：恶意 GitHub/GitLab 仓库常在 `server/controllers/userController.js`、`PaymentServices.js` 或 `tailwind.config.js` 行首填充大量横向空格将 `eval(decodeURIComponent(...))` 推至编辑器可视区外；部分新变体在 `server/config/.config.env` 中将 JsonKeeper / JSONsilo / `npoint[.]io` 链接伪装成 Base64 API Key，甚至利用 C2 返回 HTTP 500 状态码触发客户端 `catch` 异常分支执行远程脚本，降低静态签名命中率。
  * **npm 与 IDE 工作流耦合**：`node-nvm-ssh` 借 `package.json` 的 `postinstall` 链式触发 `npm run skip`、`test/fixtures/eval/index.js`、`file15.js` 最终加载经 `Obfuscator.io` 处理的超 100KB 载荷 `test.list`；另一新向量利用 VS Code 打开仓库时的工作区信任提示自动触发 `.vscode/tasks.json` 任务。
* **跨平台原生与脚本载荷演进特征**：
  * **Qt/C++ 跨平台编译（BeaverTail）**：恶意 `MiroTalk.app/Contents/MacOS/Jami` 基于 Qt/QMake 构建，符号表暴露 `MainFunc::fileUpload()`、`MainFunc::pDownFinished()`、`MainFunc::setBaseBrowserUrl()`、`MainFunc::clientDownFinished()`，通过 `/uploads`、`/pdown`（拉取便携 Python）与 `/client/<id>` 完成与旧版 JS 一致的窃密与二阶段加载逻辑。
  * **模块化演进与解耦（OtterCookie & GolangGhost）**：OtterCookie（v1–v5）将原需 Python 运行的 InvisibleFerret 能力（Socket.IO 通信、虚拟机反沙箱检测、全盘文件枚举、基于 `node-global-key-listener` 与 `screenshot-desktop` 的键鼠/屏幕监控）逐步迁回纯 Node.js 模块；GolangGhost/WeaselStore 直接分发 Go 源码与微型编译器在端侧编译执行，并以随机生成的 128 字节密钥做 RC4 加密与 MD5 校验封装 HTTP POST 会话（`packetMake`）。
  * **macOS 深度对抗（UNC1069 工具链）**：HYPERCALL 调用 macOS API `NSCreateObjectFileImageFromMemory` 从内存反射加载 x86_64 Mach-O 后门 HIDDENCALL（在 Rosetta 转译环境中留下 AOT 缓存符号如 `_t/common.rc4_encode`）；SUGARLOADER 使用硬编码 32 字节 RC4 密钥解密 `/Library/OSRecovery/com.apple.os.config`；DEEPBREATH 滥用 Finder 的 FDA 权限离线篡改 `TCC.db` 并以 `-autodata` 参数后台自重启。
* **防御与检测要点（原则性缓解）**：
  * 严格使用非持久化隔离虚拟机开展技术笔试与候选代码审阅，禁止在存有生产凭据、SSH 密钥或浏览器钱包的工作主机上运行未知 `npm install`、授予 VS Code 未知仓库信任或执行终端“一键修复”命令。
  * 在终端侧重点关联监控**代码编辑器/浏览器 → 命令行解释器（`cmd`/`powershell`/`zsh`/`osascript`）→ 外部下载与解压（`curl`/`Expand-Archive`/`wscript`）**的短时序进程树，以及非签名 Mach-O、LaunchAgents/LaunchDaemons、`Run` 注册表项与 `TCC.db` 的异常写入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See: BeaverTail & InvisibleFerret macOS Fake Interview Analysis (2024-07-15)](https://objective-see.org/blog/blog_0x7A.html)
  * [Unit 42: North Korean Threat Actors Lure Tech Job Seekers as Fake Recruiters (2024-10-09)](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters)
  * [NTT Security: Contagious Interview — OtterCookie Technical Analysis (2025-01-16)](https://jp.security.ntt/insights_resources/tech_blog/en-contagious-interview-ottercookie)
  * [Sekoia.io: ClickFake Interview Campaign by Lazarus (2025-03-31)](https://blog.sekoia.io/clickfake-interview-campaign-by-lazarus)
  * [Silent Push: Contagious Interview Front Companies (2025-04-24)](https://www.silentpush.com/blog/contagious-interview-front-companies)
  * [ESET: DeceptiveDevelopment — From Primitive Crypto Theft to AI-Based Deception (2025-09-25)](https://www.welivesecurity.com/en/eset-research/deceptivedevelopment-from-primitive-crypto-theft-to-sophisticated-ai-based-deception)
  * [Cisco Talos: BeaverTail and OtterCookie Campaign (2025-10-16)](https://blog.talosintelligence.com/beavertail-and-ottercookie)
  * [NVISO: Contagious Interview Actors Utilize JSON Storage Services (2025-11-13)](https://blog.nviso.eu/2025/11/13/contagious-interview-actors-now-utilize-json-storage-services-for-malware-delivery)
  * [Validin: Inside DPRK Fake Job Platform (2025-11-20)](https://www.validin.com/blog/inside_dprk_fake_job_platform)
  * [Google Cloud / Mandiant: UNC1069 Targets Cryptocurrency via AI Social Engineering & Fake Zoom ClickFix (2026-02-09)](https://cloud.google.com/blog/topics/threat-intelligence/unc1069-targets-cryptocurrency-ai-social-engineering)
  * [Microsoft Security: Contagious Interview Malware Delivered Through Fake Developer Job Interviews (2026-03-11)](https://www.microsoft.com/en-us/security/blog/2026/03/11/contagious-interview-malware-delivered-through-fake-developer-job-interviews)
