# [事件] Joker变种Enjoy SMS上架官方商店诱导设为默认短信应用及通知监听暗订增值业务案

* **攻击类型**：高危权限诱导 · 官方应用商店潜伏与默认短信接管 / 通知监听滥用（自动订阅高价 WAP 增值业务）
* **活跃时间与地区**：`Joker`（又名 `Bread`）自 2017 年起持续活跃；趋势科技于 2021 年 3 月披露 13 款新变种，Zscaler ThreatLabz 于 2022 年 7 月 18 日披露含 `Enjoy Message`（`Enjoy SMS`）在内的近期变种 · 全球 Android 设备（目标 WAP 订阅站点覆盖英文、德文、葡萄牙文、西班牙文、阿拉伯文、泰文等多语种地区） · 定量指标：2020 年初前 Google 已累计下架逾 **1,700 款**相关应用；Zscaler 在两个月内发现 **50 余款**独立 Joker 下载器应用，总下载量超过 **30 万次**；趋势科技披露的 13 款样本中单款最高下载量达 **100,000+**（另有多款达 `10,000+` 与 `5,000+`）
* **涉事软件与样本**：
  * **核心涉案应用与伪装类别**：涵盖通信、工具、个性化、摄影与健康五大类官方商店应用。Zscaler 重点剖析 `Enjoy Message`（包名 `sms.ienjoy.joysms.message`，文中亦称 `Enjoy SMS`），同期披露 `Simple Note Scanner`（`com.wuwan.pdfscan`）、`Universal PDF Scanner`（`com.unpdf.scan.read.docscanuniver`）、`Private Messenger`（`com.recollect.linkus`）、`Premium SMS`（`com.premium.put.trustsms`）、`Smart Messages`（`com.toukyoursms.timemessages`）、`Text Emoji SMS`（`messenger.itext.emoji.mesenger`）、`Blood Pressure Checker`（`com.bloodpressurechecker.tangjiang`）、`Funny Keyboard`（`com.soundly.galaxykeyboard`）等 50 余款应用（注：Zscaler 同篇研究亦报告了同期发现的 `FaceStealer` 与 `Coper` 样本，本案聚焦 Joker 分支）。
  * **趋势科技披露应用及哈希（部分代表）**：`com.daynight.keyboard.wallpaper`（下载 `100,000+`，SHA-256：`0e2accfa47b782b062cc324704c1f999796f5045d9753423cf7238fe4cabbfa8`）、`com.pip.editor.camera2021`（`10,000+`，`22ef4b0deefc5ccad73f838ec6cc4f99b412e43439435cb9cdbb760bc5e5dcdd`）、`com.super.color.hairdryer`（`10,000+`，`d1c8dc86601d6d36674b906c6179ef6983975bec5f731ff236e9720903c10cca`）、`com.super.star.ringtones`（`5,000+`，`847f124576b9ef0b20c8135b85be31f084d117910b6ee84bedd4bd8cf1130586`）、`com.light.super.flashlight`（`10+`，`f5224a4e7333713528aa99ddc1a15855061c268c73611f533bb2d2b61664ba7a`）、`org.my.favorites.up.keypaper`（`459f6836cdfefdb2e1d32f3a2d739c27048797000b269d47ca9a6d9de2f664f2`）、`cool.girly.wallpaper`（VirusTotal 检出的 `SubscribeSDK` 调试样本，`3c560b87d30a5e57457d3838e759a8ed019a829f29843d9cc21a5e4ab356c9a0`），以及 `com.hit.camera.pip`、`com.ce1ab3.app.photo.editor`、`com.photo.modify.editor`、`com.better.camera.pip`、`com.face.editor.photo`、`com.background.wallpaper.keyboard`（均判定为 `AndroidOS_JokerA.A`）。
  * **高危权限与系统机制**：默认短信应用角色（`Default SMS app` / `READ_SMS` 相关能力）、通知监听服务（`NotificationListenerService`，写入 `enabled_notification_listeners` 读取含一次性验证码在内的系统通知）、自定义 `WebView` 隐蔽加载。
  * **关联基础设施（IOC）**：`givehotdog[.]com`、`trustcats[.]com`、`giveme8[.]com`、`xjuys[.]oss-accelerate[.]aliyuncs[.]com/xjuys`、`xjuys[.]oss-accelerate[.]aliyuncs[.]com/fbhx1`、`xjuys[.]oss-accelerate[.]aliyuncs[.]com/fbhx2`、`139[.]177[.]180[.]78/hell`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店伪装上架与载荷隐藏过审

* **行为序列与强迫交互**：
  1. 攻击者以通讯增强、PDF 扫描、键盘美化、相机滤镜、手电筒或健康监测等常见工具身份向 Google Play 批量提交应用；其中部分应用（如 `org.my.favorites.up.keypaper`）早期版本保持洁净，待累积下载后通过版本更新植入恶意释放器，或直接借助商业加壳与混淆封装绕过静态查杀及商店审核。
  2. 在 `Enjoy Message` 样本中，攻击者将加密载荷伪装成开源电话号码库资源文件，使病毒扫描难以在审核期发现异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 涉案应用在 Google Play 商店页面以“主题短信”“PDF 扫描”“个性化键盘”或“图片编辑”等日常实用功能吸引用户下载（原文未披露应用商店详情页的逐字宣传语）。

