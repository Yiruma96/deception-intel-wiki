# [事件] Joker计费木马伪装壁纸与扫描应用首屏诱导开启通知使用权静默窃取订阅验证码案

* **攻击类型**：Android 计费欺诈（Toll Fraud / WAP Billing Fraud）与权限诱导滥用（伪装壁纸、相机滤镜、清理安全及桌面启动器类应用上架商店，分阶段动态加载载荷，诱导授予 `NotificationListenerService` 通知使用权与无障碍权限，后台强制切换蜂窝网络并自动订阅高额增值服务、拦截 OTP 验证码且静默清除扣费短信通知）
* **活跃时间与地区**：2017 年起持续活跃；2020 年初 Google Play 累计下架超 1,700 款感染应用；2021 年 3 月趋势科技披露新变种 SDK 化投毒；2022 年 Q1 计费欺诈类应用占 Google Play 潜在有害应用（PHA）安装量的 34.8%（仅次于间谍软件）；关联本地实样捕获于 2019–2021 年 · 全球多语种运营商用户（覆盖英语、德语、葡萄牙语、西班牙语、阿拉伯语、泰语及南非运营商如 MTN 等）
* **涉事软件与样本**：
  * **恶意家族**：`Joker`（又名 `Bread`；趋势科技检出名：`AndroidOS_JokerA.A`）
  * **涉事伪装应用与包名（趋势科技 2021 年 3 月披露）**：
    * `com.daynight.keyboard.wallpaper`（*Keyboard Wallpaper*，开发者 Bay Meng，下架前下载量 `100,000+`，SHA-256：`0e2accfa47b782b062cc324704c1f999796f5045d9753423cf7238fe4cabbfa8`）
    * `com.pip.editor.camera2021`（*PIP Photo Maker 2021*，开发者 Zexi Zheng，下架前下载量 `10,000+`，SHA-256：`22ef4b0deefc5ccad73f838ec6cc4f99b412e43439435cb9cdbb760bc5e5dcdd`）
    * `com.super.color.hairdryer`（*Sound Prank Hair Clipper, Fart, Crack Screen Prank*，开发者 Yank Lee，下架前下载量 `10,000+`，SHA-256：`d1c8dc86601d6d36674b906c6179ef6983975bec5f731ff236e9720903c10cca`）
    * `com.super.star.ringtones`（*Pop Ringtones*，下架前下载量 `5,000+`，SHA-256：`847f124576b9ef0b20c8135b85be31f084d117910b6ee84bedd4bd8cf1130586`）
    * `com.light.super.flashlight`（*Flashlight*，下载量 `10+`，SHA-256：`f5224a4e7333713528aa99ddc1a15855061c268c73611f533bb2d2b61664ba7a`）
    * `org.my.favorites.up.keypaper`（SHA-256：`459f6836cdfefdb2e1d32f3a2d739c27048797000b269d47ca9a6d9de2f664f2`）
    * `com.hit.camera.pip`（SHA-256：`018b705e8577f065ac6f0ede5a8a1622820b6aeac77d0284852ceaecf8d8460c`）
    * `com.ce1ab3.app.photo.editor`（SHA-256：`061bb1811f87f99eb480a34d074833e3d4564017304c12e60b20a4c5eb32d354`）
    * `cool.girly.wallpaper`（内置 `SubscribeSDK` 与调试用 `autopilot.js`，VirusTotal 测试样本，SHA-256：`3c560b87d30a5e57457d3838e759a8ed019a829f29843d9cc21a5e4ab356c9a0`）
    * `com.photo.modify.editor`（*Picture Editor*，SHA-256：`75b31d048b4939f66b20324a5c3527cdaa90d647cda460b7a6030c6fed903ccf`）
    * `com.better.camera.pip`（*PIP Camera - Photo Editor*，SHA-256：`1466011aebaa4cfdc9ca7db311cecb693e8122602a34d16cc1c2bc7ac21c7e68`）
    * `com.face.editor.photo`（*Photo Editor*，SHA-256：`07052c30ec1f2c91ea969beada78c4c871eb5f9b77f767892c72683a48afd567`）
    * `com.background.wallpaper.keyboard`（*Keyboard Wallpaper*，SHA-256：`8bd8885e5b71e5c442afbf3fd5598f39b2ff274812896487417ee3eabc15bd90`）
  * **微软 2022 年分析样本与 C2 基础设施**：
    * 初始 APK：`com.cful.mmsto.sthemes`（SHA-256：`2581aba12919ce6d9f89d86408d286a703c1e5037337d554259198c836a82d75`）
    * 二阶段解密 ELF 加载器：`PhoneNumberAlternateFormatsProto_355`（SHA-256：`904169162209a93ac3769ae29c9b16d793d5d5e52b5bf198e59c6812d7d9eb14`）
    * 三阶段解密 APK 下载器：`PhoneNumberAlternateFormatsProto_300`（SHA-256：`61130dfe436a77a65c04def94d3083ad3c6a18bf15bd59a320716a1f9b39d826`）
    * 四阶段计费欺诈 DEX：`xn30` / `nvi`（SHA-256：`4298952f8f254175410590e4ca2121959a0ba4fa90d61351e0ebb554e416500f`）
    * 载荷托管与订阅交互相关域名：`xn3o[.]oss-accelerate[.]aliyuncs[.]com`、`doi[.]mtndep[.]co[.]za/service/`、`web-zdm[.]secure-d[.]io/api/v1/activate`
  * **关联本地已落盘实样（4 份）**：
    * `Joker_81d784ee65a8.apk`（`com.building.castle.bster`，*Reward Clean* / *Solitaire* / *Promotion*，SHA-256：`81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114`，26,390,415 字节；本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker-ClickFraud_81d784ee65a8dc11.apk`）
    * `Joker_162ee177dea9.apk`（`com.anti.mysecurity`，*Antivirus Security* / `★★Antivirus Security★★`，SHA-256：`162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a`，11,785,112 字节；本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_162ee177dea9b943.apk`）
    * `Joker_8194f75cb34b.apk`（`com.kong.toouch.ass.iphoea`，*Assistive Touch Control Centre*，SHA-256：`8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb`，6,522,147 字节；本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_8194f75cb34b7428.apk`）
    * `Joker_861a4f41d668.apk`（`com.windowspl.launcherwith`，*Smart Computer Style Launcher*，SHA-256：`861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8`，10,248,357 字节；本地路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_861a4f41d6680f60.apk`）
  * **高危权限与服务组件**：`BIND_NOTIFICATION_LISTENER_SERVICE`（`NotificationListenerService`）、`BIND_ACCESSIBILITY_SERVICE`、`RECEIVE_SMS`、`READ_SMS`、`SEND_SMS`、`CHANGE_WIFI_STATE`、`ACCESS_WIFI_STATE`、`CHANGE_NETWORK_STATE`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`BIND_DEVICE_ADMIN`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借纯净工具壳上架商店并收集归因信息绕过审核

