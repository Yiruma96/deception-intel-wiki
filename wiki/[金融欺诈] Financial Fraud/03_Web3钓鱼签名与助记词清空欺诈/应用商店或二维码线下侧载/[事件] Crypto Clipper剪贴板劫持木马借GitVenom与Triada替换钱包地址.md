# [事件] Crypto Clipper剪贴板劫持木马借GitVenom与Triada替换钱包地址

* **攻击类型**：高危权限诱导 / 供应链与第三方应用投毒（剪贴板劫持 Crypto Clipper · GitHub 伪造开源仓库投毒 & Android 预装固件 / 盗版修改客户端木马）
* **活跃时间与地区**：`GitVenom` 至少活跃约 2 年（Kaspersky 2025 年 2 月披露；攻击者钱包于 2024 年 11 月单笔入账约 5 BTC，约合 48.5 万美元）· 波及俄罗斯、巴西、土耳其及全球开发者；`Triada` 新变种自 2024 年 6 月 13 日起持续作案至 2025 年 3–4 月被披露（累计窃取逾 26.4 万美元加密货币）· 通过网购平台流入全球消费者（关联本地在野实样 `e3dedeed` 捕获于 2026-02-05）
* **涉事软件与样本**：
  * **GitVenom 行动**：200+ 个伪造 GitHub 仓库（伪装 Telegram 机器人、Valorant 游戏破解工具、Instagram 自动化工具、比特币钱包管理器，覆盖 Python、JavaScript、C、C#、C++）；载荷含 Node.js stealer、开源远控 `AsyncRAT`、开源后门 `Quasar` 及 Crypto Clipper；外传通道为 Telegram（`.7z` 压缩包）。
  * **Triada 预装木马行动**：恶意家族 `Backdoor.AndroidOS.Triada.z`（植入仿冒热门品牌智能手机系统分区固件，受感染固件编号与官方仅差 1 字母，如官方 `TGPMIXM` 对比受感染 `TGPMIXN`）；内含针对 Telegram、Instagram、WhatsApp、LINE、Skype、TikTok、Facebook、Chrome/Opera/Mozilla 浏览器、短信/通话与反向代理的专属模块，以及剪贴板劫持与加密资产窃取模块。
  * **关联本地实样（`Triada` 盗版客户端）**：伪装应用名 `GBWhatsApp`，包名 `io.publishertxo.eap`，调试签名证书 `CN=AndroidDebug, O=Android, C=US`，权限含 `GET_CLIPS`、`BIND_JOB_SERVICE`（无无障碍声明），SHA-256 `e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Triada_e3dedeedfa33_e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Triada_e3dedeedfa33296d.apk`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造高星开源项目 / 售前固件植入 / 盗版客户端分发）

* **行为序列与强迫交互**：
  1. **桌面端 `GitVenom` 供应链诱饵**：攻击者在 GitHub 创建超过 200 个伪造开源仓库，覆盖 Telegram bot、Valorant 游戏辅助、Instagram 自动化工具与比特币钱包管理等高频搜索主题；利用 AI 撰写多语言详细 `README.MD` 使用教程并叠加大量标签，同时通过定时更新时间戳文件自动刷出数万次（tens of thousands）提交记录，制造项目长期活跃且安全可信的假象。
  2. **移动端 `Triada` 售前供应链预装**：在未知供应链环节将 `Backdoor.AndroidOS.Triada.z` 植入仿冒热门品牌 Android 手机的系统分区固件（固件版本号与官方仅差一个字母，如官方 `TGPMIXM` 对应涉案 `TGPMIXN`，且虚假固件往往虚标手机 RAM 与存储容量），再通过线上电商平台以低价仿冒机流向买家（部分零售商家本身并不知情）。
  3. **移动端盗版修改客户端分发（本地实样 `e3dedeed`）**：攻击者将恶意载荷包装为热门第三方修改版即时通讯应用 `GBWhatsApp`（包名 `io.publishertxo.eap`），在官方应用商店外分发，诱导追求去广告或增强功能的 Android 用户主动下载侧载。
