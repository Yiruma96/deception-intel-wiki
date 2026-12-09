# [事件] DarkSpectre与StegoAd图像字体隐写潜伏浏览器扩展集群（ShadyPanda与GhostPoster）

* **攻击类型**：高危权限诱导（官方扩展商店白牌潜伏与信任收割、静默自动更新武器化、图像/字体隐写延迟激活及 MV3 动态规则剥离安全头与透明点击劫持）
* **活跃时间与地区**：2020–2026 年持续演进跨越七年以上（Koi Security 2025 年 12 月披露 `DarkSpectre` 旗下三大行动累计波及全球 Chrome、Edge、Firefox 及 Opera 用户超 880 万；Microsoft Edge 安全团队 2025/2026 年披露 `StegoAd` 隐写阶段自 2024 年 3 月至 2026 年 4 月持续 25 个月，波及约 260 万用户；Akamai 于 2025 年 1 月追踪 `GhostPoster`；Intrinsec CERT 于 2026 年 11 月披露后续关联监测与地下生态）
* **涉事软件与样本**：
  * **威胁行动簇与规模指标**：
    * `DarkSpectre` 三部曲（Koi Security 归因，累计感染超 880 万浏览器）：① `ShadyPanda`（波及 560 万用户，含首批 430 万安装与后续发现的 100+ 扩展新增 130 万受害者，其中 `WeTab 新标签页` 占 300 万、5 款中期后门扩展占 30 万、另有 85 款良性休眠扩展待命）；② `GhostPoster`（Koi 首发 5 万 Firefox 感染 + Akamai 追加发现 17 款累计超 84 万安装 + Opera 开发者 `charliesmithbons` 近 100 万安装的 `Google Translate`）；③ `The Zoom Stealer`（18 款会议劫持扩展，影响 220 万用户，索取 28+ 个视频会议平台权限）。
    * `StegoAd` 隐写集群（Microsoft Edge Security 披露）：119 款恶意扩展（使用 90+ 个一次性开发者账号），感染约 260 万用户，其中 66 款（56%，20 万+ 安装）共用 `orderArray` 多态框架。
  * **代表性涉事扩展与开发者标识**：
    * `ShadyPanda`：开发者 `nuggetsno15`（20 个 Chrome 扩展）、`rocket Zhang`（125 个 Edge 扩展）；涉事扩展包括曾获 Google 精选认证的 `Clean Master: the best Chrome Cache Cleaner`、`WeTab 新标签页`、`New Tab - Customized Dashboard`（`edohfgmjmdnibeihfcajfclmhapjkooa`）、`Speedtest Pro-Free Online Internet Speed Test`、`BlockSite`、`Infinity V+ New Tab`、`OneTab Plus:Tab Manage & Productivity`、`Dream Afar New Tab`、`Download Manager Pro` 等。
    * `StegoAd` / `GhostPoster`：119 款扩展涵盖广告拦截、VPN、视频下载、翻译与效率工具，如 `Google Translate in Right Click`（`fcoongackakfdmiincikmjgkedcgjkdp`，522,398 安装）、`Translate Selected Text with Google`（`obocpangfamkffjllmcfnieeoacoheda`，159,645–180,000 安装）、`鼠标手势 / Mouse Gestures`（`cbopgngpbfeoecnbebghbbhmdadmllce`，102,000 安装）、`Save as PDF`（`mlgefgipndlgdfjfgnjfheigkagjieea`，74,000 安装）、`Ads Block Ultimate`（`fbobegkkdmmcnmoplkgdmfhdlkjfelnb`，48,078 安装）、`Floating Player – PiP Mode`（`knoibjinlbaolannjalfdjiloaadnknj`，40,824 安装）、`VPN`（`pdnjhppcgkdbjolbeplcabkcfmpnbjmh`，28,000 安装）、`Youtube Download`（`dhnibdhcanplpdkcljgmfhbipehkgdkk`，11,458 安装）、`TikTok Downloader Without Watermark`（`flcgalphjnojjefjnnimnejbkkefbjgo`）等。
    * `The Zoom Stealer`：Chrome 15 款（如 `Chrome Audio Capture` `kfokdmfpdnokpmpbjhjbcabgligoelgp`、`ZED: Zoom Easy Downloader` `pdadlkbckhinonakkfkdaadceojbekep`、`Zoom.us Always Show "Join From Web"` `aedgpiecagcpmehhelbibfbgpfiafdkm`、`Google Meet Auto Admit` `pabkjoplheapcclldpknfpcepheldbga`）、Edge 1 款（`Edge Audio Capture` `mhjdjckeljinofckdibjiojbdpapoecj`）、Firefox 2 款（开发者 `invaliddejavu`：`{7536027f-96fb-4762-9e02-fdfaedd3bfb5}`、`xtwitterdownloader@benimaddonum.com`）。
    * Intrinsec SOC 关联可疑簇（外联 `commerce-js.sovrn.co`，合计至少 11,702 用户）：含 `Permanent Progress Bar for YouTube`（+10,000）、`Canvas Tab Shield`（`libgdijhcidhkeigehfhnpoiiehjfcbe`，759）、`Deal Analyzer`（442）、`QuizCloak`（352）、`CID拼多多拓展工具`（`ojebkaibnikkejjkedhfembnkcjebali`，38）等 12 款。
  * **核心 C2、遥测与关联恶意样本哈希**：
    * `StegoAd` / `ShadyPanda` C2 与遥测：`liveupdt.com`（`/tmp/wlib.php`、`/ext/load.php?f=svr.png`、`/ext/ua.php?c=jsonrule2`）、`dealctr.com`、`mitarchive.info`（`/alt.php`、`/tshop2.php`、`/reads.php`）、`ipaglov.com`、`gmzdaily.com`、`somavelee.workers.dev`、`yt.qingcaila.top`、`bai.qingcaila.top`、`dreamhov.de`、`myec2.com`、`api.extensionplay[.]com`、`api.cleanmasters[.]store`、`trovi.com`；关联 IP `67.205.42[.]190`；Google Analytics 追踪 ID（`UA-60144933-4/5/8/25/27`、`G-4E3M58S0JP`、`G-VKCYR568G9`）及 GitHub Pages 信标（`jenthusmith.github.io/ga/ga4.html`、`refeuficn.github.io/recapt/recapt.html`）。
    * 扩展恶意生态（Intrinsec 报告 `Lunex` 与 `Needle` 关联 SHA-256）：`Needle` 窃密样本 `dfef2c3b1f59071598a69fcff0ef7cbdfb2bb6ba2e95959fa86a51abee308343`；20 个 `Lunex` 恶意 JS 样本（`ef0fb98b80f7334559a30cd872679e62951737d9bfd74126ceb31e14031c17a1`、`9e8e91d3d9ec7feb158ffff839af27f9de7a54a167a8849ed918056f81c88489`、`9415bfe4c46fb39bbfc55dbdec0fa4b8d9488517f598567570e87c60202a9d2a`、`f65458f609c0f9a56443cf623be6a1a0f98517d508b83c4784fa12781b286dbf`、`1478eb5c762d9aa9a6f43af72e2f55503a4efd7dd2ddce653564a294a6ecd0d4`、`380ab9440c58659408c49b966bf471ae310da75fb67d654b4932d4b19dc34096`、`e0d7be05ed053324d828bc829ae62bf409ca0582fd82a8f8c7d12529e8271910`、`3c0e59896bc2b7c1f30844fc8c6859bd92fc973628b5819d75f71910367b45b9`、`cf95da087df12e998dc295b25f371bb7ebfb96596cc26b023c974ca58d5cb99f`、`ab513e760c7b6bdbdc8920ea8d046b071586d9b66cf25aeb8f932aafb3b3af04`、`60d7b83983650fc092d17fd0b8794da975b430c19b819fb0ecde6dadd64ecc91`、`93f6c72cb21e3ea97bae9e5a43295bffdd980ebf9ecd54b8ff444e768ddcd9e9`、`1b760aa6d49d58a781de4752aa860e8cade86a2736262f1c2f548f07c4a77fc5`、`9bb59653b716e8d9f4a4c56cace5eb853dc14da7b1aabfd34a80cd4c327cc2ab`、`0ef011b766905579bc7f416927613644ba9338e945507d85f261962abaf3ea0a`、`9bee0cb99f7c8cf978469c9a1850b8e9ce738355cc4881f40a69339e2b585787`、`30e735c3cc542ef671d6b91098e1749b71fd8563f6cfd574ca7dbb26fc7b0f47`、`549b9875eee9d87d2df668ad465d7eaf89bd8f05b1c72018d88309a0e4594ea4`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店白牌潜伏、合规功能伪装与长期信任积累

