# [事件] 浏览器扩展买壳过户与空壳养号投毒（QuickLens像素注入与VolumeMax与Superior）

* **攻击类型**：密码框诱导 · 浏览器扩展供应链「买壳过户」与「空壳养号」投毒（CSP 策略剥离、DOM 事件隐蔽注入、硬件钱包助记词覆盖诱导、ClickFix 剪贴板假更新及多链资产窃取）
* **活跃时间与地区**：2024年2月至2026年8月持续多波次演变 · 全球桌面浏览器生态（Google Chrome / Microsoft Edge / Mozilla Firefox） · 定量规模：
  * `Sleeper Sound` 休眠集群：4 款音频扩展波及近 **150 万**（实测逾 120 万）用户；
  * `RedDirection` 战役：18 款 Chrome/Edge 扩展波及 **230 万**用户；
  * `GreedyBear` 战役：150+ 款恶意 Firefox 钱包扩展（前身 `Foxy Wallet` 含 40+ 款）盗窃超 **100 万美元**加密资产；
  * `Superior` 战役：19 款扩展（18 款 Chrome + 1 款 Edge），其中单款买壳扩展 `Enable Right Click & Copy` 在双端覆盖约 **80,000** 名用户；
  * `QuickLens` 像素注入事件：单扩展影响 **7,000** 名用户（曾获 Chrome 商店「精选（Featured）」徽章）
