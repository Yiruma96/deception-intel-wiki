# [事件] ErrTraffic与ClearFake链上合约跨系统自适应ClickFix分发框架

* **攻击类型**：ClickFix 命令诱导（结合链上智能合约死信箱 EtherHiding、视觉乱码伪装 GlitchFix 与跨平台 TDS 自适应分流）
* **活跃时间与地区**：2023 年 7 月起演变，2024 年 3 月–2026 年 9 月大规模活跃（ClearFake 2024 年 3–5 月改版、2026 年 5 月 BSC 测试网追踪；ErrTraffic 2025 年 12 月起以 MaaS 出售并于 2026 年 3–8 月多集群扩散；РУБЛЁВКА TDS 于 2026 年 9 月 9–14 日投放，暴露面板录得 557 次浏览、426 次点击及 79 次流程完成，乌克兰占 80% 浏览与 90% 完成量）· 全球范围（覆盖欧美、瑞士、乌克兰等，并针对开发者与 Web3 用户）
* **涉事软件与样本**：
  * **框架与 TDS**：`ErrTraffic` v2/v3（`LenAI` 运营，300–380 美元/月或源码 1,500–4,500 美元；Censys 追踪 5 台物理机/11 个虚拟主机，标志 Cookie `errtraffic_session`）、`ClearFake`、`РУБЛЁВКА TDS`（`uasputnik[.]com`、`fsputnik[.]com`）
  * **区块链合约与地址**：ClearFake BSC 主网合约 `0x34585777843Abb908a1C5FbD6F3f620bC56874AA`；ClearFake BSC 测试网四合约架构 `0xA1decFB75C8C0CA28C10517ce56B710baf727d2e`、`0x46790e2Ac7F3CA5a7D1bfCe312d11E91d23383Ff`、`0x68DcE15C1002a2689E19D33A3aE509DD1fEb11A5`、`0xf4a32588b50a59a82fbA148d436081A48d80832A`（均由 `0xd71f4cdC84420d2bd07F50787B4F998b4c2d5290` 部署）；ErrTraffic Polygon 合约 `0x08207B087F61d7e95E441E15fd6d40BEfd6eD308`（Analytics 集群）、`0xb36482fE794B895695914779Db3909b471D1aA43`（Bintang）、`0x5b7F9C87773fFc7FAbEFcBeDFe3527BCE98C328`（仿冒 Google Antigravity）、`0x53ffB04Ef13Bc4Cb12CE8Ac7b9532C254338dC3e`（仿冒 ChatGPT）、`0xB6BC9E1D0B2FB96AB7C47E04CB0BE477410BC1F2` 与 `0x83833C5D676CA06E941A32310AE67D0890F657EE`（Cruciferra 链路）
  * **伪装域与 C2**：`antigravity[.]study`、`chatgpt-web[.]vip`、`defi-xstocks[.]vip`、`update211.security-ssa-gov[.]com`、`akademipraktik.com`、`rtattack.baqebei1.online`、`valentinedaycard.com`、`makeverizyjar[.]info`、`analysis-id-fmd[.]info`、`analysis-id-lfg[.]info`、`178.16.52[.]101`、`karmactive[.]com`、`webanalytics-cdn[.]sbs`、`tzpx[.]courses`、`zelpx[.]garden`、`uasputnik[.]com`、`107.175.82[.]242:9000`、`193.178.159[.]128:8080`
  * **投递载荷与哈希（SHA-256）**：`Vidar`、`Stealc`、`Remus`、`Salat`、`SmokeLoader`、`DanaBot`、`HijackLoader`、`SectopRAT`、`ACRStealer`、滥用合法 RMM 工具；Cruciferra DLL `mscoree.dll`（`0ae0a7f118b80e4655b8b86bb421c151a8f17930e76e714b2fa199409f3af9ce`）、易受攻击驱动 `DCRCVDrv.sys`（`87e8d39db624f37d3e77aedf487a2dfd197f71a4730ea74f4e7a4341deaec2ff`）与 `Alinubx.sys`（`611b3ba687b7f46319a19609605ddfe5225e6d85277d8e923eea3fdb6f7b5b61`）；`elita.msi`（`38e90affe37342ee36917cdc535fe9bf04589afa8430eb8d1ba1016adcfc1878`）、`psychedeliclove.exe`（`06f434695f93d7fd11eeff71358ff69fed79d310a66d993bbcc4ff979c117c90`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页挂马、链上死信箱解析与视觉异常伪装

