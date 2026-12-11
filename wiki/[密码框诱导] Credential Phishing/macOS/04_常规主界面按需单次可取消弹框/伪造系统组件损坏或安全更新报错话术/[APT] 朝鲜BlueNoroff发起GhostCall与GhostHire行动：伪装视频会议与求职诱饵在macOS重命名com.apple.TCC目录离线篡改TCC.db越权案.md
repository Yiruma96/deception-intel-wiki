# [APT] 朝鲜BlueNoroff发起GhostCall与GhostHire行动：伪装视频会议与求职诱饵在macOS重命名com.apple.TCC目录离线篡改TCC.db越权案

* **攻击类型**：定向 APT 社交工程诱骗、macOS TCC 隐私数据库离线篡改越权、仿冒系统密码弹窗窃密、ClickFix 剪贴板劫持与跨平台多阶段后门投递
* **活跃时间与地区**：2023 年年中 — 2025 年 10 月（Kaspersky 自 2025 年 4 月起重点追踪 GhostCall 与 GhostHire 协同波次，2025 年 9 月监测到攻击面由 Zoom 转向 Microsoft Teams，2025 年 10 月末公开披露） · 全球多个国家与地区：GhostCall 受害 macOS 主机分布于日本、意大利、法国、新加坡、土耳其、西班牙、瑞典、印度与香港（其中亚太区以新加坡、香港的 Web3/区块链科技公司与风投基金高管为主）；GhostHire 2025 年波次受害者识别于日本与澳大利亚 · 报告共拆解 7 条以上多阶段感染链、多款窃密套件及至少 5 组恶意 Go 依赖包，原文未披露具体涉案金额
* **涉事软件与样本**：
  * 归因组织：朝鲜 `Lazarus` 旗下专攻金融与 Web3 领域的分支 `BlueNoroff`（别名 `Sapphire Sleet`、`APT38`、`Alluring Pisces`、`Stardust Chollima`、`TA444`，属 `SnatchCrypto` 行动体系）
  * 诱饵与仿冒平台：Telegram（盗用真实企业家/创业者账号、Telegram Premium 自定义企业 Logo 贴纸、伪装技术评估 Bot）、Calendly 会议预约、仿冒 Zoom 与 Microsoft Teams 钓鱼网页、LinkedIn 虚假美国金融服务公司高级招聘官档案、GitHub 与官方 Go 包仓库恶意项目（`uniroute`、`sorttemplate`、`sort`、`BaseRouter`；Next.js 项目 `<company name>-wallet-portfolio`）
  * 核心恶意样本（MD5）：
    * 诱饵 AppleScript：`Zoom SDK Update.scpt` / `zoom_sdk_support.scpt`（`e33f942cf1479ca8530a916868bad954`）、`test1`（`963f473f1734d8b3fbb8c9a227c06d07`）、`MSTeamsUpdate.scpt`（`60bfe4f378e9f5a84183ac505a032228`）
    * 仿冒密码窃取应用（Swift 编写、ad-hoc 签名、Bundle ID 伪装 `us.zoom.com`）：`ZoomClutch` / `zoom`（`7f94ed2d5f566c12de5ebe4b5e3d8aa3`）、`TeamsClutch` / `Microsoft Teams`（`389447013870120775556bb4519dba97`）
    * `DownTroy` 链：`trustd`（`50f341b24cb75f37d042d1e5f9e3e5aa`）、`watchdog` / `SafariUpdate`（`a26f2b97ca4e2b4b5d58933900f02131`）、`CoreKitAgent`（`d63805e89053716b6ab93ce6decf8450` / `b567bfdaac131a2d8a23ad8fd450a31d` / `d8529855fab4b4aa6c2b34449cb3b9fb`）、`GoogIe LLC`（`e9fdd703e60b31eb803b1b59985cabec` / `00dd47af3db45548d2722fe8a4489508` / `eda0525c078f5a216a977bc64e86160a`）、`installer`（`f1d2af27b13cd3424556b18dfd3cf83f` / `6aa93664b4852cb5bad84ba1a187f645` / `ab1e8693931f8c694247d96cf5a85197`）；Windows 版 `init.vbs` / `init.ps1`
    * `CosmicDoor`、`GillyInjector` 与 `SilentSiphon` 窃密套件：注入器 `a`（`76ace3a6892c25512b17ed42ac2ebd05` / `19a7e16332a6860b65e6944f1f3c5001`）、`CosmicDoor.macOS`（Rust 版 `dnschk`；Python 版 `netchk`；Nim 版）、`upl.sh` / `cpl.sh` / `secrets.sh` / `uad.sh` / `ubd.sh` / `utd.sh`
    * `RooTroy`、`RealTimeTroy`、`SneakMain`、`SysPhon` 与 `TripleWatch`：`rtv4inst`、`st` / `Update Check`、`wt`、`remoted`、键盘记录器 `keyboardd`（`0ca37675d75af0e7def0025cd564d6c5`）、`airmond`、`Chrome Update`、`mdworker`、`CloudSigner`、`Microsoft Excel`、`Hancom Office HWP`、`zoom.us`、`com.onedrive.updater`、`Wi-Fi Updater`、`icloud_helper`；Windows 服务 `NetCheckSvc`（`netchksvc.dll`）与 Rust BOF Loader `nlsport.dll`
  * 文件托管与 C2 域名：`system.updatecheck[.]store`、`dataupload[.]store`、`safeupload[.]online`、`filedrive[.]online`、`web071zoom[.]us`、`support.ms-live[.]us`、`api.clearit[.]sbs`、`api.flashstore[.]sbs`、`writeup[.]live`、`safeup[.]store`、`safefor[.]xyz`、`readysafe[.]xyz`、`signsafe[.]xyz`、`second.systemupdate[.]cloud`、`download.datatabletemplate[.]xyz` 等
  * 涉案高危权限与越权机制：重命名用户 `com.apple.TCC` 目录并离线改写 `TCC.db` 篡夺 `kTCCServiceAppleEvents`、`kTCCServiceSystemPolicyDocumentsFolder`、`kTCCServiceSystemPolicyDownloadsFolder`、`kTCCServiceSystemPolicyDesktopFolder` 权限；利用网页摄像头录像窃取画面；仿冒系统密码输入框结合 `Open Directory` 本地校验窃取 macOS 密码；Windows 端 RPC UAC 绕过

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Telegram / LinkedIn 投资会议与高薪招聘双线精准诱骗

