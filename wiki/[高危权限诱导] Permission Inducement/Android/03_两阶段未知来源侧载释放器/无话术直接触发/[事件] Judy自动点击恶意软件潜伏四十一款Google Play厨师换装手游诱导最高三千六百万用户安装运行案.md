# [事件] Judy自动点击恶意软件潜伏四十一款Google Play厨师换装手游诱导最高三千六百万用户安装运行案

* **攻击类型**：高危权限诱导 / 官方商店长期潜伏的二阶段桥头堡恶意广告软件（隐藏 WebView 自动点击广告欺诈）
* **活跃时间与地区**：最早样本可追溯至 2016 年初（第三方开发者关联应用更新于 2016 年 2 月至 2017 年 5 月，Kiniwini 系列应用密集更新于 2017 年 3–4 月）；Check Point 于 2017 年 5 月 25 日公开披露并通报 Google 下架 · 全球 Google Play 用户（核心开发者位于韩国首尔，应用提供韩文、英文、日文等多语言版本） · 定量指标：涉及 **50 款** Google Play 应用（41 款由韩国公司 Kiniwini 开发，9 款来自其他开发者），累计下载量估计达 **850 万至 3,650 万次**（其中 Kiniwini 41 款占约 **450 万–1,850 万次**，精确统计区间 `4,620,000–18,420,000`；另 9 款占约 **400 万–1,800 万次**，精确区间 `4,215,000–18,060,000`），单款应用评论数超 **3,500 条**（如 `Chef Judy: Picnic Lunch Maker` 获 4.2 星评价与 50 万–100 万次安装）
* **涉事软件与样本**：
  * **核心开发者与主系列应用**：韩国公司 **Kiniwini**（Google Play 注册开发者名为 **ENISTUDIO corp.**，联系邮箱 `game@enistudio.co.kr`），旗下共 **41 款**恶意应用，主要分为 `Chef Judy` 烹饪类（如 `air.com.eni.ChefJudy030` `Chef Judy: Picnic Lunch Maker`、`Chef Judy: Halloween Cookies`、`Chef Judy: Dalgona Maker`）、`Fashion Judy` 换装类（如 `air.com.eni.FashionJudy061`、`Fashion Judy: Wedding day`）、`Animal Judy` 宠物照料类（如 `air.com.eni.AnimalJudy013`）及综合休闲类（`air.eni.JudySpaSalon` 下载量达 `1,000,000–5,000,000`、`air.com.eni.JudyHappyHouse`、`air.com.eni.JudyHospitalBaby`）。
  * **关联第三方开发者应用（9 款）**：包括 `DeepEnjoy`（`com.kakaotalkchatanalyst.ks`，`1M–5M`）、`App&Apps`（`com.appnapps.app77`，`1M–5M`）、`Sundaybugs`（`com.sundaybugs.spring.free`，`1M–5M`）、`JIZARD`（`com.lx5475.craftingbox2`，`500K–1M`）、`Neoroid`（`com.CoupleDday`、`com.PeriodCalendar`、`com.DogSound`）、`그린 스튜디오`（`com.MoneyBook`）及 `Wontime`（`com.lee.katocpic`）。
  * **恶意家族与样本标识**：`Judy`（自动点击广告恶意软件）；原始报告附录 3 归档了共 **50 个**涉案 APK 的 SHA-256 哈希（代表样本如 `a7e2030649cca0651730d4bea6f9c03200aaa3a0da56f112bf7c5691c172fcde`、`a649293a9420afdd9c034f74bc501eef645af1ca940346a59d0fc7aef9028dc9`、`407e92a8c83a1fc9797c7047a5084ffc3ca8616779bd7eb829c1a0210a731356` 等）。
  * **核心机制与能力**：无害桥头堡载荷（Bridgehead App）、后台静默广播接收器（Receivers）、C2 动态脚本拉取、桌面端 `User-Agent` 伪装、隐藏网页（Hidden Webpage）自动重定向与广告 `iframe` 点击劫持。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店正版休闲手游马甲潜伏与口碑诱导

* **行为序列与强迫交互**：
  1. 韩国正规企业实体 Kiniwini（ENISTUDIO corp.）在 Google Play 长期上架并高频更新 41 款画风精良、面向上游轻度游戏玩家（烹饪、时尚换装、萌宠养成）的休闲应用，且在官方商店页面维持 4 星以上高评分，其中多款应用已潜伏数年之久。
  2. 为绕过 Google Play 的 Bouncer 安全扫描机制，开发者在初始提交的安装包中仅内置表面无害的“桥头堡（bridgehead）”组件，不直接包含点击欺诈脚本；另有 9 款来自其他开发者的工具与生活类热门应用亦存在相同恶意代码复用迹象。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店页面真实展示文案（`Chef Judy: Picnic Lunch Maker`）】**
