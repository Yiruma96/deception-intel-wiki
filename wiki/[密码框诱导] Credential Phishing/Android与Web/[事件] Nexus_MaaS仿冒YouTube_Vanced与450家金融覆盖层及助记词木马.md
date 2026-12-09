# [事件] Nexus MaaS 仿冒 YouTube Vanced 与 450 家金融覆盖层及助记词木马

* **攻击类型**：移动银行木马（Malware-as-a-Service, MaaS）/ 密码框覆盖层诱导（WebView Overlay Phishing）+ 无障碍服务滥用（Accessibility Abuse）+ 加密货币助记词与 2FA 窃取
* **活跃时间与地区**：2022 年 6 月（Cleafy 遥测首次发现感染）至 2023 年 1 月 27 日（黑客论坛公开 MaaS 招租），2023–2024 年持续在野活跃（本地加壳样本 `376d13af` 捕获于 2023-03-21 16:43:40） · 面向美国、土耳其、西班牙、意大利、荷兰等全球多国（严格排除阿塞拜疆 `AZ`、亚美尼亚 `AM`、白俄罗斯 `BY`、哈萨克斯坦 `KZ`、吉尔吉斯斯坦 `KG`、摩尔多瓦 `MD`、俄罗斯 `RU`、塔吉克斯坦 `TJ`、乌兹别克斯坦 `UZ`、乌克兰 `UA`、印度尼西亚 `ID` 共 11 个国家/地区） · 公开披露指标：MaaS 租金 **3,000 美元/月**，支持 **Android 5–13**，内置 **450 家**金融及加密货币应用覆盖层注入清单（Cyble 样本实测表列举其中 40 款银行与支付 App 包名），Cleafy 观测到的 Nexus C2 面板展示单节点在控设备达 **331 台**（新增 `+148` Bots、`+105` Logs），全球已感染数百台设备
* **涉事软件与样本**：
  * **恶意家族与同源谱系**：`Nexus`（衍生自 `SOVA` 银行木马泄露源码分支，与 `POISON` 存在代码关联，C2 登录页含 `Jojo no Kimyou na Bouken: Eyes of Heaven` 特征字符串，最新公开构建版本 `7.20`）
  * **伪装应用与实样信息**：
    * `Youtube Vanced`（包名 `com.toss.soda`，SHA-256 `3dcd8e0cf7403ede8d56df9d53df26266176c3c9255a5979da08f5e8bb60ee3f`，SHA-1 `1c99c658e30c672927dccbd8628107abf36d990d`，MD5 `d87e04db4f4a36df263ecbfe8a8605bd`）
    * `Chrome` 仿冒加壳实样（包名 `com.help.marine`，`minSdk=24, targetSdk=32`，签名证书 `CN=Android Debug, OU=Android, O=Unknown, C=US` / SHA-256 `FA:C6:17:45:DC:09:03:78...`，SHA-256 `376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4`；本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Nexus_376d13affcbf_376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Nexus_376d13affcbfc5d5.apk`）
    * Cleafy 披露关联样本 MD5：`d4c6871dbd078685cb138a499113d280`
  * **钓鱼域名与诱饵外链**：`youtubeadvanced[.]net`、`youtubevanvedadw[.]net`；样本 `376d13af` 内嵌二级下载诱饵 `hxxps://www[.]gbwhatsapp[.]download/app/android/apk/GBWhatsApp.apk` 与 `hxxps://www[.]gbwhatsapp[.]download/gbwhatsapp.html`
  * **C2 基础设施**：`hxxp://5.161.97[.]57:5000`、`193.42.32[.]87`、`193.42.32[.]84`（Web 管理后台常见暴露于 80 或 5000 端口）
  * **高危权限（共申请 50 项，至少滥用 14 项高危权限）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`DISABLE_KEYGUARD`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`WRITE_CONTACTS`、`READ_PHONE_STATE`、`GET_ACCOUNTS`、`GET_TASKS`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`QUERY_ALL_PACKAGES`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地下 MaaS 定制打包与仿冒钓鱼站引流