* **行为序列与强迫交互**：
  1. **GhostCall（仿冒投资视频会议路径）**：攻击者在 Telegram 上冒充风险投资人（有时直接接管被盗用的真实创业者或初创公司创始人账号），向科技公司高管与 Web3/风投从业者发送投资或合作邀约。建立联系后，通过 Calendly 预约会议并发送高仿 Zoom（2025 年 9 月起新增 Microsoft Teams 模板）的钓鱼会议链接，甚至利用 Telegram 超链接文字掩饰真实钓鱼域名。同时，攻击者从 LinkedIn、Crunchbase 或 X 抓取目标公开头像并利用 GPT-4o 增强（图片 EXIF 含 C2PA 合成元数据），配合此前从其他受害者处秘密录制的真实视频参会录像制造高度逼真的“真人在线会议”假象。
  2. **GhostHire（仿冒 Web3 技术考核路径）**：针对 Web3 开发工程师，攻击者在 Telegram 冒充美国金融服务公司高级招聘官或 Web3 多游戏平台创始人，附上伪造的 LinkedIn 个人档案并使用带有企业 Logo 自定义表情贴纸的 Telegram Premium 账号增强可信度。简短初筛后，目标被拉入一个展示仿冒公司 Logo 的 Telegram Bot，该 Bot 发送一份编程考核项目（ZIP 压缩包或 GitHub 链接，内含伪装为 DeFi 跨协议路由的 Go 项目或 NFT 前端 Next.js TypeScript 项目），并设定约 **30 分钟的严格限时**，以时间紧迫感施压促使开发者尽快在本地构建并运行项目。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * GhostCall 初始私信以投资或商业合作为由主动邀约目标，随后通过 Calendly 预约日程并发送伪装为 Zoom 或 Microsoft Teams 会议的钓鱼链接。
> * GhostHire 招聘官在 Telegram 发送职位邀约及仿冒美国金融服务公司高级招聘官的 LinkedIn 主页链接；随后配套的 Telegram Bot 宣称可简化候选人技术评估流程，向受害者派发编码考核压缩包或仓库链接并限定约 30 分钟内完成。

#### 阶段 2：浏览器窃录造假、ClickFix 剪贴板劫持与强制“更新/排障”下载

