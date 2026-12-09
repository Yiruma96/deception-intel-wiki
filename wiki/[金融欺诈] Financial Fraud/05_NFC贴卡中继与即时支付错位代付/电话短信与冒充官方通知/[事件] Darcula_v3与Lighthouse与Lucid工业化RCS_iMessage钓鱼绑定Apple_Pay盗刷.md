# [事件] Darcula v3、Lighthouse 与 Lucid 工业化 RCS/iMessage 钓鱼绑定 Apple/Google Pay 贴卡盗刷

* **攻击类型**：密码框诱导（Smishing / PhaaS 移动支付卡凭据与绑卡 OTP 实时同步窃取及 NFC 中继盗刷）
* **活跃时间与地区**：2023 年 8 月出现早期活动，2024 年 3 月–2025 年 9 月大规模活跃 · 覆盖全球 100+ 至 121 个国家（含美国、英国、澳大利亚、加拿大、拉美、亚太及阿尔巴尼亚等），重点针对邮政快递（USPS、DHL、Evri、Royal Mail、Australia Post、Singapore Post、Bulgarian Posts、Posta Shqiptare）、高速过路费（E-ZPass）及 316+ 金融与知名品牌（CitiGroup、Mastercard、Visa、PayPal、Stripe、Kuda、ClubMiles 等） · Netcraft 于 2024 年 3 月初测 `darcula` 即检出 20,000+ 钓鱼域名（11,000 个 IP，日均新增 120 个域名，约 200 个模板）；截至 2025 年 2–4 月累计阻断 `darcula` 90,000+ 新域名（95,000+ 至 96,600 个恶意 URL/域名、30,900–31,000 个 IP，下线 20,000–25,000+ 站点）；`darcula-suite` 容器镜像 `registry[.]magic-cat[.]world` 在 2025 年 2 月 5 日–10 日 API 拉取量增长超 100%、Web 镜像增长超 50%；SilentPush 估算其基础设施在 20 天内获超 100 万次页面访问，任意 8 天内约 25,000 个域名在线；Prodaft 发现 `Lucid` 单站 7 天内 550 次交互捕获 30 条信用卡记录（约 5% 转化率），单设备可约每秒发送 100 条消息；`Lighthouse` 宣称全球配备“300+ 前台人员”，订阅价为周付 88 美元至年付 1,588 美元；`Z-NFC` 月订阅 500 美元；2025 年 6 月 PhaaS 占 Netcraft 检出钓鱼主机名的 13.5%，至 2025 年 9 月 `Lighthouse` 与 `Lucid` 合计使用 17,500+ 域名瞄准 74 国 316 个品牌（Lucid 针对 63 国 164 个品牌，Lighthouse 针对 50 国 204 个品牌）。
* **涉事软件与样本**：华语 PhaaS 联盟 `Smishing Triad`，包含 `Darcula`（v2 / v3 `darcula-suite 3.0`）、`Lighthouse`（开发者 `WangDuoYu`）与 `Lucid`（关联 `XinXin Group`）；技术栈涵盖 JavaScript、React、Node.js、SQLite、Docker、Harbor、Puppeteer/Headless Chrome 及 `.cat-page` 套件包；控制与镜像域名：`magic-cat[.]net`、`v3[.]magic-cat[.]world`、`registry[.]magic-cat[.]world`（`/v3/web`、`/v3/api`）、`test-24[.]top`、`haozi[.]test-24[.]top`；主要托管基础设施：Cloudflare（32% `darcula` 页面使用）、Tencent（AS132203）、Alibaba（AS45102）、Quadranet、Multacom（常用 `.top`、`.com` 等低价通用顶级域）；群发与盗刷工具：macOS iMessage 群发脚本、Android 多开模拟器 RCS 群发农场、Windows 封装 Chrome 群发二进制程序、`Z-NFC` 安卓 NFC 中继应用；涉案线下执法地区：新加坡、美国加利福尼亚州及田纳西州。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与加密通道引流（iMessage / RCS 绕过过滤与死链激活诱导）