* **行为序列与强迫交互**：
  1. 攻击者常选取开源或常规功能的工具类、个性化类与娱乐类应用作为外壳（例如键盘壁纸、相框修图、恶搞音效、手电筒、桌面启动器、清理及杀毒工具），甚至先在 Google Play 发布完全无害的初始版本（如 `org.my.favorites.up.keypaper`）以积累装机量与信任度。
  2. 待安装规模达到目标后，攻击者通过版本更新逐步混入经过高度混淆的释放器（Dropper）与动态代码加载逻辑，同时依据 `install referrer` 等安装归因线索判断渠道来源，将恶意流程拆离主包体以规避商店静态上架审查。
  3. 在部分多面伪装样本中（如本地实样 `Reward Clean`，`com.building.castle.bster`），同一 APK 内还并行隐藏了 `Solitaire` 纸牌游戏入口与 `Promotion` 广告页等多个 `activity-alias`，配合清理/杀毒外壳降低用户与审核方的警觉。
* **真实诱骗原话 / 界面文案**：原文未披露商店描述之外的特定对话，应用商店页面主要以个性化壁纸主题、照片滤镜编辑及手机清理防护功能作为卖点吸引下载。

![阶段 1 实景（报告原图）：趋势科技披露的 Google Play 上架 Joker 变种伪装应用页面截图（包含 Keyboard Wallpaper、PIP Photo Maker 2021 与 Sound Prank Hair Clipper 等）](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8a0e9f4fdf_80f76060.png)

#### 阶段 2：沙箱检测、多阶段密文解密与运营商精准筛选