* **行为序列与强迫交互**：
  1. **GhostCall 钓鱼页交互与摄像头窃录**：目标打开高仿 Zoom 网页后，页面调用浏览器标准接口提示用户开启摄像头并输入姓名。一旦启用，页面 JavaScript 每秒将摄像头录像分片 POST 上传至 `/upload` 接口（用于日后欺骗下一批受害者）。进入会议室后，画面显示三名“参会者”的视频（实为往期受害者真实录像循环播放，结束时平滑切换为对应头像）。
  2. **三至五秒延迟触发故障与平台分流诱导**：
     * 约 3–5 秒后（Teams 仿冒页则在背景视频开始后几乎立即弹出），视频下方出现错误提示，声称系统异常（早期借口为 IP 访问控制问题，后续转为音频故障），诱导点击 `"Update Now"` 链接下载 Zoom SDK 更新文件；页面同时通过 `/join/{id}/{token}`、`/action/{id}/{token}`、`/action1/{id}/{token}`、`/action2/{id}/{token}` 接口实时向后台上报受害者是否点击更新、复制或关闭弹窗。
     * **macOS 分支**：点击链接直接下载伪装更新脚本 `Zoom SDK Update.scpt`（或 `MSTeamsUpdate.scpt`），并在页面渲染一个模仿 Apple 原生提示风格的 `"Downloads"` 引导气泡（coach mark），暗示用户双击运行脚本。
     * **Windows 分支（ClickFix）**：弹出看似无害的故障排查代码弹窗；无论受害者点击 Copy 按钮、右键复制还是按 `Ctrl+C`，剪贴板均会被暗中替换为恶意单行命令诱导在终端执行。
  3. **GhostHire 恶意代码依赖隐蔽投递**：开发者在本地运行考核项目后，Go 项目在 `contracts/UniswapUniversalRouter.go` 初始化时调用 `go.mod` 引入的恶意依赖 `uniroute` 中的 `GetUniRoute()`（或 Next.js 项目中 `NavBar.tsx` 调用 `fetch('/api/hello')` 触发 `pages/api/hello.ts`），脚本在 `uniroute.go` 中解码 Base64 载荷地址并根据当前操作系统 User-Agent 自动拉取对应载荷（macOS 下载至 `/tmp/init` 并通过 `osascript` 配合 `nohup` 执行；Windows 下载 `%TEMP%\init.ps1` 并绕过 360 安全卫士检测后生成 `init.vbs` 静默执行）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼网页按钮与引导标签】**
> * `"Update Now"`（仿冒 Zoom 会议页故障提示下的更新下载链接）
> * `"Downloads"`（macOS 下载后网页端仿冒 Apple 风格弹出的下载引导指示气泡）
>
> **【原文转述话术】**
> * 会议加入约 3 至 5 秒后，页面在参会者视频下方弹出错误提示，称系统未能正常运行，诱导受害者通过 `"Update Now"` 链接下载 Zoom SDK 更新文件以修复音频或连接故障；在 Microsoft Teams 仿冒模板中，系统还针对 macOS 用户单独弹出要求下载 SDK 文件的提示窗口。

#### 阶段 3：重命名 `com.apple.TCC` 离线篡改 `TCC.db` 越权与仿冒密码弹窗窃密

* **行为序列与强迫交互**：
  1. **AppleScript 下载器静默绕过 macOS TCC 隐私保护**：目标在 macOS 运行 `Zoom SDK Update.scpt`（脚本内部填充近 10,000 行空行混淆视听）后，其通过 `curl` 拉取下一阶段 AppleScript 下载器。针对 macOS 11（Monterey）及以上版本，该脚本内置了一套 **TCC（Transparency, Consent, and Control）数据库离线篡改模块**：
     * 将当前用户的 `com.apple.TCC` 目录重命名，脱离 `tccd` 守护进程实时校验锁定；
     * 在副本 `TCC.db` 的 `access` 表中清除目标客户端路径已有记录并执行 `INSERT OR REPLACE` 语句，将包含与植入物代码签名绑定的十六进制 `csreq` 二进制块写入数据库，直接为其注入 `kTCCServiceAppleEvents`（跨应用 AppleEvents 自动化控制）、`kTCCServiceSystemPolicyDocumentsFolder`（文稿目录）、`kTCCServiceSystemPolicyDownloadsFolder`（下载目录）和 `kTCCServiceSystemPolicyDesktopFolder`（桌面目录）的永久访问授权；
     * 将 `TCC` 目录重命名恢复原名并调用 `tccutil reset DeveloperTool`，使位于 `~/Library/Google/Chrome Update` 的恶意植入物在**完全不弹出任何系统隐私授权弹窗**的情况下直接接管受保护目录与自动化控制权限。
  2. **仿冒 Zoom/Teams 系统密码框校验与窃取（`ZoomClutch` / `TeamsClutch`）**：下载器同时在 `/private/tmp` 或 `/tmp/zoom.app/Contents/MacOS` 释放由 Swift 编写、ad-hoc 签名且 Bundle ID 硬编码为 `us.zoom.com` 的高仿应用 `ZoomClutch`（或 `TeamsClutch`）。该应用弹出高度逼真的更新鉴权密码弹窗：
     * 用户输入密码后，恶意程序调用 macOS 原生 `Open Directory (OD)` 接口（创建 `ODSession`，通过 `kODNodeTypeLocalNodes` 打开 `/Local/Default` 并调用 `verifyPassword:error:` 对比 `/var/db/dslocal/nodes/Default/users/` 中的 `PBKDF2-SHA512` 哈希）进行本地真伪校验；
     * 若密码错误，界面像系统原生窗口一样抖动并弹出“密码错误”提示迫使用户重输；若校验通过，则隐藏输入窗并展示更新成功界面，同时将全部尝试密码记入 `~/Library/Logs/keybagd_events.log`、将验证通过的明文密码写入 `~/Library/Logs/<username>_auth.log` 并通过 `curl` 上传至 C2，为后续以 Root 权限部署持久化载荷铺路。
