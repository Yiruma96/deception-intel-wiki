# [事件] Harly话费扣费木马刷榜伪装免费壁纸铃声游戏诱导开启NotificationListenerService截获并秒删订购PIN码案

* **攻击类型**：移动话费欺诈（Toll Fraud / WAP Billing Abuse） / 通知监听权限滥用
* **活跃时间与地区**：2020 年起基础设施持续活跃，2022 年由 Kaspersky 命名追踪，2023 年后创建至少 243 款关联应用，2025-03 由 HUMAN Security Satori 团队披露 · 全球 Google Play 平台（已排查下架 95 款恶意上架应用，样本安装量达数万至数十万次）
* **涉事软件与样本**：家族名称 `Harly`（演化自 `Joker` 话费木马）；伪装应用类型包括游戏、壁纸、手电筒与照片编辑器，代表披露应用 `ArtFlow - Daily Wallpapers`（版本 `1.0.4`，Android `8.0 and up`，显示 `100,000+ downloads`，发布于 `2024-12-31`，更新于 `2025-02-04`）；关键组件与高危接口 `NotificationListenerService`、Rust/Go/OLLVM 原生加密库（内嵌解密加载 DEX）、`BlackObfuscator`（Java 控制流平坦化混淆器）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法应用伪装与刷量造势引流

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷包装进壁纸、游戏、手电筒及照片编辑器等高频免费工具应用（如 `ArtFlow - Daily Wallpapers`）并上架 Google Play 商店。
  2. 通过自动化机器人（Bots）在短时间内人为刷高下载量至数万甚至十万级以上（如截图显示 `100,000+ downloads`），同时缺乏真实用户评价，以此营造“热门可信应用”假象诱导普通用户下载安装。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 伪装应用商店详情页文案】**
> * `"ArtFlow - Daily Wallpapers"`（ArtFlow - 每日壁纸）
> * `"The wallpaper that suits you is the most beautiful wallpaper ever! Each wallpaper in ArtFlow - Daily Wallpapers has been carefully selected by our editors in order to provide you with more suitable wallpapers. Blur: Blurring wallpapers makes certain images more suitable as home screen wallpapers."`（最适合你的壁纸就是有史以来最美的壁纸！ArtFlow - 每日壁纸中的每一张壁纸都经过我们编辑团队的精心挑选，为你提供更合适的壁纸。模糊效果：对壁纸进行模糊处理，使其更适合作为主屏幕壁纸。）

![阶段 1 实景（报告原图）：伪装壁纸应用 ArtFlow - Daily Wallpapers 在 Google Play 的商店详情与 100,000+ 刷量下载页](../../../../assets/report_screenshots/p1_perm/www-humansecurity-com-ddf1a25b36_703f61d2.png)

#### 阶段 2：本地混淆载荷解密与 C2 注册建联

* **行为序列与强迫交互**：
  1. 与传统 `Joker` 从 C2 动态拉取恶意代码的模式不同，`Harly` 直接将恶意代码加密内嵌在 APK 资源/资产文件或由 Rust/Go/OLLVM 构建的原生库中，并辅以 `BlackObfuscator` 对 Java 层代码做控制流平坦化混淆以规避静态审核。
  2. 受害者启动应用后，原生库在本地将加密载荷解密为 DEX 文件并动态加载，随后向 C2 基础设施上报设备状态以追踪感染主机并接收订阅任务配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Harly 样本使用 BlackObfuscator 对 Java 线程调度代码实施控制流平坦化混淆的逆向视图](../../../../assets/report_screenshots/p1_perm/www-humansecurity-com-ddf1a25b36_8ba3a100.png)

#### 阶段 3：后台访问 WAP 计费页与脚本自动化订购

* **行为序列与强迫交互**：
  1. 加载后的恶意 DEX 在后台静默访问目标运营商无线应用协议（WAP）计费订阅页面，面向游戏、壁纸或铃声等周期性付费增值服务发起订购请求。
  2. 木马从 C2 端点拉取针对不同订阅页面的 JavaScript 脚本条目并解析页面元素，自动完成表单点击、验证码绕过与订购提交，全程在用户无交互状态下触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：通知监听截获 PIN 码并静默消除扣费提醒

* **行为序列与强迫交互**：
  1. 当运营商下发用于二次确认订购的短信 PIN 码通知时，恶意 DEX 内置的 `NotificationListenerService` 实时读取该通知中的确认验证码并自动回填提交至订阅页面，完成话费代扣（Toll Fraud）闭环。
  2. 为防止受害者察觉异常订阅，该服务随即隐藏并消除状态栏上的 PIN 码通知消息，使用户在毫无感知的情况下持续承担高额话费账单扣费。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地载荷封装与多层隐匿（区别于 Joker）**：
  * **原生库加密容器**：分析样本显示，恶意模块由 Rust 编写的原生库携带加密载荷，应用启动时在内存中解密释放出可执行 DEX，避开应用商店基于外联下载恶意代码的传统静态检测。
  * **Java 控制流平坦化对抗**：广泛采用开源混淆器 `BlackObfuscator` 将控制流打散为 `while (true)` + `switch (hashCode() ^ ...)` 状态机分发结构（见阶段 2 逆向截图），并结合 Rust/Go 原生代码或 OLLVM 提高逆向分析成本。
* **恶意 DEX 核心职责划分**：解密后的 DEX 集中承担三项功能：（1）注册 `NotificationListenerService` 读取订阅 PIN 码并消除通知；（2）在后台执行 JavaScript 自动化脚本解析并点击 WAP 订阅页；（3）与 C2 服务器通信同步感染设备及任务状态。
* **基础设施暴露与可追踪性**：Satori 团队逆向旧样本时发现攻击者基础设施曾暴露历史域名、IP、接口端点及自 2020 年起沿用的通信解密密钥；其中一个端点暴露了 2023 年以来创建的 243 款新旧应用清单，另一端点暴露了用于不同订阅页自动化点击和验证码绕过的 JavaScript 规则列表。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Satori Perspectives: Tracking the Ongoing Evolution of Harly Trojan Android Fraud - HUMAN Security](https://www.humansecurity.com/learn/blog/satori-perpectives-tracking-the-ongoing-evolution-of-harly-trojan-android-fraud)