* **行为序列与强迫交互**：
  1. 应用启动并确认不在沙箱或研究环境中运行后，从 `assets/` 目录中提取伪装成正常资源的文件并逐级解密加载。例如趋势科技分析的样本从 `assets/settings.bin` 解密初始载荷，回传设备元数据并向 C2 索取密钥，再解密 `assets/cache.bin` 中的核心载荷（入口为 `com.unite.loader.LoaderExternalClass`）；或如微软剖析的多阶段样本 `com.cful.mmsto.sthemes`，利用 `BugleApplication` 入口读取 `assets/PhoneNumberAlternateFormatsProto_355` 经 AES-ECB 解密为原生 ELF 加载器并 `System.load` 加载，随后由原生层读出 `PhoneNumberAlternateFormatsProto_300` 异或解密出二阶段恶意 APK 并通过 `DexClassLoader` 调用 `com.AdsView.pulgn`，最终从阿里云 OSS 下载最终计费 DEX（`xn30` / `nvi`）。
  2. 计费前，木马会通过无需敏感权限的 `TelephonyManager.getSimOperator()` 或反射调用 `@SystemApi` 隐藏类 `android.os.SystemProperties.get(...)` 读取设备的移动国家码（MCC）与移动网络码（MNC）。
  3. 仅当受害者 SIM 卡归属目标国家或目标运营商列表时，恶意订阅流程才会被激活，否则保持静默以隐匿行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案（全部在应用初始化与后台解密阶段静默发生）。

![阶段 2 实景（报告原图）：趋势科技披露的 Joker 变种反编译释放器代码截图，展示经 AES+Base64 解密的字符串与混淆调用](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-8a0e9f4fdf_58bf1752.png)

#### 阶段 3：首屏条款铺垫与强迫跳转循环诱导开启通知使用权及高危权限

* **行为序列与强迫交互**：
  1. 在本地实拍的同家族真机动态运行样本中，恶意应用启动后先以「保护手机」「检测风险」的欢迎页与条款勾选框（*WelcomeActivity*）引导用户点击 `START`，紧接着连续索取通讯录（`Contacts`）与电话管理（`Phone`）等运行时权限。
  2. 进入主界面（如 `Antivirus Security` 的 `FindActivity` 提示 `At Risk / 2 issues detected`，或 `Reward Clean` 的 `FiActivity` 清理界面）后，应用立即弹出强迫交互警告框 `Warn`，以「请开启此必要权限」要求点击 `GO SET`，直接跳转至系统 **「通知使用权（Notification access）」** 设置页。
  3. 若用户在系统设置页未开启对应开关即按返回键退回应用，应用内的循环检测逻辑会在极短时间内再次弹出完全相同的 `Warn / Please open this necessary access. / GO SET` 阻断弹窗，形成拒权即死循环跳转，迫使用户开启 `NotificationListenerService` 通知监听权限。
  4. 在部分变种与扩展链中（如 `Reward Clean` 实样步 7–8，及加固样本 `8194f75c`、`861a4f41`），应用还会进一步诱导用户同意系统 VPN 连接请求（监测网络流量）、授予无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）或录屏（`MediaProjection`）权限。
* **真实诱骗原话 / 界面文案**：

> **【本地实样真机捕获 · 欢迎页条款铺垫与高危风险警告文案（`Antivirus Security` / `162ee177dea9`）】**
> * `"Antivirus Security / Protect your phone"`（“杀毒安全 / 保护您的手机”）
> * `"By clicking START, you agree to our Terms of Service and Privacy Policy. We may use some device information and applications usage behavior to provide a better service You could manage of delete such data at any time in Settings."`（“点击 START 即表示您同意我们的服务条款和隐私政策。我们可能会使用部分设备信息和应用使用行为以提供更好服务，您可随时在设置中管理或删除此类数据。”）
> * `"At Risk / 2 issues detected"`（“存在风险 / 检测到 2 个问题”）
>
> **【本地实样真机捕获 · 强迫开启通知使用权循环弹窗文案（`Reward Clean` `81d784ee65a8` & `Antivirus Security` `162ee177dea9`）】**
> * `"Warn — Please open this necessary access."`（“警告 — 请开启此必要权限。”）
> * 确认跳转按钮：`"GO SET"`（“去设置”）
>
> **【本地实样真机捕获 · 系统 VPN 网络监听确认弹窗（`Reward Clean` `81d784ee65a8`）】**
> * `"Connection request: Reward Clean wants to set up a VPN connection that allows it to monitor network traffic. Only accept if you trust the source."`（“连接请求：Reward Clean 想要建立可监控网络流量的 VPN 连接。仅在信任该来源时接受。”）

![阶段 3 实景 A（本机实拍）：本地 Joker 样本 Reward Clean（81d784ee65a8）真机运行流转截图，展示「Warn / Please open this necessary access. / GO SET」弹窗跳转系统 Notification access 页面、拒权后反复重弹循环及 VPN 连接请求框](../../../../assets/samples/android/81d784ee65a8_utg_storyboard.png)