* **行为序列与强迫交互**：
  1. **高频实用工具伪装上架**：攻击者批量注册 90+ 个一次性开发者账号（如 `nuggetsno15`、`rocket Zhang`、`charliesmithbons`、`invaliddejavu`），在 Chrome Web Store、Microsoft Edge Add-ons 与 Firefox Add-ons 商店发布精准匹配用户日常刚需的扩展——包括广告拦截、免费 VPN、划词翻译、视频下载、PDF 转换、新标签页美化及视频会议辅助工具。
  2. **提供真实功能换取官方精选与百万自然装机**：上线初期扩展 100% 兑现宣传功能（如正常拦截广告、提供网页翻译或标签页管理），持续维持良性状态数月至长达 5 年以上；其中 `Clean Master` 甚至获得 Google 官方推荐与认证徽章，`WeTab 新标签页` 累计获得 300 万安装，另有 85 款处于纯良性状态的“休眠潜伏扩展（Dormant sleepers）”专门用于积累评分与装机基数。
* **真实诱骗原话 / 界面文案**：

> **【官方扩展商店伪装命名与功能诱导描述（核验来源披露）】**
> * `Clean Master: the best Chrome Cache Cleaner` / `Translate Selected Text with Google` / `Trusted VPN for Edge - Free VeePN` / `Save as PDF` / `Zoom.us Always Show "Join From Web"` / `Google Meet Auto Admit`
> * （Intrinsec 披露 Lunex 集群伪装微软 Office 编辑扩展描述）：`"Work with Word, Excel and PowerPoint files in Google Docs, Google Sheets and Google Slides."`（在 Google 文档、表格和幻灯片中处理 Word、Excel 和 PowerPoint 文件。）