* **行为序列与强迫交互**：
  1. 攻击者通过数据泄露、开源情报或地下市场批量采购目标手机号，并利用国家定制实体 SIM 卡群与 VoIP 号码绕过账号地域与在网有效性校验。
  2. 为规避传统运营商短信防火墙（如美国 FCC 反机器人短信新规、新加坡 SSIR 机制）及按条计费成本，团伙改用 Apple `iMessage`（通过 macOS 自动化脚本批量切换临时 Apple ID 并伪造发件人显示名）与 Google `RCS`（借助单机多开数十个 Android 模拟器或 Windows 封装 Chrome 群发工具，以最高约 100 条/秒的速度投放，利用运营商对 RCS 发件人校验不一致的缺陷）进行多波次精准定时投放。
  3. 针对 Apple iOS 对陌生发件人链接默认不可点击的安全限制，诱导文本专门要求收件人先回复特定字符（如 `Y` 或 `1`），促使链接在客户端变蓝激活为可点击状态。
* **真实诱骗原话 / 界面文案**：

> **【iMessage 陌生发件人链接激活指令】**
> * `"Please reply to Y"`（请回复 Y）
> * `"Please reply to 1"`（请回复 1）
>
> **【原文转述话术】**
> * 短信/即时消息谎称收件人存在来自 USPS 等国家邮政的“未送达/地址异常包裹（missed package）”，或存在未结清的“高速公路过路费欠费（delinquent toll road fee / E-ZPass）”，要求收件人按指引激活并点击链接核实信息或补缴小额费用。

---

#### 阶段 2：诱导进入克隆站点与多维反测绘伪装（Cloaking）

* **行为序列与强迫交互**：
  1. 受害人回复消息并点击嵌入式限时单次链接后，请求先经过设备指纹、目标国家代理 IP、移动端 `User-Agent` 及特定子路径（如 `example.com/track`、`/servicios`）校验；若访问来自桌面端、安全爬虫或非目标地区 IP，站点首页则展示“域名待售/停靠页”、假鞋店或假女装网店（如 `Lighthouse` 与 `Lucid` 共用的 `"LOAFING OUT LOUD"` 伪装页），早期版本还会将爬虫直接重定向至 Google 各类猫品种搜索结果。
  2. 攻击者使用 2025 年 2 月上线的 `darcula-suite 3.0`（2025 年 4 月进一步集成生成式 AI 功能）：输入任意合法品牌 URL 后，通过 Puppeteer/Headless Chrome 自动抓取目标官网 HTML 与静态资产，选择待替换元素注入预设或由 AI 生成并自动翻译成当地语言的地址/支付采集表单，保持原站视觉风格并打包为 `.cat-page` 上传至管理面板，使非技术人员也能在数分钟内针对任何小众或区域品牌建站。
  3. `darcula` 前端采用 React 客户端渲染（需完整 JS 引擎才能加载内容）并配合 Cloudflare 隐藏源站 IP，`Lighthouse` 则对网页实施重度 HTML 混淆以对抗静态测绘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（`darcula-suite` AI 演示中曾以英文/中文按受害地区动态生成 `"Address Filling Page"` 等本地化表单标题）。

---

#### 阶段 3：端内强迫交互与移动钱包绑卡 OTP 同步劫持

* **行为序列与强迫交互**：
  1. 受害人在仿冒 USPS、高速收费站或银行的移动端页面中依次填写个人姓名、账单地址、信用卡号、有效期与 CVV2 安全码并提交后，网页转入等待状态。
  2. 后台管理面板将窃取的卡号信息实时叠加生成一张虚拟银行卡图像（admin panel card generation）；攻击者或后台支持人员（`Lighthouse` 宣称全球拥有 300+ 名前台人员值守接收实时验证码）立即在物理控制的 Apple 或 Android 设备上打开 **Apple Pay / Google Wallet**，扫描生成的虚拟卡图发起绑卡（Device Provisioning）。
  3. 绑卡请求触发受害人发卡行向其本人手机发送真实的**数字钱包绑定短信一次性验证码（OTP）**。此时钓鱼页面同步提示“发卡行需要通过短信验证码核验本次交易”，诱导受害人将刚刚收到的绑卡 OTP 输入钓鱼网页表单，从而将真实授权码实时透传给后台的 Telegram 通知及操作员面板。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼页面在受害人提交卡信息后弹出提示，谎称“您的银行需要通过短信发送的一次性验证码来核验此笔交易（visitor’s bank needs to 'verify' the transaction by sending a one-time code via SMS）”，诱使受害人将发卡行下发的 Apple Pay / Google Wallet 绑卡 OTP 当作小额扣款确认码填入网页。