* **行为序列与强迫交互**：
  1. **入侵合法站点与高仿站引流**：攻击者利用窃取的 WordPress 管理员或建站外包商凭据登录后台植入恶意插件或主题脚本（ClearFake、ErrTraffic `Analytics`/`Bintang` 集群、乌克兰中小企业站点），或在 `antigravity[.]study`、`chatgpt-web[.]vip` 等高仿 AI 工具站点通过恶意广告引流。
  2. **EtherHiding 链上解析与反分析过滤**：前端脚本（通过 `ethers.js`、内联 Base64 `data:` URI 或单字节 XOR 解密）调用 BNB Smart Chain（主网/测试网）或 Polygon 公共 RPC 节点的 `eth_call` 读取智能合约中存储的 C2 域名或完整下阶段脚本。ClearFake 在 2024 年 5 月还引入了基于页面植入时间戳（`added`）的 2–9 天延时激活；2026 年版本与 ErrTraffic 则检测无头浏览器、内网/本地 IP 及独联体（CIS）或特定地区 IP（如排除 `RU/UA/BY/KZ` 等或排除印度尼西亚），未通过检测则静默退出（如输出控制台日志 `"stop watching us :)"`）。
  3. **GlitchFix 视觉破坏或假验证弹窗**：通过风控校验后，ErrTraffic 使用 `MutationObserver` 实时将网页正常正文替换为乱码字符、叠加页面歪斜/去饱和与鼠标跟随抖动，同时保持唯一清晰的“浏览器更新/缺失系统字体/蓝屏 BSOD/Cloudflare/reCAPTCHA”修复弹窗；ClearFake 则弹出仿冒当前浏览器品牌的“崩溃/缺根证书”警告模态框，而 `РУБЛЁВКА TDS` 加载随机 Ray ID 与固定访客 ID `34as77` 的假 Cloudflare 验证页。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake 仿冒 Google Chrome 崩溃与根证书缺失警告】**
> * `"Aw, Snap! Something went wrong while displaying this webpage."` （哦豁，崩溃了！显示此网页时出现问题。）
> * `"To display this web page correctly, please install the root certificate. Click the \"Fix it\" button and follow the further instructions."` （为正确显示此网页，请安装根证书。点击“修复”按钮并按照后续指引操作。）
> * `"Reload page"` / `"How to fix"` （重新加载页面 / 如何修复）
>
> **【ErrTraffic GlitchFix 字符篡改与浏览器问题诱导】**
> * 网页正常文本 `"Welcome to our website"` 被实时替换为乱码 `"Ã▒¤Ø█¿µЊЖФ╬Ξ░▓"`
> * 原文转述：浏览器更新模式声称访客浏览器版本“可能存在已知问题”（`"may have known issues"`）并建议安装更新；字体模式则声称系统缺失字体导致页面无法正确渲染。

![阶段 1 实景（报告原图）：受入侵 WordPress 6.3.1 页面被注入的 ethers.js 与 Base64 链上解析脚本](../assets/report_screenshots/p4_cf/rmceoin-github-io-d79ce790fb_60b5f8dc.png)

#### 阶段 2：端侧指纹分流与跨系统定制引导界面

* **行为序列与强迫交互**：
  1. 恶意脚本通过 `navigator.userAgent`、`userAgentData.platform` 等指纹识别访客操作系统与浏览器品牌（Chrome、Firefox、Edge、Opera 等），向对应平台路由（如 ClearFake 2026 年版本将 Windows 路由至 Smart Contract B、macOS 路由至 Smart Contract C；ErrTraffic 为不同 OS 签发一次性令牌或返回加密指令并支持多语种本地化）。
  2. 访客点击 `"How to fix"`、`"I'm not a robot"` 复选框或验证区域后，弹窗切换为与当前操作系统原生快捷键高度吻合的修复/人机验证向导。
* **真实诱骗原话 / 界面文案**：

> **【ClearFake / ErrTraffic 人机验证与 Windows 终端诱导指引】**
> * `"I'm not a robot"` （我不是机器人）
> * `"Press Win+X"` （按 Win+X）
> * `"Press I (opens Terminal)"` （按 I 键打开终端）
> * `"Press Ctrl+V"` （按 Ctrl+V）
> * `"Press Enter"` （按 Enter 键）
>
> **【ClearFake macOS 终端诱导指引（Smart Contract C）】**
> * `"Open Terminal application on your Mac (Applications > Utilities > Terminal)"` （在您的 Mac 上打开“终端”应用：应用程序 > 实用工具 > 终端）
> * `"In the verification window, press Command + V"` （在验证窗口中，按 Command + V）
> * `"Press Enter on your keyboard to finish"` （按键盘上的 Enter 键完成）