* **行为序列与强迫交互**：
  1. 2023 年 1 月 27 日，Nexus 开发者在俄罗斯地下黑客论坛以 **3,000 美元/月**的价格正式推出 MaaS 订阅服务，并附带禁止在俄罗斯及独联体国家实施攻击的“行为准则”。租户通过 Web 控制台的 `Builder` 模块自定义 C2 地址、应用名称与图标，生成定制化木马 APK（以 `key` 参数区分不同租户定制分支）。
  2. 攻击者搭建高仿第三方去广告视频工具官网（`youtubeadvanced[.]net`、`youtubevanvedadw[.]net`）诱导用户下载安装伪装为 `Youtube Vanced`（`com.toss.soda`）的恶意 APK；另在野变体中则伪装为 `Chrome`（`com.help.marine`）或借热门改装社交应用诱饵链接（`gbwhatsapp[.]download`）诱导侧载。
* **真实诱骗原话 / 界面文案**：

> **【地下论坛 MaaS 招租广告原话（面向犯罪租户）】**
> * `"Nexus Android Banking Botnet (BETA)"`（Nexus 安卓银行僵尸网络（测试版））
> * `"Simple design, convenient use. Functionality in line with the nature of botnets. Android Versions: 5, 6, 7, 8, 9, 10, 11, 12, 13"`（设计简洁，使用方便。功能契合僵尸网络特性。支持 Android 版本：5、6、7、8、9、10、11、12、13）
> * `"The codes are completely original. It has nothing to do with other botnets on the market. We attach great importance to the comfort and simplicity of using the panel."`（代码完全原创，与市面上其他僵尸网络毫无关系。我们高度重视面板使用的舒适性与简洁性。）

*(注：Cleafy 与 Cyble 报告均未摘录 `youtubeadvanced[.]net` 等面向普通受害者的钓鱼下载落地页逐字文案。)*

![阶段 1 实景（报告原图）：Nexus 在地下黑客论坛发布的 MaaS 招租帖及后台在控设备面板截图](../../assets/report_screenshots/p2_cred/www-cleafy-com-817114dbed_4cf09fbc.png)

#### 阶段 2：侧载冷启动地域避让与离线网页诱导开启无障碍服务

* **行为序列与强迫交互**：
  1. 受害者侧载并首次启动恶意 APK 后，程序首先执行与 SOVA 同源的 `preloadCheck()` 地理与环境自检：读取设备国家代码，若命中 `AZ、AM、BY、KZ、KG、MD、RU、TJ、UZ、UA、ID` 任一国家则直接终止 Activity 退出；同时检测设备是否安装了俄罗斯储蓄银行（`Sberbank`）官方客户端以过滤目标。
  2. 通过环境检查后，加壳样本进入脱壳释放流程：Cyble 剖析的样本从 `assets` 解包释放 `IWGFPqP.json` 至应用私有目录并加载核心载荷；本地实样 `376d13af` 则由 `com.tapston.burgerking.ui.LauncherActivity` 启动外层 Stub，通过 `dynamic_dex_loader` 解密恶意 DEX，同时先以 `keyguard_pin_check` 探测设备锁屏保护状态。
  3. 应用随即向用户一次性申请多达 50 项权限，并加载包内明文离线 HTML 页面（`assets/chrome.html`、`assets/unique.html`）与 4 语种（英/波/法/土）提示横幅，假称“Chrome 浏览器已更新成功，必须点击 Continue 并开启 Chrome 服务”，甚至以交互式教学页（`View training`）一步步指示用户进入系统“无障碍设置”打开开关。
  4. 若受害者在系统弹窗或无障碍设置中点击拒绝并返回，本地实机测试显示应用会将其持续困在同一伪装 Chrome 更新诱导页（`TRAPPED_ON_LURE_SCREEN`），不断重复催促授权。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Chrome 更新引导页（`376d13af` 样本 `assets/chrome.html`）】**