![阶段 3 实景 B（本机实拍）：本地 Joker 样本 Antivirus Security（162ee177dea9）真机运行流转截图，展示启动页条款、风险提示、循环弹窗诱导跳转 Notification access 通知使用权全流程](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

#### 阶段 4：强制绑定蜂窝网络并利用隐藏 WebView 与注入 JS 自动订购付费服务

* **行为序列与强迫交互**：
  1. 由于 WAP 运营商计费必须通过移动蜂窝网络识别用户号码（MSISDN），若受害设备当前连接 Wi-Fi，木马会通过两种方式强迫切换至蜂窝通道：针对 Android 9.0（API 28）及以下版本直接调用 `WifiManager.setWifiEnabled(false)` 关闭 Wi-Fi；针对高版本系统则利用普通权限 `CHANGE_NETWORK_STATE` 调用 `ConnectivityManager.requestNetwork` 请求 `TRANSPORT_CELLULAR` 通道，并在 `NetworkCallback` 中通过 `bindProcessToNetwork` 将当前进程网络流量强制绑定至移动数据，使用户在 Wi-Fi 连接状态下仍不知情地经蜂窝网访问计费页面。
  2. 当收到 C2 下发的指令或 Firebase 云消息（`onMessageReceived`）触发 `doOffer` 方法后，木马创建隐藏或自定义 `WebView` 加载数百个多语言高额付费订阅落地页（如内置测试脚本 `autopilot.js` 中包含的目标 URL 列表）。
  3. 监听 `WebViewClient.onPageFinished` 回调后，木马注入 JavaScript 自动化脚本，遍历 DOM 中的 `input` 等交互元素，匹配 `confirm`、`click`、`continue` 等关键字模拟点击与表单提交（通过 Cookie 标记已访问页面防止重复订阅），依次完成选择运营商、填入手机号、点击获取 OTP 按钮，甚至调用 C2 提供的解题服务（solver-type service）绕过 Google 验证码（CAPTCHA）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗诱骗话术（订阅网页全程在后台或隐藏 `WebView` 中由 JavaScript 自动操作完成，目标订阅页按钮如 `"JOIN NOW"` 均由木马静默代点）。

#### 阶段 5：借 `NotificationListenerService` 窃取 OTP 验证码并静默清除扣费短信通知

* **行为序列与强迫交互**：
  1. 运营商或服务商下发一次性确认码（OTP）短信后，已获通知使用权（或配合 `RECEIVE_SMS` 广播、`ContentObserver` 监听 `content://sms`、以及针对 USSD 协议的无障碍服务）的木马通过 `NotificationListenerService.onNotificationPosted` 实时读取状态栏短信通知内容并解析提取 OTP 验证码。
  2. 木马将提取出的 OTP 验证码自动填入订阅网页输入框并触发确认订阅按钮，完成高额包月增值服务的扣费订购。
  3. 为防止受害者察觉扣费与退订指引短信，木马紧接着滥用 `NotificationListenerService` 自 API 18 起授予的跨应用通知管理权限，调用 `cancelAllNotifications()`、`cancelNotification(String key)` 或 `cancelNotifications(String[] keys)` 静默销毁默认短信应用弹出的扣费确认通知，使受害者在收到话费账单前完全蒙在鼓里。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 3 实景（报告原图）：微软披露的运营商 WAP 免密增值计费与 OTP/短信确认完整交互流程](../../../../assets/report_screenshots/p1_perm/www-microsoft-com-aeb238e22b_cec71e8b.png)

### 真实样本静态逆向与代码对抗特征

* **关键载荷入口与核心方法（趋势科技披露 `com.unite.loader.LoaderExternalClass`）**：
  * `init`：收集设备元数据、向 C2 请求配置并根据条件触发最终载荷解密；
  * `loadUrl` / `doOffer`：创建自定义 `WebView` 加载订阅页并注入 C2 下发（或调试文件 `autopilot.js` 中）的自动点击 JS；
  * `onNotificationPosted`：在短信通知到达时提取状态栏通知中的 OTP 验证码；
  * `onMessageReceived`：响应 Firebase 推送消息并触发 `doOffer`；
  * `onActivityCreated` / `onActivityResumed` / `onActivityDestroyed`：跟踪 `WebView` 所属 `Activity` 生命周期。