![阶段 2 实景（报告原图）：ClearFake 渲染的仿 Google Chrome “Aw, Snap!” 伪造崩溃弹窗界面](../assets/report_screenshots/p4_cf/rmceoin-github-io-d79ce790fb_2c3efcf9.png)

#### 阶段 3：剪贴板静默劫持与端内强迫执行（含伪造验证倒计时）

* **行为序列与强迫交互**：
  1. 访客点击复选框或按钮的同时，页面通过 `navigator.clipboard.writeText()` 或隐藏输入节点静默将攻击指令写入剪贴板（ClearFake/ErrTraffic 常注入混淆 PowerShell 或 macOS `bash`/`curl` 指令；`РУБЛЁВКА TDS` 则从 `/admin777111777.php` 动态拉取带 `/passive` 与乌克兰语 `ORG_NOTE` 伪装属性的 `Msiexec.exe` 安装指令以绕过仅针对 PowerShell 的检测）。
  2. 在 `РУБЛЁВКА TDS` 案例中，页面故意设置约 35 秒倒计时才允许点击 `"Done"` 按钮（并发送 `bp-reload-parent` 消息及统计事件），利用时间差让受害者误以为终端粘贴执行真在进行“人机验证”。
  3. 受害者按照界面步骤在 `Win+R`、Windows 终端或 macOS Terminal 中按下粘贴与回车后，本地原生解释器直接从远端拉取并运行下一阶段载荷；ClearFake 2026 年版本还借助 Avast IP 接口生成 `cjs_id` Cookie，并由攻击者向 Smart Contract D 写入 victim 公网 IP，前端轮询 `isGoalReached(uuid)` 确认执行后自动销毁页面弹窗以防重复触发。
* **真实诱骗原话 / 界面文案**：

> **【指令注释与安装器界面伪装文案】**
> * ErrTraffic v3 PowerShell 头部标记：`"<# Code Verification: ... #>"` （代码验证注释头）
> * `РУБЛЁВКА TDS` 传给 `Msiexec.exe` 的 `ORG_NOTE` 属性（乌克兰语）：`"Захист від автоматичних запитів… ✔️ Підтверджую, що я не робот."` （防自动化请求保护…… ✔️ 我确认我不是机器人。）
> * `РУБЛЁВКА TDS` 假验证按钮标签：`"Done"` （完成——35 秒延时后解锁）

#### 阶段 4：防御压制、多载荷落地与凭据/资产收割

* **行为序列与强迫交互**：
  1. **终端防线压制与内存加载**：
     * 在 `ErrTraffic` + `Cruciferra` 链路中，落地由合法微软程序侧载的 `mscoree.dll`（NativeAOT 编译），经 COM Elevation Moniker 提权后释放并加载韩国 MocoMsys 签名的易受攻击驱动 `DCRCVDrv.sys`，通过内核 IOCTL `0x2205C0` 批量终止 145 个杀毒与 EDR 进程，随后以 Process Hollowing 将 `Remus` 窃密木马注入 `ServiceModelReg.exe`。
     * 在 2026 年 5 月 `ClearFake` 链路中，Windows WebClient 从远程 WebDAV 无文件加载 `put34b.camp` 并由 `rundll32.exe` 向 `chrome.exe`/`msedge.exe` 注入远程线程，协同释放 Python 3.15 嵌入式环境与 VLC 侧载载荷，同时运行 `SectopRAT`（隐藏桌面静默劫持浏览器会话）与 `ACRStealer`。
     * 在假冒 AI 平台 `ErrTraffic` 链路中，`chatgpt-web[.]vip` 通过超过 120 MB 的膨胀压缩包绕过静态扫描投放 `HijackLoader`；`antigravity[.]study` 通过 MSI 投递 `DanaBot`；`ErrTraffic v2` 样本则大量投放合法签名远程监控管理（RMM）工具实现持久化控制。
  2. **浏览器可信边界驻留与全面窃密（Psychedelic Stealer 等）**：`psychedeliclove.exe` 建立登录触发计划任务 `psychedelicloveUtils`，强杀浏览器并注入恶意扩展与 `com.lunex.explorer` Native Messaging 桥接，绕过静态文件加密从浏览器内部直接抽取凭据与 GAIA 令牌，同时遍历 MetaMask、Trust Wallet、OKX Wallet、SafePal 等扩展钱包及 Exodus、Atomic、Electrum 等桌面钱包，最终经带 `X-API-Key` 的 REST API 回传至 `193.178.159[.]128:8080` 并轮询接收后续任意可执行任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **EtherHiding 链上死信箱与 ABI 手工解析**：早期 ClearFake 依赖 `ethers-5.2.umd.min.js` 调用 `JsonRpcProvider`；2026 年版本改为在原生 JS 中通过字符串数组轮转混淆后直接发起 JSON-RPC `eth_call`（`get()` 选择器 `0x6d4ce63c`），并手写 32 字节偏移/长度切片解析 EVM ABI 响应，失败时以空 `.catch(() => {})` 静默吞错。Smart Contract D 则提供 `isGoalReached(uuid)`（只读防重复投毒）与 `addtoList(string)`（只写记录受害者 IP）。