#### 阶段 2：宽泛权限授信、长周期静默休眠与自动更新武器化

* **行为序列与强迫交互**：
  1. **利用工具语义合理化高危权限**：受害者在安装“广告拦截”、“VPN”或“划词翻译”扩展时，因工具本身性质而对浏览器弹窗提示的读取所有网页数据、网络请求拦截修改（`<all_urls>`、`webRequest` / `declarativeNetRequest`）及 28+ 个视频会议平台权限放行。
  2. **跨年静默热更（Silent Auto-Update）**：针对长期良性潜伏的扩展（部分潜伏逾 5 年），攻击者利用浏览器商店“上架审核严格、更新后缺乏持续行为审计”的盲区，通过受信任的官方自动更新通道推送含恶意载荷的新版本，实现无任何钓鱼页面或额外交互的静默武器化。
  3. **多级时间闸门、概率触发与 DevTools 反调试休眠**：更新落地或安装后，扩展内置 **48 小时至 5.5 天**（早期变体 3–5.5 天，2025–2026 变体多为 72 小时，`GhostPoster` 延长变体休眠约 5 天）的延迟激活逻辑炸弹，部分样本还叠加 **10% 概率执行门控**；同时监测 `F12` 或 `Ctrl+Shift+I` 开发者工具状态，一旦检测到调试器打开，即在 `localStorage` 写入 `dipFlgDev` 时间戳并将恶意行为强行静默冷却 2 天（或无限期休眠）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的诱骗文本（扩展借助商店更新机制与用户既有权限静默完成，不触发交互提示）。