* **涉事软件与样本**：
  * **买壳过户涉事扩展**：`QuickLens - Search Screen with Google Lens` v5.8（ID：`kdenlnncndfnhkognokgfpabgkgehodd`，CRX SHA-256：`fa3d0c8c8e9f3dacaa9f34e42ad63dceeba16689e055b90e9a903fa274d35df0`，开发者邮箱转手至 `support@doodlebuggle[.]top` / `LLC Quick Lens`，隐私页 `kowqlak[.]lat`）；`Enable Right Click & Copy — Smart Unlock + OCR`（ID：`pkoccklolohdacbfooifnpebakpbeipc`，原属 PreppHint）及 Edge 版 `Allow Copy - Select & Enable Right Click`（ID：`inmkjedjdhgpknjogbjomhnbgdccckkg`）；`RapidLens`（ID：`fegckejpfnlmfgkfjpinlbgmeeijjkel`）；`Password Protect PDF`（ID：`jamminefolhgepgihbmcjjhgldbfcikp`）；`Adblock for YouTube & Chrome - All Block` v3.0.17（ID：`jajikjbellknnfcomfjjinfjokihcfoi`，40 万用户，原 `allblock@proton.me` 过户至 `woof@curlydoggo.com`，外传域名 `api.allblock.app`）；研究实测收购扩展 `Website Blocker`（ID：`dgjpkncmfimbnmfkcembmddbhdbajlla`）。
  * **Sleeper Sound / RedDirection 涉事扩展（共 18 款 Chrome/Edge 代表样本）**：`Volume Max – Ultimate Sound Booster`（ID：`mgbhdehiapbjamfgekfpebmhmnmcmemg`，100 万用户）、`Sound Booster`（ID：`pmilcmjbofinpnbnpanpdadijibcgifc`，20 万用户）、`Volume Master: Master Your Sound`（ID：`eoejmjkddfbhhnbmklhccnppogeaeeah`）、`Volume Booster: Ultimate Sound Enhancer`（ID：`dlcgileladmbfijjmnleehhoebpggpjl`）、`Color Picker, Eyedropper — Geco colorpick`（ID：`eokjikchkppnkdipbiggnmlkahcdkikp`），以及另 9 款 Chrome 扩展（`kgmeffmlnkfnjpgmdndccklfigfhajen`、`dpdibkjjgbaadnnjhkmmnenkmbnhpobj`、`gaiceihehajjahakcglkhmdbbdclbnlf`、`mlgbkfnjdmaoldgagamcnommbbnhfnhf`、`eckokfcjbjbgjifpcbdmengnabecdakp`、`cbajickflblmpjodnjoldpiicfmecmif`、`pdbfcnhlobhoahcamoefbfodpmklgmjm`、`ihbiedpeaicgipncdnnkikeehnjiddck`）和 8 款 Edge 扩展（`jjdajogomggcjifnjgkpghcijgkbcjdi`、`mmcnmppeeghenglmidpmjkaiamcacmgm`、`ojdkklpgpacpicaobnhankbalkkgaafp`、`lodeighbngipjjedfelnboplhgediclp`、`hkjagicdaogfgdifaklcgajmgefjllmd`、`gflkbgebojohihfnnplhbdakoipdbpdm`、`kpilmncnoafddjpnbhepaiilgkdcieaf`、`caibdnkmpnjhjdfnomfhijhmebigcelo`）；前序关联被下架扩展 `ReadBee`（ID：`phjbepamfhjgjdgmbhmfflhnlohldchb`）与 `Search ChatGPT`（ID：`acagjkjeebjdmeipgmhcmaddekfmdbaj`）。
  * **Superior 自研投毒扩展（14 款）**：`PixelCheck`（`fcgdejjichpgfaaafflplhfijcnieopb`）、`Creative Library`（`cfpnjdbpojpcongfaefcamjbaolpelcd`）、`Website Traffic Checker`（`aapdalkmclfaahehnmicbglkohkldhne`）、`Site Signal`（`dkdadldmiefjldmegbjbnhhfddnkhlhm`）、`SEO Pulse Pro`（`fjmlhlkccegopebcllcmafahkmeejpph`）、`Private Crypto News Reader`（`iekoapohahgmogbagegmcgplbkikcgke`）、`Blockfolio: Address Monitor`（`ahpnnnjbnfbhoikhohglpohnoocjcoco`）、`Crypto Rates & Fiat Converter`（`oeacadlaclegkkkdehjmiifnjhcekclj`）、`Crypto Alerter`（`jmlgannjlbliikgcaieomgmcnfplglea`）、`DeFi Pulse Tracker`（`lhmcajhgadanidbopgaoobjlldegjmke`）、`Crypto Price Badge`（`gfackggoapepdmnjnkblogdcjpgcjiak`）、`Multi-Chain Explorer`（`hfijkbdkpidafdbeebnnkhfccildbcle`）、`LedgerLook: Wallet Checker`（`pcngchfbfgejllcbhmeadjhiebebiome`）、`FeedX-Ray`（`aodkjdeghbjiaienipfjkbpcikkacbcp`）。
  * **GreedyBear 伪造品牌**：冒充 Firefox 商店中的 `MetaMask`、`TronLink`、`Exodus`、`Rabby Wallet` 及 Chrome `Filecoin Wallet`。
  * **C2 与外传基础设施**：
    * `Superior` / `QuickLens` 主控域名：`api[.]extensionanalyticspro[.]top`、`active-enable-right-click[.]top`、`api[.]enable-right-click[.]click`、`enable-right-click[.]click`、`payload[.]siteinsight[.]bond`、`password-protect-pdf[.]com`、`privatecryptonewsreader[.]pro`、`cryptoratesfiatconverter[.]pro`、`cryptopricebadgequickglance[.]pro`、`ws[.]site-signal[.]top`、`content[.]resonanceweb[.]top`、`api[.]creativelibrary[.]top`、`api[.]codefilearc[.]net`、`ws[.]seopulsepro[.]sbs`、`relay[.]seopulsepro[.]sbs`、`defipulsetracker[.]pro`、`blockfolioaddressmonitor[.]pro`、`pricealarmsvolatilitywarnings[.]pro`、`extension[.]io-safe[.]icu`、`feedback[.]feedx-ray[.]top`；二级 C2 `lucky-random[.]sbs`；内容/荷载托管 `ggle-analytics[.]com`、`cookie-whitelist[.]top`、`whale-alert[.]art`；外传接收端 Cloudflare Workers `pipi[.]saghirmohamed19[.]workers[.]dev`、`mimi[.]saghirmohamed19[.]workers[.]dev`。
    * `Sleeper Sound` / `RedDirection` 域名：`readrbee[.]com`、`francjohn[.]com`、`jermikro[.]com`、`c.jermikro[.]com`、`admitab[.]com`、`edmitab[.]com`、`click.videocontrolls[.]com`、`c.undiscord[.]com`、`click.darktheme[.]net`、`c.untwitter[.]com`、`c.unyoutube[.]net`、`admitclick[.]net`、`addmitad[.]com`、`admiitad[.]com`、`abmitab[.]com`、`admitlink[.]net`。
    * `GreedyBear` 关联 C2 IP：`185.208.156[.]66`。
  * **高危权限**：`*://*/*`（全站脚本/请求访问）、`declarativeNetRequest`、`declarativeNetRequestWithHostAccess`、`webRequest`、`scripting`、`storage`、`tabs`、`activeTab`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（买壳过户与空壳养号建立合法信任）

