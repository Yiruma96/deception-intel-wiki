# [事件] Autolycos伪装网红美颜相机与趣味键盘诱导短信通知授权后台远程订阅暗扣案

* **攻击类型**：金融欺诈 · Android 话费欺诈与静默增值订阅木马（Toll Fraud / Fleeceware，属于 `Android/Trojan.Spy.Joker` 家族变种 `Autolycos`，Google 内部代号 `Bread`）
* **活跃时间与地区**：2021 年 6 月（安全研究员 Maxime Ingrao 发现并向 Google 报告）至 2022 年 7 月 13 日（最后 2 款涉事应用从 Google Play 下架）；Malwarebytes 与印度 CERT-In Cyber Swachhta Kendra 于 2022 年 7 月发布公开预警 · 全球 Google Play 用户（含欧洲、印度及亚太地区） · 定量指标：8 款搭载 Autolycos 的应用在 Google Play 累计下载量 **超 300 万次（3,000,000+）**；同期 Pradeo 另发现 4 款搭载 Joker 木马的应用（累计超 80,000 次下载）
* **涉事软件与样本**：
  * **恶意家族**：`Autolycos`（`Android/Trojan.Spy.Joker` 新变种；Google Play Protect 归类为 `Bread` 家族）
  * **8 款已核验 Google Play 涉事应用（名称 / 开发者 / 包名 / 下载量）**：
    1. `Vlog Star Video Editor` | `com.vlog.star.video.editor` | **1,000,000** 次下载
    2. `Creative 3D Launcher` | `app.launcher.creative3d` | **1,000,000** 次下载
    3. `Funny Camera` | 开发者 `KellyTech` | **500,000** 次下载（PEGI 3；原文未披露包名）
    4. `Wow Beauty Camera` | `com.wowbeauty.camera` | **100,000** 次下载
    5. `Gif Emoji Keyboard` | `com.gif.emoji.keyboard` | **100,000** 次下载
    6. `Razer Keyboard & Theme` | 开发者 `rxcheldiolola` | **50,000** 次下载（PEGI 3；原文未披露包名）
    7. `Freeglow Camera 1.0.0` | `com.glow.camera.open` | **5,000** 次下载
    8. `Coco Camera v1.1` | `com.toomore.cool.camera` | **1,000** 次下载
  * **关联同期 Joker 木马应用（Pradeo 披露）**：`Smart SMS Messages`（50,000+）、`Blood Pressure Monitor`（10,000+）、`Voice Languages Translator`（10,000+）、`Quick Test SMS`（10,000+）
  * **高危权限与变现通道**：SMS 读取权限（`SMS permissions`）、手机通知读取权限（`reading the phone's notifications`）；运营商直接代扣（Direct Carrier Billing, DCB）高价增值订阅服务

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交媒体高频广告投放与刷评冲榜引流

* **行为序列与强迫交互**：
  1. 攻击团伙针对视频剪辑、美颜相机、3D 桌面启动器与个性化键盘主题等热门日常工具类别，在社交媒体平台发起大量广告推广活动（numerous advertising campaigns on social media）。
  2. 社交广告流与自然下载共同推高了这 8 款应用在 Google Play 商店内的热度与排名，同时恶意软件作者利用僵尸账号（bots）批量刷出高分好评以维持看似可信的商店评分，进一步扩大自然检索下载量。
* **真实诱骗原话 / 界面文案**：原文未披露社交广告具体投放文案。

#### 阶段 2：官方商店美颜/主题功能包装诱导下载安装

* **行为序列与强迫交互**：
  1. 受害者通过社交广告或 Google Play 搜索跳转至官方应用商店详情页（如 `Funny Camera` 标示 500K+ 下载量与 PEGI 3 分级，`Razer Keyboard & Theme` 标示 50K+ 下载量与 PEGI 3 分级），展示“一键美白牙齿、磨皮、瘦脸”或“数百款炫酷 3D 键盘主题”等精修宣传图。
  2. 8 款应用均拥有看似正常的实用工具外观与数十万至百万级的下载体量，受害者因此信任官方商店分发渠道并点击 `Install` 完成安装。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 商店应用简介诱饵文案（来自 CERT-In 报告原图）】**
> * `Funny Camera`：`"Funny Camera in just one tap: Whitening teeth, smooth skin, reshape faces"`（一键搞定趣味相机：美白牙齿、平滑肌肤、重塑脸型）
> * `Funny Camera` 宣传图标签：`"Effective Panorama"` / `"HD Video"` / `"Face Autofocus"`（高效全景 / 高清视频 / 人脸自动对焦）
> * `Razer Keyboard & Theme`：`"Razer Keyboard For Android is our new keyboard app for Android, created just for you! This awesome app will completely change the way you type your text messages!"`（Android 版 Razer 键盘是我们专为 Android 打造的全新键盘应用！这款超棒的应用将彻底改变您输入短信的方式！）