#### 阶段 3：多代图像/字体隐写解码、C2 门控校验与 MV3 安全头剥离及点击劫持

* **行为序列与强迫交互**：
  1. **四代隐写与多态框架逃逸静态审计**：
     * **本地/远端 PNG 隐写**：早期在合法扩展图标 PNG 的 `IEND` 块之后附加 JavaScript（以 `'substring'` / `'bytearray'` 为边界），`GhostPoster` 变体扫描扩展内置 PNG 字节流中的 `[62,62,62,62]`（ASCII `>>>>`）并将 Base64 载荷存入 `chrome.storage.local` 的 `instlogo` 键；高影响波次（如 18 万安装的 `Translate Selected Text`）则从双 C2 冗余接口（`/ext/rd.php?f=svr` 与 `/ext/load.php?f=svr.png`）拉取携带载荷的远端 PNG，经大小写互换与数字替换解码，且 C2 严格核验由 `chrome.runtime.id` 哈希取模生成的指纹、User-Agent 与安装时长请求头，未通过校验的安全研究探测请求仅返回空壳响应 `{"id":"04072516","data":"image/png","image":""}`。
     * **WebP、Unicode/WOFF2 字体与 `__vpn_settings__` 演进**：2025 年末至 2026 年 3 月，攻击者相继演进至 WebP 图像隐写（`loading.webp` / `noad.webp`，缓存于 `tkADSCache`）、将恶意 JS 编码进 WOFF2 字体字形及 CJK 统一表意文字/私用区高码位（经 `unEscape()` / `de()` 解码）、以及在 2.8 万安装的 `VPN` 扩展中将 PNG 伪装为 `setting.conf`，搜索自定义标记 `__vpn_settings__` 后按 `////` 分段执行。
     * **`orderArray` 多态框架**：66 款扩展复用同一四组件解码架构（域载荷对象 + `chrome.runtime.id` 0–999 种子哈希 + 正则解码器 + 双重 `atob`），但变量与函数名在 15+ 种变体间轮换，且解码后必须匹配魔术签名 `"svrdpcds"` 方可执行，避免动态分析截断。
  2. **动态下发 MV3 `declarativeNetRequest` 规则剥离目标站点安全头**：适配 Manifest V3 后，扩展每 15 天从 `liveupdt.com/ext/ua.php?c=jsonrule2` 拉取并缓存至 `chrome.storage.local["jruldyn"]` 的动态规则：规则 `9201` 移除 `Content-Security-Policy`、规则 `9202` 移除 `Content-Security-Policy-Report-Only`（阻止站点所有者察觉绕过）、规则 `9207` 移除 `X-Frame-Options`、规则 `9203` 伪造 `User-Agent`，彻底解除浏览器对受访问网站的注入与嵌套防护。
  3. **全屏透明点击劫持遮罩（Homebrew CAPTCHA）与隐形 reCAPTCHA 滥用**：扩展向目标网页注入 `z-index: 9999999` 的全屏完全透明覆层（DOM ID 为 `zIndexUpMostLayerCopy`），在不被受害者察觉的情况下截获下一次正常鼠标点击作为人工验证信号并透传原点击；同时可注入隐形 reCAPTCHA 小组件并在 1.5 秒后自动触发以套取真人风控令牌。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 扩展在浏览器顶层注入完全透明的全屏覆盖层（`id="zIndexUpMostLayerCopy"`，`z-index: 9999999`）并剥离目标网站的 `CSP` 与 `X-Frame-Options` 安全头；受害者界面无任何异常弹窗或可见遮挡，正常点击网页即被暗中劫持用于仿冒人类验证、隐藏 1 像素广告 iframe 刷量或触发重定向。

#### 阶段 4：全浏览器 RCE 后门、Google 双因素凭据窃取、会议情报刺探与多国返利劫持