* **多阶段加密与原生动态加载链（微软分析样本 `com.cful.mmsto.sthemes`，SHA-256：`2581aba1...2d75`）**：
  * **Stage 1**：入口类 `com.android.messaging.BugleApplication` 遍历 `assets/` 中后缀为 `355` 的文件（`PhoneNumberAlternateFormatsProto_355`），以字符串 `"xh7FEC2clYuoNQ$ToT99ue0BINhw^Bzy"` 的 SHA-1 摘要前 16 字节构造 `SecretKeySpec`，通过 AES-ECB 解密出原生 ELF 文件并写入缓存目录，调用 `System.load` 加载。
  * **Stage 2**：原生 SO 通过 `AAssetManager_fromJava` 读取 `assets/PhoneNumberAlternateFormatsProto_300` 写入 `/data/data/<package_name>/b`，使用同一密钥按字节异或解密生成 `l`，再由 `DexClassLoader` 加载并调用 `com.AdsView.pulgn`。
  * **Stage 3**：`com.AdsView.pulgn` 启动线程访问 `xn3o[.]oss-accelerate[.]aliyuncs[.]com` 下载名为 `xn30` 的 JAR 文件保存至缓存 `nvi`，调用 `startSdk` 执行最终计费欺诈逻辑。
* **权限与系统 API 对抗指纹（微软披露通用静态/动态指标）**：
  * **Manifest 声明权限**：`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CHANGE_WIFI_STATE`、`ACCESS_WIFI_STATE`、`CHANGE_NETWORK_STATE`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`BIND_ACCESSIBILITY_SERVICE`。
  * **关键 API 调用链**：`TelephonyManager.getSimOperator()`、`SystemProperties.get(...)`、`WifiManager.setWifiEnabled()`、`ConnectivityManager.requestNetwork()`、`ConnectivityManager.bindProcessToNetwork()`、`WebView.addJavascriptInterface()`、`evaluateJavascript()`、`SmsManager.sendTextMessage()`、`NotificationListenerService.onNotificationPosted()`、`cancelAllNotifications()` / `cancelNotification()`。
* **关联本地已落盘 APK 实样静态核验明细**：
  * **未加壳完整可读样本**：
    * `com.building.castle.bster`（`81d784ee...5114`，2 个 DEX 共 13,045,840 字节，无商业壳）：Manifest 声明 29 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`，内嵌 HTML/JS 资产 1 份，且并行声明 `GameLauncher`（`Solitaire`）与 `StarActivity`（`Promotion`）等多别名伪装入口。
    * `com.anti.mysecurity`（`162ee177...1b3a`，4 个 DEX 共 15,338,724 字节，无商业壳）：Manifest 声明 35 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`，并在实机 UTG 中实证与 `Reward Clean` 同款的 `Warn / GO SET` 通知使用权强迫跳转循环。
  * **商业加固壳掩护样本**：
    * `com.kong.toouch.ass.iphoea`（`8194f75c...f0fb`）与 `com.windowspl.launcherwith`（`861a4f41...f5e8`）均采用爱加密商业壳（命中 `libexecmain` 入口及 `assets/ijm_lib/{armeabi,arm64-v8a,x86,x86_64}/libexec.so`），同时在 Manifest 中组合声明 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`MediaProjection`（及 `BIND_DEVICE_ADMIN` 或通知监听权限），隐藏真实交互与跳转逻辑以规避静态分析。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [No Laughing Matter: Joker's Latest Ploy | Trend Micro](https://www.trendmicro.com/en_us/research/21/c/no-laughing-matter-joker-latest-ploy.html)
  * [Toll fraud malware: How an Android application can drain your wallet - Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2022/06/30/toll-fraud-malware-how-an-android-application-can-drain-your-wallet)
* **真实下载样本**：
  * `Joker` / *Reward Clean* 实样：SHA-256 `81d784ee65a8dc113683cd7cc271a36da275a500621cefa187095951af3a5114`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker-ClickFraud_81d784ee65a8dc11.apk`）
  * `Joker` / *Antivirus Security* 实样：SHA-256 `162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_162ee177dea9b943.apk`）
  * `Joker` / *Assistive Touch Control Centre* 实样：SHA-256 `8194f75cb34b742837b35c5693f5f2b95f518e34b2e0bd95c63075dd3cc8f0fb`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_8194f75cb34b7428.apk`）
  * `Joker` / *Smart Computer Style Launcher* 实样：SHA-256 `861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_861a4f41d6680f60.apk`）
