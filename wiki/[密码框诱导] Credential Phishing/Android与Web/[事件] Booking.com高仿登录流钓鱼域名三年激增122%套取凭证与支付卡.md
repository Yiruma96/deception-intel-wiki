# [事件] Booking.com高仿登录流钓鱼域名三年激增122%套取凭证与支付卡

* **攻击类型**：旅游业高仿品牌钓鱼（Brand Impersonation Phishing） / 凭证与支付卡信息收割（Credential & Payment Card Harvesting）及酒店管理后台（Extranet）克隆钓鱼
* **活跃时间与地区**：2023 年 5 月至 2026 年 5 月（三年周期持续激增；2026 年 6 月 Check Point Research 披露；关联酒店后台克隆样本捕获于 2026 年 5 月 27 日） · 全球旅游业（针对华语、加拿大、马来西亚及全球出行旅客，以及酒店商家后台运营人员） · **核心定量指标**：
  * 2026 年 5 月酒店与旅游业机构周均遭受网络攻击 **2,291 次**，同比去年增长 **24%**（同期全行业全球平均仅增 2%），较 2023 年 5 月（1,032 次）三年累计激增 **122%**。
  * 仅 2026 年 5 月单月新注册旅游相关域名达 **47,318 个**（环比 4 月增长 **33%**，同比 2025 年 5 月增长 **19%**），其中每 **112 个** 新域名中即有 1 个被判定为恶意或可疑。
  * 同期监测到三起大规模批量注册活动：210+ 个顺序编号酒店诱饵域名（`hotel-stay[N].com` / `stay-hotel[N].com`）、使用 `.ink` 顶级域仿冒 American Express 与 Lloyds Travel Choice 联名旅游奖励域名，以及横跨 **108 个不同顶级域**（含 `.cruises`、`.miami`、`.international`）泛洪仿冒 `"Fora Travel"` 的域名集群。