#### 阶段 2：诱导授予默认短信身份与通知监听权限

* **行为序列与强迫交互**：
  1. 以 `Enjoy Message` 为代表的短信类变种在用户启动应用后，借助“替代/美化原生短信收发”的业务合理性，引导用户将其设为系统默认短信应用，从而合法获得读取与拦截短信的高危权限。
  2. 其余工具或壁纸类 Joker 变种则诱导用户在系统设置中开启 `NotificationListenerService`（通知监听服务），获取读取全量通知栏消息（含银行与运营商下发 OTP 短信通知）的能力。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意短信应用借正常使用短信功能之名请求用户将其设置为默认短信客户端，或请求开启通知读取权以触发后续自动化链路（原文未转录弹窗具体逐字文案）。

#### 阶段 3：沙箱逃逸与多阶段动态解密拉取

* **行为序列与强迫交互**：
  1. 客户端启动后先检测自身是否运行于沙箱环境，并校验应用包在 Google Play 上是否仍处于在线状态；确认处于真实端侧环境后，方才执行载荷释放流程。
  2. 样本通过运行时解密本地隐藏资源（如 `Enjoy Message` 利用自身包名派生 AES 密钥并借助原生 `.so` 解密后下载第三阶段恶意 JAR；趋势科技分析变种则先解密 `asset/settings.bin` 收集包含 `Install Referrer` 的元数据并向 C2 获取密钥，继而解密 `asset/cache.bin`），最终加载主执行入口（如 `com.unite.loader.LoaderExternalClass`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台静默访问 WAP 计费页与截码自动订阅

* **行为序列与强迫交互**：
  1. 恶意模块收集设备信息与本机号码，通过 C2 下发（或借助 Firebase 消息触发 `onMessageReceived` -> `doOffer`）获取目标增值业务订阅网址及自动化操作脚本（测试版本中亦曾内置 `autopilot.js`）。
  2. 应用在定制 `WebView` 中后台静默打开海外高价 WAP 服务订阅页并注入控制脚本，依次自动选择移动运营商、填入用户 MSISDN（手机号码识别码）、点击获取 OTP 按钮，并在遇到简易验证码验证时予以绕过。
  3. 当运营商下发订阅确认短信或通知时，恶意应用利用已窃取的默认短信或 `NotificationListenerService`（`onNotificationPosted`）权限无声截获一次性 PIN/OTP 码，自动回填至网页输入框并触发点击订阅按钮，受害者在毫无察觉的情况下承担高额扣费。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽载荷与密钥派生机制**：
  * `Enjoy Message` 将加密后的后续载荷置于伪装成 Google 开源电话号码格式化库的路径下（经反混淆可见路径为 `io/michaelrocks/libphonenumber/android/data/PhoneNumberAlternateFormatsProto_53`），并使用应用包名派生哈希作为 AES 或 DES 解密密钥，减少针对单个马甲包的定制化成本；部分变种还将载荷经 XOR、AES、DES 或 ElGamal 加密后藏于 `.json`、`.ttf`、`.png` 资源或清单 `meta-data` 中。
  * 原生库加载对抗：`Enjoy Message` 携带 ARM ABI 原生 `.so` 库以规避主流基于 x86 架构的动态分析沙箱，通过 `System.loadLibrary` 触发 `onInstall`，调用混淆为类似常见 SDK 的类与方法（如 `com.Brling.Wnjre`）解码 Base64 内容并拉取远端 JAR。
* **模块化 SDK 演进与自动化核心类**：
  * 趋势科技分析的变种（含 VirusTotal 上的 `SubscribeSDK` 调试包 `cool.girly.wallpaper`）已呈现 SDK 化趋势，类名与子包经重度混淆且字符串采用 AES + Base64 加密；主载荷以 `com.unite.loader.LoaderExternalClass` 为入口，核心方法涵盖 `Init`（元数据收集与配置解密）、`loadUrl` / `doOffer`（创建自定义 `WebView` 并注入 C2 下发脚本）、`onNotificationPosted`（监听短信通知提取 OTP）及 `onMessageReceived`（响应 Firebase 推送触发订阅流程）。
  * 本地调试遗留文件 `autopilot.js` 与部分 C2 管理端均包含中文代码注释，内含数百个多语种地区高价 WAP 订阅页面解析与表单自动填充逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [On Google Play: Joker (Enjoy SMS), Facestealer, & Coper Malware Requesting Default SMS App - Zscaler](https://www.zscaler.com/tw/blogs/security-research/joker-facestealer-and-coper-banking-malwares-google-play-store)
  * [Joker Malware Abuses NotificationListenerService to Auto-Subscribe Premium WAP Services - Trend Micro](https://blog.trendmicro.com.tw/?p=67563)