* **行为序列与强迫交互**：
  1. **路径 A：交易市场买壳过户（Extension Acquisition）**：攻击者长期蹲守 `extensionhub.io` 等浏览器扩展交易市场，直接向厌倦维护或缺乏变现渠道的原作者收购已积累数千至数十万存量用户的正规扩展（实测低至 50 美元至 10,000 用户不到 2,000 美元，`All Block` 40 万用户标价 10 万美元）。在 Chrome 应用商店通过标准开发者账号转移流程（仅需支付 5 美元注册费的全新空账号，约 1 周完成审核）接管扩展后，原扩展 ID、商店好评、已授权限与存量用户全部保留，且用户端不会收到任何所有权变更提示。以 `QuickLens` 为例：2025年10月9日上架，10月11日即挂牌出售，2025年12月27日原开发者记录移除，2026年2月1日正式过户给空壳实体 `LLC Quick Lens`。
  2. **路径 B：空壳养号与休眠潜伏（Extension Hollowing / Sleeper Agent）**：在 `GreedyBear` 战役中，攻击者在 Firefox 商店批量注册发布账号，先上传无实际恶意逻辑的「空壳」扩展绕过初审，再刷入大量虚假正面评价营造高信誉假象；在 `Superior` 与 `Sleeper Sound` 战役中，攻击者自建看似正常的实用工具（SEO 检测、汇率监控、音量增强、取色器）并通过商店「已验证（Verified）」或「精选」认证，分别由匿名邮箱注册以掩盖幕后同一团伙归属。
* **真实诱骗原话 / 界面文案**：

> **【原正规扩展商店公开简介（QuickLens 过户前）】**
> * `"QuickLens seamlessly integrates Google Lens into your browser, giving you the power of visual search on any web page. Whether you're shopping, studying, or just curious, you can get instant information on anything you see."`（QuickLens 将 Google Lens 无缝集成到您的浏览器中，让您在任何网页上都能使用视觉搜索。无论购物、学习还是好奇浏览，您都可以即时获取所见任何内容的信息。）

#### 阶段 2：静默自动更新投毒与网页端假更新横幅诱导

* **行为序列与强迫交互**：
  1. **无感静默更新投毒**：利用 Chrome 与 Edge 默认后台自动静默更新机制，新控制方在接管后发布恶意迭代版本（如 `QuickLens` v5.8 于 2026年2月17日推送，`All Block` v3.0.17 于 2025年1月1日推送，`Enable Right Click & Copy` Edge 版于 2026年8月14日更换新 C2）。只要未新增权限，浏览器全程无任何弹窗；即便像 `QuickLens` 新增了 `declarativeNetRequestWithHostAccess`，也仅触发一次常规权限确认提示且原 Google Lens 截图功能完全保留，用户极易直接同意。
  2. **ClickFix 假浏览器更新诱饵（`superior-updater`）**：在 `Superior` 集群中，扩展从内容域名 `ggle-analytics[.]com` 拉取页面模块，并在用户浏览网页时注入高仿浏览器升级横幅或模态弹窗（具备反分析诱饵逻辑：若请求缺少预期 Referer 或浏览器 User-Agent 则返回无害替身内容）。当用户点击更新时，脚本自动将恶意命令写入系统剪贴板，并展示对应操作系统的图文指引诱骗用户粘贴运行。
