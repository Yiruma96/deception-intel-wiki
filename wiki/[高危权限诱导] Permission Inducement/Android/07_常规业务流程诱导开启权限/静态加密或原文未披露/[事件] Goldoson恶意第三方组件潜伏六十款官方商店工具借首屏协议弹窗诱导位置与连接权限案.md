# [事件] Goldoson恶意第三方组件潜伏六十款官方商店工具借首屏协议弹窗诱导位置与连接权限案

* **攻击类型**：高危权限诱导 · 供应链/第三方恶意 SDK（Privacy-invasive Adware & Clicker）、过度运行时权限收集与隐藏 WebView 静默广告点击欺诈
* **活跃时间与地区**：2023-04 公开披露（McAfee Labs 于 2023 年 4 月 12 日发布研究报告） · 韩国为主（波及 Google Play 与韩国主流应用商店 ONE store） · 定量指标：共发现超过 `60` 款受感染官方商店应用（报告详列 `63` 款应用包名），其中 Google Play 累计下载量超过 `1 亿`次（`100 million+`），韩国本土 ONE store 累计安装量约 `800 万`次；约 `10%` 含 Goldoson 组件的应用在 Android 11 及以上版本仍声明了敏感权限 `QUERY_ALL_PACKAGES`；处置结果：经 McAfee 报告及 Google 通知，部分应用已从 Google Play 下架（Removed），其余由官方开发者更新移除该恶意组件（Updated）
* **涉事软件与样本**：
  * **恶意组件与检测名**：第三方恶意软件库 `Goldoson`（McAfee Mobile Security 检出名为 `Android/Goldoson`，以其首个被发现的远控域名 `goldoson.net` 命名；由第三方编写并被嵌入正版应用，非主应用开发者主动开发）
  * **受影响官方商店代表应用（含部分 10M+/5M+/1M+ 下载量应用）**：`com.lottemembers.android`（L.POINT with L.PAY，10M+，已更新）、`com.Monthly23.SwipeBrickBreaker`（Swipe Brick Breaker，10M+，已下架）、`com.realbyteapps.moneymanagerfree`（Money Manager Expense & Budget，10M+，已更新）、`com.skt.tmap.ku`（TMAP，10M+，已更新）、`kr.co.lottecinema.lcm`（롯데시네마，10M+，已更新）、`com.ktmusic.geniemusic`（지니뮤직 – genie，10M+，已更新）、`com.cultureland.ver2`（컬쳐랜드[컬쳐캐쉬]，5M+，已更新）、`com.gretech.gomplayerko`（GOM Player，5M+，已更新）、`com.megabox.mop`（메가박스(Megabox)，5M+，已下架）、`kr.co.psynet`（LIVE Score, Real-Time Score，5M+，已更新）、`sixclk.newpiki`（Pikicast，5M+，已下架）、`com.appsnine.compass`（Compass 9: Smart Compass，1M+，已下架）、`com.gomtv.gomaudio`（GOM Audio，1M+，已更新）、`com.gretech.gomtv`（곰TV，1M+，已更新）、`com.guninnuri.guninday`（1M+，已更新）、`com.itemmania.imiapp`（1M+，已下架）、`com.lotteworld.android.lottemagicpass`（1M+，已更新）、`com.Monthly23.BounceBrickBreaker`（1M+，已下架）、`com.Monthly23.InfiniteSlice`（1M+，已下架）、`com.pump.noraebang`（1M+，已更新）、`com.somcloud.somnote`（SomNote，1M+，已下架）、`com.whitecrow.metroid`（Korea Subway Info : Metroid，1M+，已更新）、`kr.co.GoodTVBible`（1M+，已下架）、`kr.co.happymobile.happyscreen`（1M+，已更新）、`kr.co.rinasoft.howuse`（UBhind，1M+，已下架）、`mafu.driving.free`（1M+，已下架）等共 63 款应用
  * **高危权限**：`QUERY_ALL_PACKAGES`（约 10% 受影响应用声明）、位置权限（Location，用于采集 GPS 及周边 Wi-Fi/蓝牙设备信息），以及应用运行时可能请求的其他权限（如存储 Storage、相机 Camera）
  * **全部 C2 与远控域名（27 个）**：`bhuroid.com`、`enestcon.com`、`htyyed.com`、`discess.net`、`gadlito.com`、`gerfane.com`、`visceun.com`、`onanico.net`、`methinno.net`、`goldoson.net`、`dalefs.com`、`openwor.com`、`thervide.net`、`soildonutkiel.com`、`treffaas.com`、`sorrowdeepkold.com`、`hjorsjopa.com`、`dggerys.com`、`ridinra.com`、`necktro.com`、`fuerob.com`、`phyerh.net`、`ojiskorp.net`、`rouperdo.net`、`tiffyre.net`、`superdonaldkood.com`、`soridok2kpop.com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方恶意库潜伏主流官方商店应用分发

* **行为序列与强迫交互**：
  1. 未知第三方将混淆后的恶意广告及数据采集库 `Goldoson` 嵌入面向韩国市场的第三方 SDK/外部库中，并随 `60` 余款流行工具、影音播放器、账单管理、导航、票务及休闲游戏应用一起上架 Google Play（累计超 1 亿次下载）与韩国 ONE store（约 800 万次安装）。
  2. 受害者直接从官方应用商店正常下载并安装这些高知名度应用，全程无任何侧载或来源异常告警，因而对应用及其内嵌组件具备天然信任。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用启动注册与运行时敏感权限获取

* **行为序列与强迫交互**：
  1. 应用启动运行的同时，`Goldoson` 库立即在后台完成设备注册，并向对应硬编码远控域名请求远程配置参数（不同宿主演化出不同的混淆类名与远程域名）。
  2. 在 Android 6.0 及以上系统环境中，宿主演示正常的运行时权限请求流程（如申请位置 Location、存储 Storage 或相机 Camera 权限）。由于主应用本身常具备地图导航、电影院/乐园票务、本地媒体播放或生活服务属性，用户往往在正常使用功能时点击允许位置等敏感权限；此外，即便在限制应用列表查询的 Android 11 及以上版本中，仍有约 `10%` 含该库的应用在清单中声明了 `QUERY_ALL_PACKAGES` 权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（McAfee 报告仅展示了运行时权限请求的演示流程，未公开引用特定弹窗诱导文案）。

#### 阶段 3：远程配置驱动周期性隐私与环境信标窃密

* **行为序列与强迫交互**：
  1. `Goldoson` 解析远程下发的 JSON 配置，根据 `collect_enable` 等开关字段及频率参数周期性触发数据采集任务。
  2. 一旦用户在宿主应用中授予了位置权限，`Goldoson` 不仅读取 GPS 定位历史，还会扫描并采集周边 **Wi-Fi 接入点的 BSSID（基本服务集标识符）与 RSSI（接收信号强度指示）** 以及 **附近蓝牙设备的 MAC 地址**——利用 Wi-Fi BSSID 与 RSSI 甚至可在室内实现比 GPS 更精确的定位。
  3. 同时，该组件结合 `QUERY_ALL_PACKAGES` 等权限收集用户设备上**已安装应用列表**，默认每隔 **2 天**（可由远程配置动态调整周期）将上述敏感数据以 JSON 格式打包加密回传至远程服务器，多项数据结合后足以唯一识别并追踪具体个人。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐藏 WebView 注入 HTML 执行静默广告点击欺诈

* **行为序列与强迫交互**：
  1. 当远程配置中的 `ads_enable` 等参数处于开启状态时，`Goldoson` 在用户完全无感知的后台环境中加载指定 HTML 代码。
  2. 组件将 HTML 注入一个**定制的隐藏 `WebView`（customized and hidden WebView）** 中，并在后台递归访问目标 URL 链条，持续制造虚假广告浏览与静默点击流量以牟取非法广告收益。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多态混淆与远控配置机制**：
  * **类名与域名变异**：`Goldoson` 库在不同宿主 APK 中使用经混淆且不断变异的类名（Mutating class names）及各自独立的远控服务器域名（共发现 27 个 `.com` / `.net` 域名），提高基于静态类名和单域名的特征检测难度。
  * **远程 JSON 动态调控**：每次应用运行时请求远控配置，配置项通过 `ads_enable`（控制隐藏广告点击模块）、`collect_enable`（控制隐私信息收集模块）及执行周期、触发条件等参数实现模块化精细开关。
* **敏感数据收集与隐藏广告点击实现**：
  * **组合定位与设备画像**：利用系统位置授权同时获取 GPS 轨迹、周边蓝牙 MAC 与 Wi-Fi `BSSID` / `RSSI`，结合已安装应用清单每 2 天以 JSON 格式回传。
  * **隐藏 WebView 递归访问**：不弹出任何可见广告窗口，而是创建定制隐藏的 `WebView` 实例直接注入远程 HTML 并递归访问广告链接，在无用户交互感知的前提下完成广告点击欺诈（Clicker）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Goldoson: Privacy-invasive and Clicker Android Adware found in popular apps in South Korea - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/goldoson-privacy-invasive-and-clicker-android-adware-found-in-popular-apps-in-south-korea)