> * `"http://m.kiniwini.com New games are released every Thursday."`（“http://m.kiniwini.com 每周四发布新游戏。”）
> * `"Create delicious food with Judy."`（“和 Judy 一起制作美味食物。”）
> * `"You can see to eat by creating a delicious food in a variety of materials and a variety of cooking methods."`（“你可以用多种食材和烹饪方式制作并享用美味食物。”）
>
> **【原文转述话术】**
> * Check Point 指出，高评分与表面无害的日常娱乐功能使大量用户放松警惕，且恶意开发者在部分情况下还会诱导用户在不知情中留下正面评价以维持高信誉假象。

![阶段 1 实景（报告原图）：Chef Judy Picnic Lunch Maker 在 Google Play 的官方商店上架页与高下载量展示](../../../../assets/report_screenshots/p1_perm/research-checkpoint-com-c8df02299d_d0806fb2.png)

#### 阶段 2：用户安装启动触发后台接收器并拉取 C2 载荷

* **行为序列与强迫交互**：
  1. 受害者从 Google Play 官方商店下载并正常运行休闲游戏或工具应用时，客户端的桥头堡代码在后台静默注册系统广播接收器（receivers）。
  2. 接收器自动向攻击者控制的命令与控制（C2）服务器建立连接，从而在安装包落地后才动态接收真正的恶意载荷（包括 JavaScript 执行脚本、特定 `User-Agent` 字符串及目标受控网址）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：隐藏网页视图与桌面端身份伪装重定向

* **行为序列与强迫交互**：
  1. 收到 C2 下发的配置与脚本后，恶意软件在设备后台开启一个对用户完全不可见的隐藏网页视图（hidden webpage），不中断用户前台正常的烹饪或换装游戏画面。
  2. 在加载 C2 指定的目标 URL 时，客户端故意使用模仿 PC 桌面浏览器的 `User-Agent` 标识发起请求，并随服务端响应重定向至目标广告落地域名，掩盖移动设备真实来源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：自动定位广告元素欺诈点击并叠加高频弹窗逼迫误触

* **行为序列与强迫交互**：
  1. 目标网页在隐藏视图加载完成后，恶意软件执行由 C2 下发的 JavaScript 脚本，在页面 DOM 中搜索承载 Google 广告基础设施的 `iframe` 元素，自动定位横幅并模拟真实用户点击，借此向支付虚假流量与点击费用的网站开发商套取广告收益。
  2. 除后台隐蔽点击外，部分 `Judy` 样本还在前台向用户展示密集广告，在部分界面场景下几乎不给用户留出关闭空间、迫使用户不得不直接点中广告本身（部分警觉用户已在商店评论区反馈异常广告与联网更新故障）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 除后台静默点击外，应用在前端展示海量广告，部分界面设计令用户在没有其他操作余地的情况下被迫点击广告。

---

### 真实样本静态逆向与代码对抗特征

* **动态加载与绕过商店审核架构**：
  * **桥头堡分离架构**：安装包自身仅作为连接受害者设备与 C2 的“桥头堡（bridgehead）”以规避 Google Play Bouncer 静态检测，真正负责点击欺诈的 JavaScript 逻辑、目标网址和伪造 `User-Agent` 均在安装后由 C2 运行时下发。
  * **跨实体代码复用现象**：同一套点击欺诈机制除出现在 ENISTUDIO corp.（Kiniwini）旗下 41 款 `air.com.eni.*` / `air.eni.*` 系列应用外，还同步现身于另外 7 家开发者的 9 款热门应用中（部分应用自 2016 年起长期潜伏）。
* **隐蔽广告点击与 DOM 定位特征**：
  * 恶意 JavaScript 脚本通过在不可见网页中仿冒 PC 端 `User-Agent` 触发跳转后，专门检索包含 Google Ads 广告体系的 `iframe` 标签并自动触发点击回调，以此冒充桌面端合法人工流量完成广告点击套利。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Judy Malware: Possibly the Largest Malware Campaign Found on Google Play](https://research.checkpoint.com/2017/judy-malware-possibly-largest-malware-campaign-found-google-play)