* **涉事软件与样本**：
  * **被仿冒品牌与钓鱼域名**：
    * Booking.com 仿冒集群：`bookingni[.]com`（完整复刻登录流套取账密与支付卡）、`booking-cn[.]com`、`booking-hk[.]com`、`booking-jp[.]com`、`booking-zh[.]com`
    * Airbnb 仿冒站点：`airbnb-ca[.]com`（定向针对赴加旅客）
    * Skyscanner 仿冒集群：`skyscanners[.]shop`、`skyscanners[.]life`（报告附图亦见 `skyscanners.xyz`）
    * 批量注册模板：`hotel-stay[N].com`、`stay-hotel[N].com`、含 `"happytrip"` / `"travelchoice"` 字样的 `.ink` 域名，以及 108 个仿冒 Fora Travel 的多后缀域名
  * **关联本地下载实样（B2B 酒店 Extranet 后台克隆）**：
    * 样本 SHA-256：`a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927`（154,616 字节整页克隆 HTML，保留真实路径 `admin[.]booking[.]com/hotel/hoteladmin/extranet_ng/manage/booking[.]html?res_id=5594560211&hotel_id=179929`，页面呈现 `"Mantra Bunbury"` 订单上下文并叠加 `"Session Verification Required"` 弹窗；本地总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/BookingExtranet-Phish_a8602645ad4c_a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/BookingExtranet-Phish_a8602645ad4c7a9d.html`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：旺季前批量囤积高仿域名与本地化诱饵引流

* **行为序列与强迫交互**：
  1. 攻击者在暑期出行高峰前集中批量注册与主流订房平台仅一两个字符之差的高仿域名（或先保持域名休眠等待旺季流量高峰激活）。
  2. 面向特定语种和目的地旅客搭建高度本地化首页：例如 `booking-hk[.]com` 与 `booking-cn[.]com` 以简体中文呈现「缤客Booking全球旅行预订官方网站」、人民币（RMB）计价及「畅享年中大促 / 立省 15% 或更多」横幅；`airbnb-ca[.]com` 展示落基山脉摄影及蒙特利尔、多伦多、温哥华、班夫房源；`skyscanners[.]shop` 与 `skyscanners[.]life` 则挂出马来西亚度假村「预售价」优惠。
  3. 针对酒店商家侧（B2B）目标，攻击者则保存真实 Booking.com Extranet 订单页（含真实 `hotel_id`、`res_id` 与 `ses` 会话参数上下文）制作整页克隆诱饵投递给酒店工作人员。
* **真实诱骗原话 / 界面文案**：

> **【高仿中文版 Booking.com 钓鱼首页文案（`booking-hk[.]com` 实景）】**
> * 「缤客Booking全球旅行预订官方网站」
> * 「搜索酒店、民宿以及更多精选房源…」
> * 「限时活动 · 畅享年中大促：即刻规划下半年理想旅程，预订全球精选参与活动住宿，立省 15% 或更多。」
> * 「开启 Genius 会员蜕变：登录即可免费尊享全球数万家参与活动住宿的精选 9 折及以上优惠，伴您轻松省更多。」

![阶段 1 实景（报告原图）：Check Point 捕获的高仿中文 Booking.com 钓鱼首页（booking-hk.com），借年中大促与会员登录诱导旅客进入后续流程](../../assets/report_screenshots/p2_cred/blog-checkpoint-com-715bc9998a_7572a4c7.png)

#### 阶段 2：高仿登录流与「会话过期重新验证」紧迫框诱导

* **行为序列与强迫交互**：
  1. 旅客在仿冒首页点击「立即登录」「寻找优惠」或预订按钮后，进入高仿 Booking.com 登录流程（如 `bookingni[.]com`），页面复刻官方登录框诱导用户输入平台账号与密码。
  2. 在酒店商家后台克隆实样（`a8602645ad4c`）中，网页打开后背景直接显示真实酒店订单详情（`Mantra Bunbury` / `179929`），前景立即弹出带 2 分钟倒计时的蓝白安全模态框，谎称会话已过期需重新验证方可查看订单详情与支付信息，同时嵌入「I'm not a robot」人机验证复选框制造官方安全校验假象。
* **真实诱骗原话 / 界面文案**：

> **【关联实样 `a8602645ad4c` 弹出模态框原话】**
> * 标题：`"Session Verification Required — Booking.com Security"`（直译：「需要会话验证 —— Booking.com 安全中心」）
> * 正文：`"Your session has expired or requires re-verification. Complete the check below to access reservation details and payment information."`（直译：「您的会话已过期或需要重新验证。请完成下方校验以访问预订详情和付款信息。」）
> * 倒计时与复选框：`"Verification expires in 2:00"`（直译：「验证将在 2:00 后过期」） / `"I'm not a robot"`（直译：「我不是机器人」）

![阶段 2 实景（本机实拍）：Booking.com 酒店后台克隆实样（a8602645ad4c）脱机浏览器渲染画面，前景弹出带 2 分钟倒计时与人机勾选框的伪造会话验证窗](../../assets/samples/web/a8602645ad4c_offline_browser.png)

#### 阶段 3：支付卡详情与「预售定金」信息收割

* **行为序列与强迫交互**：
  1. 在 `bookingni[.]com` 等面向旅客的钓鱼站中，系统在套取 Booking.com 登录凭证后进一步衔接支付卡信息采集页，诱导旅客输入信用卡/借记卡卡号、有效期与安全码完成所谓的订单确认或优惠锁定。
  2. 仿冒 Skyscanner 的 `skyscanners[.]shop`、`skyscanners[.]life` 则直接以度假村预售折扣收取旅客押金/订金，资金被直接转走而不会生成任何真实酒店预订。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Check Point 报告指出，`bookingni[.]com` 完整复刻 Booking.com 登录流以收割账号凭据与支付卡详情；`skyscanners[.]shop` 与 `skyscanners[.]life` 展示看似真实的马来西亚度假村「预售价（"presale price"）」酒店优惠，在收取定金后并不对应任何真实预订。

---

### 真实样本静态逆向与代码对抗特征

* **本地实样 `a8602645ad4c` 整页克隆与反分析特征**：
  * **真实后台页面保存痕迹**：HTML 文件（154,616 字节）头部保留 `<!-- saved from url=(0225)hxxps://admin[.]booking[.]com/hotel/hoteladmin/extranet_ng/manage/booking[.]html?res_id=5594560211&hotel_id=179929&lang=xu&ses=a34bff08...&date_from=2026-05-25... -->`，直接内嵌真实酒店 ID（`179929`）与预订号（`5594560211`）上下文以增强说服力。
  * **官方静态资源镜像与前端控制**：样式、图标与静态资源直接引用 `cdn[.]cookielaw[.]org` 与 `r-xx[.]bstatic[.]com` 等官方/合规 CDN 资源；脚本禁用右键菜单（`contextmenu`），并通过前端队列调用 `q(['command_copied', {}])` 与 `q(['page_close', {time_on_page: ...}])` 监测用户复制及页面停留时长；该离线样本本身不含 `<input type="password">`，其前端弹窗侧重于 `"Session Verification Required"` 交互引导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point: Travel Phishing & Cyber Attacks Surging in 2026](https://blog.checkpoint.com/research/travel-phishing-and-cyber-attacks-are-surging-in-2026-growing-122-over-the-last-3-years-heres-what-cyber-criminals-are-actually-doing)
* **真实下载样本**：
  * Booking.com Extranet 克隆样本：SHA-256 `a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927` ｜ 本地总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/raw_archives/BookingExtranet-Phish_a8602645ad4c_a8602645ad4c7a9d4ee7e150e6a30102c32b38e5ae82349169e5da51db5b5927.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Web/malicious_samples/payloads/BookingExtranet-Phish_a8602645ad4c7a9d.html`