* **GlitchFix 与 TDS 运行时架构**：ErrTraffic v2 暴露服务端 `install.php`、MySQL 五表架构（`et_users`、`et_settings`、`et_files`、`et_download_tokens`、`et_events`）及 `window.BrowserWarningConfig`；v3 引入单字节 XOR+Base64 自解密包装、RC4 加密的 `/api/index.php` 载荷拉取、自动化框架检测（`navigator.webdriver`、`window._phantom`、`window.__nightmare`、`window.domAutomation`）以及基于 `ipwho[.]is` 的独联体国家过滤。
* **恶意载荷免杀与浏览器边界突破**：
  * **Cruciferra 加载器**：采用 .NET 7.0 NativeAOT 编译，结合 SplitMix64 与 Feistel 密钥流加密字符串，并通过 FNV-1a 哈希匹配系统 API 与安全进程名，借助 `\\\\.\\DCRCVDRV_U` 内核句柄调用 `ZwTerminateProcess` 清除防护。
  * **Psychedelic Stealer & `РУБЛЁВКА TDS`**：前端依赖 `/admin777111777.php` 动态下发以签名 `Msiexec.exe` 为载体的安装指令避开 PowerShell 关键字监控；二阶段载荷将硬件标识写入 `<<BP_INSTALLER_HWID>>` 占位符并部署 `com.lunex.explorer.json`、`host.ps1`/`host.bat`，通过合法 Native Messaging 通道获取浏览器内态数据，本地以 `executed_tasks.json` 维护下发任务队列。
  * **WordPress 驻留后门**：`Analytics` 集群利用隐藏 MU-Plugin（`session-manager.php`）、安全扫描器 User-Agent 检测暂停机制（Wordfence/WPScan 等触发后休眠 30 分钟）、伪装图片的凭据落盘与 WooCommerce 钩子侧录；`Bintang` 集群使用 `<!–[A-Za-z0-9]{8}–>` 注释头、时间戳对齐的形近文件名（如 `styIe.php`）及十六进制编码函数名（`hexa()`）的 Bootstrap GUI Webshell。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Randy McEoin: ClearFake Malware Analysis Update (2024-05-07)](https://rmceoin.github.io/malware-analysis/2024/05/07/clearfake2.html)
  * [Sekoia: Unveiling ErrTraffic — Inside a Growing ClickFix Malware Distribution Framework (2025/2026)](https://blog.sekoia.io/unveiling-errtraffic-inside-a-growing-clickfix-malware-distribution-framework)
  * [Censys: ErrTraffic — Inside a GlitchFix Attack Panel (2025/2026)](https://censys.com/blog/errtraffic-inside-glitchfix-attack-panel)
  * [eSentire: ErrTraffic and Cruciferra Analysis (2025/2026)](https://www.esentire.com/blog/malware-as-a-service-cocktail-errtraffic-and-cruciferra-killing-your-edr-since-2025)
  * [Trend Micro: Smart Contracts for C&C — How ClearFake Hid in Plain Sight on BSC Testnet (2026-05)](https://www.trendmicro.com/en_us/research/26/e/smart-contracts-for-command-and-control.html)
  * [Securonix: The Psychedelic Stealer — When the CAPTCHA Is the Installer (2026)](https://connect.securonix.com/threat-research-intelligence-62/the-psychedelic-stealer-when-the-captcha-is-the-installer-582)