> * `"Welcome to Chrome"`（欢迎使用 Chrome）
> * `"Browser updated successfully"`（浏览器更新成功）
> * `"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“继续”按钮，然后启用 Chrome 服务。）
> * `"1 Open settings / 2 Select Accessibility / 3 Slide the switch to enable / 4 CONTINUE"`（1 打开设置 / 2 选择无障碍 / 3 滑动开关以启用 / 4 继续）
>
> **【模板化系统路径教学页（`376d13af` 样本 `assets/unique.html`）】**
> * `"Get Accessibility"`（获取无障碍权限）
> * `"To work correctly, your application requires Accessibility rights. See how to make them."`（为正常运行，您的应用需要无障碍权限。查看开启方法。）
> * `"View training"` / `"Installed services AC_NAME_HERE Turned off"`（查看教程 / 已安装的服务 `AC_NAME_HERE` 已关闭）
>
> **【伪装系统诊断的无障碍服务说明（`376d13af` 样本 `res/xml/accessibilityservice.xml`）及多语种催权横幅（`strings.xml`）】**
> * `"Service allows Accessibility for Android to scan your device for accessibility issues."`（该服务允许 Android 无障碍功能扫描您的设备以排查无障碍问题。）
> * `"Update app accesses"` / `"Enable access for \"Chrome \""` / `"Accessibility service must be enabled to protect your data!"` / `"Checking system"` / `"Allow pop-ups"`（更新应用访问权限 / 为“Chrome ”启用访问权限 / 必须启用无障碍服务以保护您的数据！ / 正在检查系统 / 允许弹出窗口）

![阶段 2 实景（本机实拍）：Nexus 样本 376d13af 伪装 Chrome 更新成功页与「Update app accesses」通知横幅单帧画面](../../assets/samples/android/376d13affcbf_raw_frame.png)

![阶段 2 实景（本机实拍）：Nexus 样本 376d13af 诱导开启无障碍服务及拒权后困守诱骗页 8 步实测流转图](../../assets/samples/android/376d13affcbf_utg_storyboard.png)

#### 阶段 3：无障碍自授高危权限、450 家金融覆盖层注入与助记词窃取

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，Nexus 立即借助 `canPerformGestures=true` 自动点击确认其余高危权限弹窗，通过 `getperm` 激活 `MyAdminReceiver` 设备管理器权限（含 `force-lock`、`set-global-proxy`、`encrypted-storage`，用于防卸载与锁屏控制），并启动 `NotificationService` 监听系统通知栏与银行推送。
  2. 后台 `PingTasks` 服务连接 C2（如 `hxxp://5.161.97[.]57:5000`）并回传已安装应用列表与无障碍键盘日志；同时异步轮询 `http(s)://C2_domain/lastversion?access=XXXXX&key=XXXXXXXX` 接口实现静默热更新（当前构建版本 `7.20`）。
  3. C2 将设备已安装应用与后台 `Injects` 列表（包含 450 款银行与加密货币 App，Cyble 样本分析具体记录了土耳其、西班牙、意大利等 40 款目标银行及 `com.paypal.android.p2pmobile`）进行比对，命中后下发 `enableinject` 与 `openinject` 指令及目标包名，木马从 C2 下载对应 HTML 钓鱼页面。
  4. 当受害者点开目标银行、支付或社交应用时，Nexus 监测前台包名并在 WebView 中瞬时弹出高仿全屏登录覆盖层，诱导受害者输入账户密码或银行卡信息。
  5. 针对加密货币资产与二次认证，木马同步响应 `get2fa`、`start2faactivator`、`gettrustwallet`、`getexodus` 与 `scancookie` 指令：利用无障碍节点读取直接抓取 **Google Authenticator** 动态 2FA 验证码、窃取 **Trust Wallet** 与 **Exodus** 钱包助记词（Seed Phrase）及账户余额，并读取特定网站 Cookie。
* **真实诱骗原话 / 界面文案**：

> **【本地实样 OTP 规则关键词（`376d13af` 样本 `assets/npci/npci_otp_rules.json`）】**
> * `"OTP"` / `"one time password"` / `"Your Transaction Password"`（一次性密码 / 您的交易密码）

*(注：Cleafy 与 Cyble 报告未披露 C2 远端下发的 450 家金融覆盖层 HTML 模板内的具体前端文案，仅证实其为针对目标金融 App 定制的高仿 WebView 登录钓鱼页。)*

#### 阶段 4：短信/通话劫持、隐匿消除痕迹与资产盗刷收割