---

#### 阶段 4：Apple/Google Pay 异地激活与 Z-NFC 跨境贴卡盗刷

* **行为序列与强迫交互**：
  1. 一旦受害人提交一次性验证码，该银行卡立即在攻击者物理控制的 iPhone 或 Android 设备的 Apple Pay / Google Wallet 中完成激活。
  2. 团伙在单台“黑机（burner phone）”的数字钱包内集中预加载多张窃取卡片（`darcula` 关联 Telegram 频道 `hxxps://t[.]me/xxhcvv/1680` 曾公开展示预绑超过 20 张盗刷卡的设备），随后整机批量转售给下游欺诈者用于电商盗刷或线下消费。
  3. 针对线下非接触式 POS 盗刷场景，下游刷手还以每月 500 美元的价格订阅名为 `Z-NFC` 的定制 Android 应用：线下车手在新加坡、美国加利福尼亚州或田纳西州等地的零售商及电子产品/礼品卡门店 POS 终端前挥动携带 `Z-NFC` 的手机，该应用通过互联网将中国境内母机数字钱包的合法 NFC 支付交互实时中继至线下 POS 机完成隔空刷卡变现（多起案件中涉案人员已在新加坡及美国加州、田纳西州被警方逮捕）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体面向受害者的文字话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器化与模块化 PhaaS 架构（`darcula-suite`）**：基于 Node.js、React、SQLite 与 Docker 构建，部署脚本位于 `v3[.]magic-cat[.]world/install.sh`，从自建 Docker 镜像仓库拉取 `registry[.]magic-cat[.]world/v3/web` 与 `registry[.]magic-cat[.]world/v3/api`；定制模板以 `.cat-page` 归档格式分发，并与 Telegram 机器人接口集成实现实时上钩通知与虚拟卡图像生成。
* **多维反测绘与客户端混淆机制**：
  * **路径隐藏与单次 URL**：恶意登录/缴费表单隐藏在随机或指定子路径（如 `/track`、`/servicios`），主域名根目录仅返回域名停靠页或假零售网站（如 `LOAFING OUT LOUD` 模板）。
  * **访问控制矩阵**：服务端与前端校验结合目标国家 IP 白名单、高风险/安全厂商 IP 屏蔽、爬虫过滤及强制移动端 `User-Agent`；早期命中爬虫直接跳转至 Google 搜索猫品种页面。
  * **前端与源码混淆**：`darcula` 依赖 React 客户端动态渲染以规避无头检测缺失的传统爬虫；`Lighthouse` 采用重度 HTML 混淆与独特模板编号（如 Lucid 的 `kuda295` 主题标签）增加特征提取难度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Netcraft: Out of the Shadows — 'darcula' iMessage and RCS Smishing Attacks Target USPS & Global Postal Services (2024-03-27)](https://www.netcraft.com/blog/darcula-smishing-attacks-target-usps-and-global-postal-services)
  * [Netcraft: The Bleeding Edge of Phishing — darcula-suite 3.0 Enables DIY Phishing of Any Brand (2025-02-20)](https://www.netcraft.com/blog/darcula-v3-phishing-kits-targeting-any-brand)
  * [KrebsOnSecurity: Arrests in Tap-to-Pay Scheme Powered by Phishing & Z-NFC Relay (2025-03-21)](https://krebsonsecurity.com/tag/z-nfc)
  * [KrebsOnSecurity: China-Based SMS Phishing Triad (Darcula, Lighthouse, Lucid) Pivots to Banks & Apple/Google Pay (2025-04-10)](https://krebsonsecurity.com/2025/04/china-based-sms-phishing-triad-pivots-to-banks)
  * [Netcraft: AI-Enabled Darcula-Suite Makes Phishing Kits More Accessible, Easier to Deploy (2025-04-24)](https://www.netcraft.com/blog/ai-enabled-darcula-suite-makes-phishing-kits-more-accessible-easier-to-deploy)
  * [Netcraft: Inside the Lighthouse and Lucid PhaaS Campaigns Targeting 316 Global Brands (2025-09-17)](https://www.netcraft.com/blog/inside-the-lighthouse-and-lucid-phaas-campaigns-targeting-316-global-brands)
