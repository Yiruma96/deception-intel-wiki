# [事件] iOS日历订阅ics恐吓弹窗与dataaccessd废弃域名接管投毒

* **攻击类型**：高危权限诱导 / iOS 日历订阅（`webcal://` / `.ics`）持续推送投毒、废弃域名抢注接管与推送通知诈骗
* **活跃时间与地区**：2020—2026 年（Bitsight TRACE 与 Malwarebytes 于 2025-11 至 2025-12 集中披露） · 全球范围（美国占比最高）；定量指标：Bitsight Sinkhole 监测发现逾 390 个废弃/被控日历域名每日收到约 400 万台独立 IP 的 iOS/macOS 终端同步请求（首批德国节假日单域名即达 1.1 万独立 IP/日，347 个扩展域名合计约 400 万 IP/日，新注册 60 个相关域名再增 50 万 IP/日）；跨基础设施累计映射 1,300+ 个日历与推送诈骗域名（含复用指纹脚本的 454 个域名及共享 SSL 主题的 1,000+ 域名），关联分支亦发现逾 11,000 个伪装轻量 APK 样本与 4,100+ 个同类恶意 APK
* **涉事软件与样本**：网页劫持载荷 `Balada Injector`；跨 454 个恶意日历域复用的混淆 FingerprintJS 设备指纹脚本（SHA-256: `e05c546f30212173ba878c31bbd8b93216cab1e847676b7bae870719f37dd7a5`）；核心 `webcal://` 与跳转/投递域名含 `mos3[.]biz`、`mo17[.]biz`、`topwebsites1d[.]com`、`1downloadss0ftware[.]xyz/gogo/gotb/` 及共享 SSL 主题（`0.allowandgo[.]com`、`0.blueandbesthome[.]com`、`0.mo12[.]biz`）；iOS 后台同步守护进程 `dataaccessd/1.0` 与未覆盖个人订阅的 MDM 配置项 `com.apple.subscribedcalendar.account`；衍生载体含伪装为《Genshin Impact》《Plant vs Zombies》的轻量 WebView APK 与含短链的诱饵 PDF

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页挂马劫持、伪人机验证与多渠道引流

* **行为序列与强迫交互**：
  1. **受损站点静默跳转（Balada Injector 链）**：受害者访问被植入混淆 JavaScript 的正规网站，脚本先检测管理员 Cookie（非管理员访问者被无缝导向中间跳转域如 `linetoslice[.]com`、`readytocheckline[.]com` 等），在目标网页加载前直接弹出伪装成浏览器校验或人机验证的诈骗页。
  2. **流氓广告、诱饵 PDF 与轻量 APK 导流**：攻击者同步通过影剧下载/汽车手册等诱饵 PDF 中的短链接、伪装成热门游戏的数 KB 轻量 APK（启动后隐藏图标并用 WebView 打开跳转链，甚至将底层页面刷新为 `google[.]com` 以保留前台弹窗）以及邮件附件/即时通讯链接扩大触达。
  3. **强迫点击循环**：伪造人机验证遮罩强制要求点击允许；若受害者点击关闭或「Block」，脚本随即循环重定向至备用 `.biz` / `.bid` 域名继续施压。
* **真实诱骗原话 / 界面文案**：

> **【伪装人机验证与浏览器校验弹窗文案】**
> * `"Click Allow"`（点击允许）

#### 阶段 2：空白标题视觉遮蔽与原生 `webcal://` 日历订阅植入

* **行为序列与强迫交互**：
  1. 受害者点击伪验证页的允许按钮后，页面唤起 iOS 原生 `webcal://` 订阅确认弹窗（或在桌面/移动端注册持久化推送 Service Worker）。
  2. 攻击者刻意将日历订阅名称留空、填充大量空白字符，或伪装为 `"Events"`、`"Amazon"` 等无害名称，将下方真实的恶意服务器 URL 挤出弹窗可视区域，诱导用户误触系统确认键写入「已订阅日历」账户。
  3. **废弃正规域名抢注支线**：即便用户此前主动订阅的是正规公共日历（如德国公共/学校假期、FIFA 2018 赛程、伊斯兰历等），一旦原域名过期被黑产抢注，既有终端无需任何新增交互即自动落入攻击者控制。
  4. **邮件/日历自动添加支线**：Malwarebytes 观察到攻击者亦通过邮件发送钓鱼日程邀请，利用 Outlook/Gmail 默认自动将未知发件人邀请写入日历的设置绕过拦截，并借多端同步造成“删除后反复重现”。
* **真实诱骗原话 / 界面文案**：

> **【日历订阅伪装标题与系统确认交互按钮】**
> * 伪装订阅标题：纯空白字符、`"Events"`（事件/日程）、`"Amazon"`（亚马逊）
> * 系统确认按钮：`"Cancel"`（取消） / `"Subscribe"`（订阅）

#### 阶段 3：`dataaccessd` 后台静默同步与锁屏恐吓/钓鱼轰炸