* **行为序列与强迫交互**：
  1. 在套取网银账密、Cookie、钱包助记词与 Google Authenticator 验证码后，攻击者向受损终端下发 `getsms`、`starthidesms`、`clearsmslist`、`starthidenpush`、`startmute` 指令：静默拦截银行发来的交易短信 OTP，并将手机静音、隐藏推送通知、直接删除已收短信以阻断受害者感知。
  2. 若交易触发外呼核验或需要转移权限，攻击者可通过 `forwardcall` / `call` 劫持呼叫转移或发起外呼，并通过 `sendpush` 推送诱导通知、`runapp` 强制拉起指定应用，或利用 `startlock` / `DISABLE_KEYGUARD` 操控锁屏状态配合异地登录盗刷。
  3. 攻击者最终使用完整账户凭据、实时截获的 2FA/OTP 动态码与窃取的加密钱包助记词，洗劫受害者银行账户与链上资产。部分样本中还残留源自 SOVA v5 的未启用 AES 文件加密（勒索）模块与带 `"plz report this accident"` 调试字符串的 `[ botId : Log Message]` 日志回传机制（Cleafy 分析指出其主要用于掩盖盗刷痕迹或处于早期开发阶段）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **同源演化与加壳对抗（`376d13af` vs `SOVA 724a5617`）**：
  * 本地加壳实样 `376d13af` 与 SOVA 脱壳参照样本 `724a5617` 共享同一包名（`com.help.marine`）、仿冒汉堡王组件骨架（`com.tapston.burgerking.ui.LauncherActivity`、`com.tapston.burgerking.service.AppAccessibilityService`、`MyAdminReceiver`、`NotificationService`）、双离线 HTML（`assets/chrome.html`、`assets/unique.html`）与 `assets/npci/npci_otp_rules.json` 规则。
  * 与未加壳版本相比，`376d13af` 使用公开默认调试证书 **`CN=Android Debug, OU=Android, O=Unknown, C=US`** 签名，并包裹 `dynamic_dex_loader` 加壳层，将静态可识别的 DEX 敏感 API 从 15 项压缩至仅 2 项（`dynamic_dex_loader`、`keyguard_pin_check`）；但其 WebView 离线 HTML 引导页、`res/xml/accessibilityservice.xml`、`res/xml/admin.xml`（含 `force-lock`、`set-global-proxy`、`encrypted-storage`）及 4 语种 `strings.xml` 仍保持 100% 明文可读。
* **C2 指令集与更新/地域校验机制**：
  * **地域校验与排俄机制**：启动调用 `preloadCheck()` 校验国家代码（排除 `AZ, AM, BY, KZ, KG, MD, RU, TJ, UZ, UA, ID`）及 `Sberbank` 安装状态。
  * **C2 核心控制指令**：`get2fa`、`start2faactivator`、`stop2faactivator`、`gettrustwallet`、`getexodus`、`enableinject`、`openinject`、`disableinject`、`scaninject`、`stopscan`、`scancookie`、`stopcookie`、`getsms`、`clearsmslist`、`starthidesms`、`stophidesms`、`starthidenpush`、`stophidenpush`、`startkeylogs`、`stopkeylogs`、`startlock`、`stoplock`、`getperm`、`forwardcall`、`call`、`sendsms`、`contactssender`、`getcontacts`、`getapps`、`openurl`、`runapp`、`sendpush`、`startmute`、`stopmute`、`delbot`。
  * **目标金融应用代表包名（Cyble 披露清单节选）**：`com.ziraat.ziraatmobil`、`com.ykb.android`、`com.vakifbank.mobile`、`com.tmobtech.halkbank`、`com.pozitron.iscep`、`com.garanti.cepsubesi`、`com.akbank.android.apps.akbank_direkt`、`com.bbva.bbvacontigo`、`es.bancosantander.apps`、`es.lacaixa.mobile.android.newwapicon`、`com.paypal.android.p2pmobile` 等。
  * **C2 版本轮询端点**：`http(s)://C2_domain/lastversion?access=XXXXX&key=XXXXXXXX`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cleafy Labs: Nexus — A New Android Botnet Derived from SOVA](https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet)
  * [Cyble: Nexus — The Latest Android Banking Trojan with SOVA Connections](https://cyble.com/blog/nexus-the-latest-android-banking-trojan-with-sova-connections)
* **真实下载样本**：
  * SHA-256：`376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4`（`com.help.marine` / 伪装 `Chrome`）
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Nexus_376d13affcbf_376d13affcbfc5d5358d39aba16b814f711f2e81632059a4bce5af060e038ea4.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Nexus_376d13affcbfc5d5.apk`