* **真实诱骗原话 / 界面文案**：

> **【GitVenom 伪造 GitHub 仓库 README.MD 诱饵文案（英文原版）】**
> * `"Building System Applications with C# & C++"`（用 C# 与 C++ 构建系统应用）
> * `"README LANGUAGE: ENGLISH ARABIC CHINESE FRENCH PORTUGUESE TURKISH"`（提供英语、阿拉伯语、中文、法语、葡萄牙语、土耳其语多语言说明入口）
> * `"Hi, I'm Mathieu 👋 I'm a 🚀 French developer 🚀 I ❤️ Happy Hardcore ❤️"`（伪造开发者个人简介以增强真实感）
> * `"PLEASE READ FIRST WHAT YOU NEED PART."`（引导受害者先阅读环境依赖并运行安装脚本）

*(注：Kaspersky 针对 `Triada` 预装仿冒机的报道未披露具体电商商品页或固件弹窗的逐字诱骗话术。)*

![阶段 1 实景（报告原图）：GitVenom 伪造的 GitHub 仓库 README 页面，包含多语言说明切换、技术标签与伪造开发者自我介绍](../../../assets/report_screenshots/p1_perm/www-kaspersky-com-5a0471b7fc_d18bb73b.png)

#### 阶段 2：诱导进入与驻留（本地运行下载器 / 系统分区寄生）

* **行为序列与强迫交互**：
  1. **桌面端执行落地**：开发者按 `README.MD` 指引克隆并运行项目代码后，发现实际代码并不具备文档所宣称的功能，却在后台静默下载并释放多阶段恶意载荷（Node.js stealer、AsyncRAT、Quasar 后门以及剪贴板劫持器 Clipper）。
  2. **移动端系统级驻留**：对于预装 `Triada.z` 的仿冒手机，由于木马位于系统分区（现代 Android 系统已限制即便是 root 权限也难以修改系统分区），用户开机联网后无法常规卸载；当受害者自行从商店下载安装 Telegram、TikTok、WhatsApp、Instagram、LINE、Skype、Facebook 或 Chrome/Opera/Mozilla 浏览器时，`Triada` 会将自身副本注入设备上的每一个已启动应用进程。
  3. **极简权限隐蔽落地（`e3dedeed` 实样）**：盗版 `GBWhatsApp` 安装包不申请无障碍服务或设备管理器权限，仅声明包含 `GET_CLIPS` 与 `BIND_JOB_SERVICE` 在内的少量常规权限以降低用户和商店安全审计的警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：后台静默劫持与跨应用敏感信息截获

* **行为序列与强迫交互**：
  1. **剪贴板毫秒级地址替换（Crypto Clipper）**：`GitVenom` 与 `Triada` 均在后台持续监控系统剪贴板。一旦检测到用户复制了 BTC、ETH、USDT 等加密货币钱包地址，木马立即将剪贴板内容替换为攻击者预先控制的钱包地址。
  2. **应用内提币拦截与二维码篡改（`Triada`）**：`Triada` 的加密货币窃取模块（crypto stealer）进一步监控受害者在钱包与交易应用内的操作——在受害者尝试提现或转账时，于界面各处替换收款钱包地址，甚至直接干扰应用内按钮点击处理函数（button tap handlers），并将原本的收款图片替换为指向攻击者钱包地址的伪造二维码。
  3. **多社交平台与通信链路并发劫持（`Triada`）**：
     * **即时通讯与社交**：每日向 C2 发送 Telegram 手机号及完整认证令牌并过滤删除新设备登录通知；每 5 分钟窃取 WhatsApp 活跃会话并拦截收发函数以代发、删消息掩盖痕迹；每 30 秒回传 LINE 内部认证令牌；定时窃取 Instagram、TikTok、Facebook 会话 Cookie 与 API 凭证。
     * **短信与浏览器劫持**：SMS 模块过滤并提取短信验证码、自动回复消息以订阅付费服务，并绕过 Android 针对短号码付费短信（Premium SMS）的二次确认弹窗；浏览器模块通过 TCP 连接 C2，将受害者访问的正常网页链接随机重定向至广告或钓鱼网站；反向代理模块则将受感染手机变成攻击者的出口代理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向受害者展示的具体界面诱骗文字（剪贴板与按钮回调替换均在后台静默执行；Kaspersky 报告中关于 Clipper 机制的核心表述为 `"A clipper that searches the clipboard for crypto wallet addresses and replaces them with attacker-controlled addresses."`，即“一种在剪贴板中检索加密货币钱包地址并将其替换为攻击者控制地址的劫持程序”）。