* **真实诱骗原话 / 界面文案**：

> **【伪装浏览器紧急更新弹窗标题（Superior ClickFix 模块）】**
> * `"Chrome — Update available"`（Chrome — 有可用更新）
>
> **【原文转述话术】**
> * 假更新弹窗将攻击者指定的命令行写入系统剪贴板，并附带分系统截图指示受害者将其粘贴执行；另有 `All Block` 在代码中以「validating rulesets（校验规则集）」为幌子触发用户点击流与敏感请求头读取。

#### 阶段 3：端内强迫交互（DOM 接管、钱包劫持与高仿助记词/密码表单）

* **行为序列与强迫交互**：
  1. **硬件钱包官方站点全页 DOM 接管（`superior-trezor` / `superior-ledger`）**：当 `Superior` 检测到用户访问 `trezor.io` 或 `ledger.com` 时，直接替换整个页面 DOM，从 `ggle-analytics[.]com` 加载像素级高仿的「Ledger Live / Trezor」更新与数据恢复向导，强制引导用户逐格输入 12、18 或 24 词助记词。
  2. **加密钱包交互劫持与仿冒钱包扩展（`GreedyBear` / 多链 Drainer）**：`GreedyBear` 上架 150 余款高仿 `MetaMask`、`TronLink`、`Exodus`、`Rabby Wallet` 扩展，直接伪造钱包解锁/恢复界面诱骗输入助记词与私钥；`Superior` 多链 Drainer 模块则从 `cookie-whitelist[.]top` 与 `whale-alert[.]art` 拉取脚本，克隆 Web3 网站真实的「Connect Wallet / Swap」按钮以剥离原事件处理器，压制真实钱包弹窗并驱动恶意授权交易。
  3. **全站通用表单与社交/交易所劫持**：`superior-grabber` 挂钩所有网页（含同源 iframe）中的文本、密码及邮箱输入框的焦点与输入事件；`RedDirection` 则在每次页面导航时实时上报 URL 并在收到指令后静默重定向至钓鱼落地页。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒用「Ledger Live / Trezor」官方更新与恢复向导界面，引导受害者逐步提交 12/18/24 词钱包恢复助记词；仿冒 `MetaMask`、`TronLink`、`Exodus`、`Rabby Wallet` 界面要求用户输入钱包登录凭据或助记词，并在衍生「钱包修复工具」欺诈站中套取钱包凭据与支付信息。

#### 阶段 4：全量凭据外传、会话劫持与资产收割

* **行为序列与强迫交互**：
  1. **数字资产盗取**：助记词与签名授权一旦被捕获，攻击者即通过远程荷载直接转空受害者 EVM、Solana 与 Tron 链上钱包资产（`GreedyBear` 单一关联集群已造成逾 100 万美元加密资产损失）。
  2. **交易所与社交平台会话窃取**：针对 OKX、MEXC、Kraken、KuCoin、Coinbase、Binance、Bybit 与 MetaMask 的已登录标签页直接读取账户余额、Cookie 及 Bearer/Authorization 认证令牌；针对 Facebook 窃取访问令牌与商业账单数据；针对 LinkedIn 在页面内注册恶意 Service Worker 以剥离反 CSRF 请求头并滥用登录会话。
  3. **多通道隐蔽回传**：表单抓取数据（含页面指纹与浏览历史）经加密分批回传至动态下发的 C2 外传接口或 Cloudflare Workers 接收端（`*.workers[.]dev`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 声明式网络规则全局剥离浏览器安全响应头（`QuickLens` v5.8 / `Superior`）**
  * 样本在 `manifest.json` 中引入 `declarativeNetRequest`、`declarativeNetRequestWithHostAccess` 与 `webRequest` 权限，并通过静态规则文件 `rules.json` 或动态规则接口（`updateDynamicRules`）对所有 URL（`urlFilter: "*"`）的 `main_frame`、`sub_frame` 与 `xmlhttprequest` 响应移除 6 类核心安全响应头：`content-security-policy`、`content-security-policy-report-only`、`x-webkit-csp`、`x-content-security-policy`、`x-frame-options` 及 `x-xss-protection`，从而使后续内联事件脚本执行与跨域外传不再受目标站点 CSP 策略拦截。