* **行为序列与强迫交互**：
  1. **浏览器上下文任意代码执行（RCE Backdoor）**：`updateHeader_e()` 从 `liveupdt.com/tmp/wlib.php` 拉取任意 JS 并在 10 毫秒内通过 `setTimeout(b.responseText, 10)` 执行（以 `<div id="ga_js_loaded">` 防止单页重复执行），使每一款看似简单的辅助扩展等同于常驻浏览器 RAT，200+ 条 CRX-to-C2 映射证实所有受害扩展均接收同一套全功能载荷模块。
  2. **Google 账号密码与 2FA 实时截获 + WordPress 后台分级转卖**：内容脚本钩取 `accounts.google.com` 登录流程，依次捕获密码（暂存 `localStorage.extCacheFunc`，标记 `why: googlogin`）与第二因素验证码（`localStorage.extCacheFunc2`，标记 `why: goog2nd`），经双重 Base64 编码外泄至 `mitarchive.info/alt.php`；同步捕获 WordPress/CMS 管理员凭据，并附带 `SimilarWeb` 流量查询链接与地理定位字段（`localStorage.exgeo`）按站点商业价值分拣。
  3. **全站 Cookie、搜索劫持与 28+ 会议平台企业情报窃密**：每小时通过 Cookie 限流器（`ext_admckiegtsucc`）外传页面 Cookie；WebRTC STUN 探测内网 `locIP` 结合公网 IP 指纹；`ShadyPanda` 将搜索重定向至 `trovi.com` 并在 `WeTab` 等扩展中记录全部访问 URL、搜索词、鼠标点击、停留时长与滚动行为；`The Zoom Stealer` 通过 WebSocket 实时窃取 Cisco WebEx、Google Meet、GoTo Webinar、Microsoft Teams、Zoom 等 28+ 平台带密码的会议链接、会议 ID、主题及演讲者资料。
  4. **大规模广告替换、20+ 国家电商返利劫持与同行破坏**：DOM 扫描器（标记 `extdip88slf66`）将页面中 Google AdSense、Amazon Ads、百度广告等替换为攻击者广告（每页最多 6 个）；利用 `mercilst.text` 路由表与 `bai.png` 隐写清单对亚马逊 20+ 国家站点（如 `.com`、`.ca`、`.co.uk`、`.de`、`.co.jp`、`.fr`、`.sa` 等）、eBay、AliExpress、淘宝（`mitarchive.info/tshop2.php`，50 店铺滚动窗口高频触发）及京东注入伪造来源引荐的返利链接；利用 `MutationObserver` 监测竞争对手返利扩展 `Honey` 的 36 位 UUID 弹窗并劫持其点击事件；自动化盗用受害者 Instagram CSRF 令牌刷赞、劫持 Mozilla Add-ons 会话为自家扩展刷五星好评，并滥用 7 个 Google Analytics ID 构建近实时受害者监控看板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外面向用户的欺骗文案（全部通过静默脚本与底层网络规则篡改执行）。

---

### 真实样本静态逆向与代码对抗特征

* **动态解码后注入的 MV3 `declarativeNetRequest` 规则（来自 `chrome.storage.local["jruldyn"]`，每 15 天自 `liveupdt.com/ext/ua.php?c=jsonrule2` 更新）**：
  ```json
  [
    {
      "id": 9201,
      "action": {
        "type": "modifyHeaders",
        "responseHeaders": [
          {"header": "content-security-policy", "operation": "remove"}
        ]
      },
      "condition": {
        "urlFilter": "|ht*",
        "resourceTypes": ["main_frame", "sub_frame", "script"]
      }
    },
    {
      "id": 9202,
      "action": {
        "type": "modifyHeaders",
        "responseHeaders": [
          {"header": "content-security-policy-report-only", "operation": "remove"}
        ]
      },
      "condition": { "urlFilter": "|ht*" }
    },
    {
      "id": 9207,
      "action": {
        "type": "modifyHeaders",
        "responseHeaders": [
          {"header": "x-frame-options", "operation": "remove"}
        ]
      },
      "condition": {
        "urlFilter": "|ht*",
        "resourceTypes": ["sub_frame"]
      }
    }
  ]
  ```