#### 阶段 4：窃密、转账改向与不可逆资产收割

* **行为序列与强迫交互**：
  1. 受害者在发起加密资产转账或提币时，直接粘贴已被剪贴板木马调包的收款地址，或扫描已被替换为攻击者地址的二维码，若未逐字符核对首尾及中间字符即签字广播交易，资金将永久转入攻击者控制的地址。
  2. **已披露涉案资金规模**：`GitVenom` 行动中，攻击者使用的收款钱包于 2024 年 11 月录得一笔约 5 枚 BTC 的一次性转入（研究时折合约 48.5 万美元）；`Triada` 预装木马团伙自 2024 年 6 月 13 日以来累计盗取超过 26.4 万美元各类加密货币。
  3. **二次凭证与账号变现**：`GitVenom` 的 Node.js 窃密器将采集的账号密码、加密钱包数据及浏览器历史压缩为 `.7z` 文档通过 Telegram 传回，`AsyncRAT` 与 `Quasar` 提供持久远控与键盘记录；`Triada` 则借助窃取的社交会话、短信验证码和反向代理能力实施进一步账号接管与欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地在野实样静态指纹（`e3dedeed` / `GBWhatsApp`）**：
  * **基础元数据**：包名 `io.publishertxo.eap`，桌面显示名 `GBWhatsApp`，`minSdk=24` / `targetSdk=33`，APK 体积 `10,230,836` 字节，签名证书 `CN=AndroidDebug, O=Android, C=US`（调试证书冒充知名第三方修改客户端）。
  * **未加壳单 DEX 与零无障碍逃逸**：实测包含 1 个未加壳 `classes.dex`（`1,704,352` 字节）；`AndroidManifest.xml` 未声明 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService` 或 `BIND_VPN_SERVICE`，而是刻意收窄权限面，显式声明 `GET_CLIPS`（系统剪贴板读取）与 `BIND_JOB_SERVICE`（后台持久作业调度）以规避针对无障碍/设备管理器木马的常规特征扫描。
  * **包内非标准资产与调用特征**：APK 内嵌非标准 JS 资源 `res/C4.js` 与原生共享库 `libifzhkb.so`；DEX 字节码命中 `VpnService.prepare` 以及 `login`/`signin`/`webview` 相关字符串，资源表包含桌面端伪装 User-Agent 字符串（`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 ... Chrome/143.0.0.0 Safari/537.36`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Kaspersky: Malicious Code in Fake GitHub Repositories (GitVenom)](https://www.kaspersky.com/blog/malicious-code-in-github/53085)
  * [Kaspersky: Triada Trojan Pre-installed on Android Smartphones](https://www.kaspersky.com/blog/trojan-in-fake-smartphones/53331)
* **真实下载样本**：
  * [MalwareBazaar 样本归档 (`e3dedeed`)](https://bazaar.abuse.ch/sample/e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76/) · SHA-256：`e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Triada_e3dedeedfa33_e3dedeedfa33296dcc07590df9a3735e92c5dd23e4940a6b1caaa44460eaca76.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Triada_e3dedeedfa33296d.apk`