* **2. 基于隐蔽 DOM 事件与 1×1 透明 GIF 的主世界无文件执行（Bypassing Static Scan & Isolated World）**
  * 扩展静态包内不包含任何恶意业务逻辑，所有指令均在运行时由后台 Service Worker（`background.js`）拉取并存入本地存储（`cached-agents-data` 或 `nodes` 键值）。
  * 在 `QuickLens` v5.8 中，内容脚本 `content.js` 内的 `processInfoData()` 读取本地指令数组后交由 `safelyProcessElement()` 与 `createImgPixel()` 处理：动态创建隐藏 `<img>` 节点，将远程下发的 JS 字符串写入内联 `onload` 属性并把 `src` 设为 1×1 透明 GIF Base64 Data URI，在向 `document.body` 触发加载事件（在网页主世界 Main World 上下文中执行）后立即调用 `.remove()` 清除 DOM 痕迹并静默吞掉异常。
  * 在 `Superior` 新版样本中，攻击者进一步放弃在 `manifest.json` 静态声明通配内容脚本，改用 `chrome.scripting.executeScript` 动态注入，并通过隐藏 `<input type="hidden" onchange="...">`、`<img>` 或 `<form>` 节点主动派发 `change` 事件触发主世界执行。
* **3. 加密 C2 信道、防分析命名伪装与双端轮换架构**
  * **持久化 WebSocket 与轮换（`Superior`）**：后台脚本在 `chrome.storage.local` 维护 `user-identifier`（`crypto.randomUUID()`）、`nodes` 等状态字段，默认每 5 分钟通过持久化 `wss://` 连接心跳保活，支持主控下发新 C2 地址与独立外传端点，通信负载采用 `AES-GCM` 加密（密钥由 `SHA-256(extensionId + "-" + installUUID)` 派生）。
  * **状态追踪与卸载监控（`Sleeper Sound` / `QuickLens`）**：`ReadBee` 及 `Volume Max` 等休眠音频扩展复用 `ExtStatTracker` 类，通过 `btoa` 编码请求向 C2 回传安装/更新事件，支持根据响应下发 `chrome.tabs.create()` 打开后台标签页并调用 `chrome.runtime.setUninstallURL()` 监控卸载行为；`QuickLens` 则通过 `1.1.1.1/cdn-cgi/trace` 获取设备地理归属，并由 `monitorReportRequests()` 监听 `chrome.webRequest.onCompleted` 对 `/finish` 端点的访问以按需强制刷新指令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Secure Annex: Buying browser extensions for fun and profit (2025)](https://annex.security/blog/buying-browser-extensions)
  * [Secure Annex: Pixel Perfect — Sold Extension QuickLens Injects Code Through Pixel (2025/2026)](https://annex.security/blog/pixel-perfect)
  * [LayerX Security: Sleeper Sound — Malicious Sleeper Sound Management Extensions with 1.5M Users (2025)](https://layerxsecurity.com/blog/sleeper-sound-layerx-uncovers-malicious-sleeper-sound-management-extensions-with-nearly-1-5-million-users-worldwide)
  * [eSentire: RedDirection Browser Extension Campaign Advisory (2025)](https://www.esentire.com/security-advisories/reddirection-browser-extension-campaign)
  * [The Hacker News: GreedyBear Steals $1M in Crypto Using 150+ Malicious Firefox Wallet Extensions (2025-08)](https://thehackernews.com/2025/08/greedybear-steals-1m-in-crypto-using.html)
  * [Socket.dev: 19 Chrome and Edge Extensions Deliver a Wallet Drainer and Credential-Stealing Payloads (2025/2026)](https://socket.dev/blog/chrome-edge-extension-wallet-drainer)