* **真实诱骗原话 / 界面文案**：

> **【假冒更新应用成功提示文案】**
> * `"Zoom Meeting SDK has been updated successfully"`（`ZoomClutch` 在本地校验密码通过后展示的虚假更新完成提示）
>
> **【原文转述话术】**
> * `ZoomClutch` / `TeamsClutch` 伪装成 Zoom 或 Microsoft Teams 更新器弹出系统级密码输入提示；若输入密码本地校验未通过，则触发窗口抖动动画并弹出“wrong password（密码错误）”提示要求重新输入。

#### 阶段 4：多语言模块化后门驻留、`SilentSiphon` 全面收割与生态链拓展

* **行为序列与强迫交互**：
  1. **七大链条持久化与进程隐藏**：随后下载器拉取并部署多阶段后门链（如 `DownTroy v1/v2`、`CosmicDoor`、`RooTroy`、`RealTimeTroy`、`SneakMain`、`SysPhon`）：
     * `DownTroy v1/v2`（v2 又称 NimDoor）将自身及 `GoogIe LLC` 等加载器读入内存后删除磁盘文件，通过注册 `SIGINT`/`SIGTERM` 信号处理器及 macOS `kqueue` 异步监测，一旦遭遇用户 `Ctrl+C` 或进程终止即在磁盘自动重建二进制与 `LaunchAgent` plist（`com.applet.safari.plist` / `com.google.update.plist`）；
     * `CosmicDoor` / `RooTroy` / `RealTimeTroy` 利用 C++ 编写的 `GillyInjector` 在 macOS 上实施罕见的 **Task Injection**，将恶意载荷注入合法 Mach-O 宿主应用内存运行，并伪造 `/Applications` 下应用名生成动态 `LaunchDaemons`（如 `com.safari.update`）持久化；
     * Windows 端 `GhostHire` 受害者被 `DownTroy.Windows` 注入带损坏 COFF 头的内存 PE 载荷至 `cmd.exe`，首步即利用 RPC 接口 `201ef99a-7fa0-444c-9399-19ba84f12a1a` 配合 `Computerdefaults.exe` 与父进程 `explorer.exe` 欺骗绕过 UAC 提权，进而驻留 `NetCheckSvc` 服务及 LSASS 级 Rust 加载器 `nlsport.dll`。
  2. **`SilentSiphon` 全量隐私与供应链资产收割**：`CosmicDoor` 落地后下发由 `upl.sh` 统领的 6 模块 Bash 窃密套件 `SilentSiphon`（结合先前的本地凭证搜索），在 `/private/var/tmp/` 下批量打包（`ditto -ck`）并通过 `curl` 外传后即刻删除模块脚本，窃取目标涵盖：
     * Apple 备忘录（`group.com.apple.notes`）、macOS 系统与用户钥匙串（`System.keychain`、`login.keychain-db`）；
     * Chromium 系浏览器（Chrome、Brave、Arc、Edge、Ecosia）全量凭证、Cookie 及扩展存储（Exodus、Coinbase Wallet、1Password、Sui Wallet 等），以及 Ledger Live、Tonkeeper 等独立加密钱包；
     * 密码管理器（1Password 7/8、Bitwarden、LastPass、Dashlane）、笔记与协作工具（Evernote、Notion、Slack、AnyDesk）以及 Telegram 聊天记录、导出密钥与 AES 会话密钥（用于接管受害者账号继续实施供应链钓鱼）；
     * 开发者与云原生基础设施密钥（GitHub、GitLab、Bitbucket、npm/pip/Cargo/NuGet、AWS/GCP/Azure/Oracle/DigitalOcean、Vercel/Cloudflare/Stripe/Firebase、CircleCI/Pulumi/HashiCorp Vault、SSH/`.netrc`、Docker/Kubernetes、Sui/Solana/NEAR/Aptos/Algorand 节点配置以及 `.openai` 目录以盗用受害者 ChatGPT 账号）。
  3. **键盘记录与持续远控**：`RooTroy` 额外向 `/Library/keyboard` 部署键盘记录器 `keyboardd` 及向 `/Library/airplay` 部署窃密器 `airmond`，持续监控挂载卷（U 盘/网络共享）变化与进程列表并执行 C2 下发的 `osascript -e` 或伪终端指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方主动向受害者展示的新增界面文案或诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **macOS TCC 离线篡改绕过逻辑**：
  * 恶意 AppleScript 下载器先将用户目录下 `com.apple.TCC` 文件夹改名，使用 SQLite 操作 `TCC.db` 的 `access` 表，删除目标植入物路径（如 `~/Library/Google/Chrome Update`）已有记录后执行 `INSERT OR REPLACE`，直接写入 `kTCCServiceAppleEvents`、`kTCCServiceSystemPolicyDocumentsFolder`、`kTCCServiceSystemPolicyDownloadsFolder` 与 `kTCCServiceSystemPolicyDesktopFolder` 的授权行，并填入与目标二进制代码签名绑定的十六进制 `csreq` Blob，最后恢复目录原名并执行 `tccutil reset DeveloperTool`。