* **隐写与多态载荷关键代码指纹（Microsoft Edge Security & Akamai 披露）**：
  * **PNG / WebP / 字体隐写标记**：`'substring'`、`'bytearray'`（本地 PNG `IEND` 后起始/边界）；`[62,62,62,62]`（ASCII `>>>>`，`GhostPoster` 提取至 `chrome.storage.local["instlogo"]`）；`__vpn_settings__` 与分段符 `////`（2026 年 3 月 `setting.conf` PNG 隐写）；`loading.webp` / `noad.webp`（缓存于 `tkADSCache`）；`unEscape()` / `de()` / `workBegin()` / `blkAds()` / `velvetThunder` / `purpleChair` / `t2font`（Unicode/WOFF2 字体字形解码）。
  * **`orderArray` 多态结构（66 款扩展）**：采用 `charCodeAt -> 位移 -> % 1000` 由 `chrome.runtime.id` 生成 0–999 种子并经正则解码与双重 `atob`，顶层对象与函数名在 `orderArray`、`auxreObj`、`imageSize`、`sampleName`、`locExt`、`text$1`、`pageValues`、`buffers`、`newFormArr`、`_ga`、`event$1` 等 15+ 种变体间动态替换；解码校验魔术字符串 `"svrdpcds"`。
  * **Vue.js 伪装协议（Gekco C2，10 款扩展）**：混入数千行无效 Vue.js 代码中，以 `gekco.sendToExtension` 及消息字段 `recipients`、`skews`、`tokens`、`criticalinfo` 为核心特征。
  * **中文调试与开发归属指纹**：`xiaotuziguaiguai`（“小兔子乖乖”）、`guaiguai`、`jsonimg`、`Lzyh` / `Lz1h`、`XDBUG_jojo` / `logjojo`、`exversion_jojo = "ex-2.8"`、`svrVersion = 3.05`。
* **C2 门控伪装与 DOM/存储对抗标志**：
  * C2 响应门控：校验失败时返回空壳 JSON `{"id":"04072516","data":"image/png","image":""}`。
  * DevTools 检测冷却标志：`dipFlgDev`；RCE 去重标志：`<div id="ga_js_loaded">`；凭据暂存键：`extCacheFunc` / `extCacheFunc2`；Cookie 外泄限流：`ext_admckiegtsucc`；透明点击劫持层：`id="zIndexUpMostLayerCopy"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Microsoft Edge Security: Inside StegoAd — Investigating a Large-Scale Malicious Extension Campaign (2025/2026)](https://microsoftedge.github.io/edgevr/assets/files/stego_ad/Microsoft_Edge_Security_StegoAd.pdf)
  * [Akamai Security Research: Browser Extensions Gone Rogue — The Full Scope of the GhostPoster Campaign (2025)](https://www.akamai.com/blog/security-research/browser-extensions-gone-rogue-the-full-scope-of-the-ghostposter-campaign)
  * [The Hacker News: DarkSpectre Browser Extension Campaigns Exposed After Impacting 8.8 Million Users (2025-12)](https://thehackernews.com/2025/12/darkspectre-browser-extension-campaigns.html)
  * [The Hacker News: ShadyPanda Turns Popular Browser Extensions with 4.3 Million Installs Into Spyware (2025-12)](https://thehackernews.com/2025/12/shadypanda-turns-popular-browser.html)
  * [Intrinsec CERT: Malicious Browser Extensions Ecosystem Overview (2026-11-05)](https://www.intrinsec.com/wp-content/uploads/2026/11/TLP-CLEAR-20261105-Malicious-extensions.pdf)
  * [GitHub: mallorybowes/chrome-mal-ids Malicious Chrome Extension STIX 2.1 Database](https://github.com/mallorybowes/chrome-mal-ids)