* **行为序列与强迫交互**：
  1. 由于 Apple iCalendar 采用客户端直连架构（不同于 Google Calendar 服务端代理），iOS/macOS 后台守护进程 `dataaccessd/1.0` 会持续直连订阅域名拉取 `.ics` 文件（请求头含 `Accept: text/calendar`），使攻击者可随时修改服务端 `.ics` 批量向数百万设备推送全天候日程弹窗，并借周期性同步流量追踪设备活跃度与地理位置。
  2. 原生日历提醒天然享有用户高信任度且不受垃圾邮件过滤器审查，且企业 MDM 载荷 `com.apple.subscribedcalendar.account` 仅管理 MDM 下发订阅而无法枚举或阻断用户自行添加的恶意日历。
  3. 攻击者借全天候震动警报推送“手机已遭入侵/中毒”、虚假“即将扣款”账单预警（如伪冒 Geek Squad 账单更新会议）、大促折扣或“暴露在线需安装 VPN”等高紧迫性提醒。
* **真实诱骗原话 / 界面文案**：

> **【原生锁屏日历中毒恐吓与 VPN 诱导原话】**
> * `"Your iPhone has been hacked"`（你的 iPhone 已被黑客入侵）
> * `"Clear your iPhone from malicious attacks!"`（清除你 iPhone 上的恶意攻击！）
> * `"Click NOW to secure your iPhone!"`（立即点击以保护你的 iPhone！）
> * `"you may be exposed online, use a VPN to fix it"`（你可能正暴露在网络风险中，请使用 VPN 修复）
>
> **【仿冒促销与紧急扣款钓鱼日程文案】**
> * `"Black Friday Sale! Tap here."`（黑色星期五大促！点击此处。）
> * `"Exclusive Apple Store Deal"`（Apple Store 专属优惠） / `"Amazon Sale"`（亚马逊促销） / `"Exclusive Discounts"`（专属折扣）
> * `"impending payment"`（即将扣款）

#### 阶段 4：流氓 VPN 变现、客服远控与新型零交互/AI 越狱收割

* **行为序列与强迫交互**：
  1. **广告流量变现与流氓软件收割**：黑产平台（如 Pushground、ezmob、richads 等将此包装为高回报「iOS Push」广告位）与团伙引导受害者点击日程链接，诱导安装将设备变为黑产住宅代理节点的流氓 VPN、高价自动续费清理软件（Fleeceware），或跳转高仿页面窃取登录凭据与银行卡信息。
  2. **假技术支持电话/会议收割**：针对含电话或会议链接的伪造扣款日程，攻击者以假客服话术诱导受害者安装远程监控管理工具（RMM）、购买高价虚假服务或直接套取银行账户信息。
  3. **前沿无交互与 AI 提示注入扩展**：Bitsight 警示日历 `.ics` 已演变为低交互攻击面——开源协作套件（如 Zimbra 的 `CVE-2025-27915`）曾因未充分过滤 `.ics` 中 HTML 内容引发存储型 XSS 窃密；安全研究亦验证可在日历事件描述中植入针对端侧 AI 助手（如 Gemini）的 `Promptware` 越狱提示词，一旦用户让 AI 总结日程即可触发越权动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双线日历同步基础设施指纹**：
  * **早期 Base64 URI 网络（2020—2023）**：所有终端向域名发起 Base64 编码路径的 `.ics` 同步请求，服务端呈现一致部署指纹（`openresty/1.15.8.3`、固定 `ex=` Cookie 及 `Max-Age=600` / `172800`），并复用混淆版 FingerprintJS 指纹采集脚本（SHA-256 `e05c546f...`）配合流量分发系统（TDS）在双域名间弹跳。
  * **活跃 `webcal` 参数网络（延续至 2025）**：采用 `/?webcal=...` 与 `/?p=...` 两类路径，依托 `.biz` / `.bid` 域名与共享 SSL 证书主题部署于 DigitalOcean、Scaleway 等主机商，同时向桌面和移动用户下发推送通知订阅与 `.ics` 日历载荷。
* **前端多阶混淆与角色分流**：`Balada Injector` 向受损站点 `<head>` 注入动态字符拼接与混淆脚本，按多跳链路向 DOM 重新注入后续载荷，并在客户端读取登录态 Cookie 区分目标（管理员触发后门插件安装，普通访客转入日历/推送诈骗链）。
* **协议与治理盲区**：iOS `dataaccessd/1.0` 对用户已订阅的外部 `.ics` 源无代理隔离且缺乏过期域名失活熔断机制，叠加企业 MDM 无法读取或禁止个人日历订阅的接口空白，形成高持久、跨设备的隐蔽下发通道。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AVG Signal: iPhone Calendar Virus — What Is It and How Do You Get Rid of It? (2024)](https://www.avg.com/en/signal/remove-iphone-calendar-virus)
  * [Bitsight TRACE Research: The Hidden Dangers of Calendar Subscriptions — 4 Million Devices at Risk (2025)](https://www.bitsight.com/blog/hidden-dangers-calendar-subscriptions-4-million-devices-risk)
  * [Bitsight TRACE Research: Unsubscribed Doesn't Mean Disconnected — Persistent Risk of Calendar Domains (2025)](https://www.bitsight.com/blog/cyber-risk-from-calendar-subscriptions)
  * [Malwarebytes: Fake Calendar Invites Are Spreading — How to Remove & Prevent Them (2025-11)](https://www.malwarebytes.com/blog/news/2025/11/fake-calendar-invites-are-spreading-heres-how-to-remove-them-and-prevent-more)