* **`ZoomClutch` 本地 Open Directory 密码验证流程**：
  * Swift 编译于 macOS 14.5（Xcode 16 beta 2 / macOS 15.2 SDK），硬编码 Bundle ID `us.zoom.com`；创建 `ODSession` 并经 `kODNodeTypeLocalNodes (0x2200/8704)` 打开 `/Local/Default` 节点，调用 `verifyPassword:error:` 对照 `/var/db/dslocal/nodes/Default/users/` 中的 `PBKDF2-SHA512` 哈希验证用户输入，全部输入记录至 `~/Library/Logs/keybagd_events.log`，验证成功密码明文保存至 `~/Library/Logs/<username>_auth.log` 后经 `curl` 外传。
* **GhostCall 钓鱼页交互状态回传端点**：
  * `/join/{id}/{token}`（点击进入会议）、`/action/{id}/{token}`（弹出更新/排障窗口）、`/action1/{id}/{token}`（检测到用户触发任意复制操作，确认 ClickFix 剪贴板替换成功）、`/action2/{id}/{token}`（用户关闭弹窗）；摄像头采集流每秒 POST 至 `/upload`。
* **GhostHire 跨平台恶意包结构与 `uniroute` 调用链**：
  * Go 恶意包 `uniroute` 按平台构建标签拆分 `win.go`、`lin.go`、`dar.go`，由伪装项目 `contracts/UniswapUniversalRouter.go` 调用 `GetUniRoute()` 触发，从 Base64 解码后的地址 `hxxps://download.datatabletemplate[.]xyz/account/register/id=8118555902061899&secret=QwLoOZSDakFh` 按 OS User-Agent 拉取多平台 `DownTroy` 脚本；TypeScript 变种则在 Next.js `pages/api/hello.ts` 中埋点并由 `NavBar.tsx` 的 `fetch('/api/hello')` 触发。
* **加密与反取证硬编码特征**：
  * `DownTroy v1` 配置文件 `~/Library/Assistant/CustomVocabulary/com.applet.safari/local_log`（及 root 版 `/Library/Graphics/com.applet.safari/local_log`）使用 RC4 密钥 `NvZGluZz0iVVRGLTgiPz4KPCF`；
  * `DownTroy v2`（`CoreKitAgent` + `GoogIe LLC`）配置 `/private/tmp/.config` 使用 AES Key `5B77F83ECEFA0E32BA922F61C9EFFF7F755BA51A010DB844CA7E8AD3DB28650A` 与 IV `2B499EB3865A7EF17264D15252B7F73E`；
  * `GillyInjector` 使用 PBKDF2（10,000 次迭代 SHA-256，前 16 字节作盐）派生密钥配合定制 AES-256 ECB/OFB 解密宿主 Mach-O 与载荷，在 `RooTroy` 链中硬编码密码为 `xy@bomb#`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlueNoroff's GhostCall & GhostHire Campaigns: Renaming com.apple.TCC & Offline TCC.db Editing Bypass on macOS - Kaspersky Securelist](https://securelist.com/bluenoroff-apt-campaigns-ghostcall-and-ghosthire/117842)