![阶段 2 实景（报告原图）：Funny Camera 在 Google Play 商店页面展示 500K+ 下载量、PEGI 3 分级及一键美颜功能宣传](../../../../assets/report_screenshots/p3_ff/www-csk-gov-in-9a7573952d_b76542ee.png)

![阶段 2 实景（报告原图）：Razer Keyboard & Theme 在 Google Play 商店页面展示 50K+ 下载量、PEGI 3 分级及个性化炫酷键盘主题宣传](../../../../assets/report_screenshots/p3_ff/www-csk-gov-in-9a7573952d_3b173a54.png)

#### 阶段 3：安装及初始化阶段索取短信与通知读取权限

* **行为序列与强迫交互**：
  1. 应用在安装或运行过程中向受害者请求授予读取短信内容权限（`SMS permissions`），并获取读取手机通知栏消息的能力（`reading the phone's notifications`）。
  2. 由于受害者期待尽快启用相机滤镜或自定义键盘，往往忽略了美颜相机或主题键盘本身与短信/通知权限毫无业务关联，从而点击授予相关权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

#### 阶段 4：远端浏览器代执订阅请求与静默截获 OTP 扣费

* **行为序列与强迫交互**：
  1. 为彻底隐蔽端侧异常界面，Autolycos 放弃了传统 Joker 变种在本地隐藏或嵌入 `WebView` 加载订阅页的做法，而是将付费增值订阅 URL 交由**远端服务器浏览器（remote browser）**执行。
  2. 远端浏览器执行订阅页面后，木马将返回结果直接封装进后台 HTTP 请求中完成交互；受害者设备屏幕全程不显示任何可疑网页视图，也无从察觉应用正在发起订阅。
  3. 当运营商或增值服务商向受害者手机下发用于确认订购的短信一次性密码/验证码（OTP / verification PIN code）时，Autolycos 通过已获取的短信权限或通知读取能力静默截获该验证码并回传完成确认。
  4. 受害者在完全不知情且未明确同意的情况下被订阅高额**运营商直接代扣（Direct Carrier Billing, DCB）**付费服务，直至事后核对手机话费账单或银行对账单才发现持续扣款。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无 WebView 的远端浏览器代执架构**：
  * 传统 `Android/Trojan.Spy.Joker`（`Bread`）家族通常依赖在应用内加载不可见或极小尺寸的 `WebView` 完成点击广告与运营商订阅交互；而 `Autolycos` 变种彻底移除了本地 `WebView` 依赖，改为**在远端浏览器执行目标订阅 URL 后将结果嵌入本地 HTTP 请求回传**（`Autolycos avoids WebView by executing URLs on a remote browser and then including the result in HTTP requests`），显著降低了端侧界面暴露或异常流量渲染引起用户警觉的概率。
* **极小化代码足迹与敏感 API 掩码**：
  * 延续 Joker / Bread 家族一贯的对抗特征，样本保持极小的恶意代码体积，并对短信及话费欺诈所需的基础接口调用（如关闭 Wi-Fi 以切换至移动数据网络识别手机号等典型操作所需 API）采用多种掩码与隐藏手法，以规避 Google Play 自动化审核与安全研究人员的静态特征检索（本案中最初 8 款应用从 2021 年 6 月首次上报至 2022 年 7 月 13 日全部下架历时逾一年）。
* **双通道验证码截获**：同时具备通过 `SMS` 权限读取短信以及通过读取系统通知（`notifications`）提取运营商 DCB 订阅验证 PIN 码/OTP 的能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New variant of Android SpyJoker (Autolycos) removed from Play Store after 3 million+ installs | Malwarebytes](https://www.malwarebytes.com/blog/news/2022/07/new-variant-of-android-spyjoker-malware-removed-from-play-store-after-3-million-installs)
  * [Autolycos Malware Advisory | CERT-In Cyber Swachhta Kendra](https://www.csk.gov.in/alerts/Autolycos_Malware.html)
* [Google Boots Multiple Malware-laced Android Apps from Marketplace - Threatpost](https://threatpost.com/google-boots-malware-marketplace/180241)
* [Google Play Store 中再現惡意軟體，下載次數達300 萬次 - TWCERT/CC](https://www.twcert.org.tw/newepaper/cp-96-6311-9d46a-3.html)
