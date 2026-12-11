# [事件] Sova v5 防卸载、Cookie 窃取与勒索加密 Android 银行木马

* **攻击类型**：密码框诱导（Android 无障碍服务滥用、目标网银/钱包切前台 WebView 登录覆盖层劫持、会话 Cookie 与 Google Authenticator 2FA 窃取、防卸载自保与移动端 AES 文件勒索加密；及源码泄漏衍生家族 Nexus / POISON）
* **活跃时间与地区**：2021 年中—2024 年（SOVA 家族最早发现于 2021 年中，v4/v5 于 2022—2024 年全球活跃；其源码泄漏后衍生的 Nexus 僵尸网络最早活动溯源至 2022 年 6 月/8 月，2023 年 1 月 27 日在地下黑客论坛以 **\$3,000/月** MaaS 模式正式推广并支持至 Android 13） · 美国、欧洲（西班牙、意大利等）、土耳其、菲律宾等全球范围
  * **目标覆盖规模**：累计针对全球 **200+ 至 450 家**银行、支付及加密货币应用（Nexus Web 控制面板内置 **450 个**金融应用注入目标，Cyble 实测单样本明确针对 **40 家**主流银行与钱包；已确认感染全球数百台设备）。
  * **地域围栏策略**：部分 SOVA v4 样本已移除独联体排除列表面向全球无差别投放；衍生家族 Nexus 则在地下论坛“行动准则”及源码 `preloadCheck()` 中禁止攻击俄罗斯、独联体国家及印度尼西亚（`AZ, AM, BY, KZ, KG, MD, RU, TJ, UZ, UA, ID`），并检测设备是否安装俄罗斯最大银行 `Sberbank` 应用以主动避让。
* **涉事软件与样本**：
  * **威胁家族与衍生变体**：**SOVA**（v4 / v5，作者化名 `"sovenok"` / `"sanovek"`）及其源码泄漏衍生家族 **Nexus**、**POISON**。
  * **代表性线上报告样本与基础设施**：
    * SOVA 伪装应用：`Chrome`、`Amazon`、NFT 工具、`Flash Player`（包名 `com.adobe.flashplayer`，SHA-256 `8a6889610a18296e812fabd0a4ceb8b75caadc5cec1b39e8173c3e0093fd3a57`；Cleafy 披露 v5 样本 MD5 `74b8956dc35fd8a5eb2f7a5d313e60ca`）；
    * Nexus 伪装 `Youtube Vanced`（包名 `com.toss.soda`，SHA-256 `3dcd8e0cf7403ede8d56df9d53df26266176c3c9255a5979da08f5e8bb60ee3f`、SHA-1 `1c99c658e30c672927dccbd8628107abf36d990d`、MD5 `d87e04db4f4a36df263ecbfe8a8605bd` 与 `d4c6871dbd078685cb138a499113d280`）；钓鱼下载域名 `youtubeadvanced[.]net`、`youtubevanvedadw[.]net`；C2 地址 `hxxp://5.161.97[.]57:5000`、`193.42.32[.]87`、`193.42.32[.]84`。
  * **关联本地实测 Sova APK 样本（全部经磁盘字节核验落盘）**：
    1. 仿 `Chrome`（包名 `com.gdwicoopc.mlwmelkys`，SDK 31，18 项权限，泄露 AOSP 测试公钥签名，`2,439,146` 字节，含 `wipeData` 与 `DexClassLoader`）：SHA-256 `b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52`；本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_b01b74aaf249_b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_b01b74aaf249d074.apk`。
    2. 仿 `Chrome`（包名 `com.bean.cousin` / 内部命名空间 `com.devapprove.a.ru.news`，SDK 32，泄露 AOSP 测试公钥签名，`4,146,369` 字节，内嵌 7 份 HTML/JS 资产）：SHA-256 `7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502`；本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_7c805f51ee3b2994.apk`。
    3. 冒用土耳其快递品牌 `Aras Kargo`（包名 `com.armed.little` / 内部组件 `com.tapston.burgerking.*`，`5,171,410` 字节，assets 含 `2.29 MB` 加密载荷 `QM.json` 与 `509 KB` `chrome.html`）：SHA-256 `6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4`；本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_6f7e57ed7239905f.apk`。
    4. 仿 `Chrome` 分机型三步教学变体（包名 `com.crop.horse` / 内部组件 `by.onliner.catalog.*`，`4,962,211` 字节，assets 含 `2.3 MB` 高熵载荷 `imbb.json` 与多语言 `chrome.html`）：SHA-256 `bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa`；本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_bbaf483c2b6f67f2.apk`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门应用/物流品牌仿冒与钓鱼页诱导侧载

* **行为序列与强迫交互**：
  1. **热门工具与地域品牌伪装**：攻击者将木马 APK 伪装成全球高频应用或当地知名服务以降低受害者戒心——线上活跃版本常见冒充 `Chrome`、`Amazon`、NFT 工具及 `Flash Player`（`com.adobe.flashplayer`）；Nexus 分支则搭建高仿 `Youtube Vanced` 钓鱼站（`youtubeadvanced[.]net`、`youtubevanvedadw[.]net`）诱导下载 `com.toss.soda`；本地实测在野 Sova 样本中亦广泛冒用 `Chrome` 与土耳其头部快递品牌 `Aras Kargo`。
  2. **地理围栏与自检过滤（`preloadCheck()`）**：APK 首次安装启动后先执行地区与目标环境筛选，部分 SOVA v4 变体已撤除独联体白名单直接面向全球投放，而 Nexus 变体则在 `preloadCheck()` 中比对国家代码与 `Sberbank` 安装状态，符合攻击地区后才解压核心加密载荷（如 Sova 实样加载 `assets/imbb.json` / `assets/QM.json`，Nexus 解包 `assets/IWGFPqP.json`）。
* **真实诱骗原话 / 界面文案**：

> **【仿冒品牌桌面应用名与商店/下载页伪装】**
> * 冒用应用名：`"Chrome"`、`"Amazon"`、`"Flash Player"`、`"Youtube Vanced"`、`"Aras Kargo"`

#### 阶段 2：冷启动空壳解密、分步教学诱开无障碍与防卸载自保

* **行为序列与强迫交互**：
  1. **透明无痕迹入口与二阶段载荷加载**：本地实测 Sova 样本的入口 `LauncherActivity` 普遍配置 `Theme.Translucent.NoTitleBar.Fullscreen`、`excludeFromRecents` 与 `noHistory`，使应用既不在最近任务留存卡片，也不展现任何正常业务功能；后台通过 `DexClassLoader` 动态解密加载加密二阶段 DEX 载荷接管引导流转。
  2. **假系统自检 + 假更新三步教学强迫跳设置**：
     * **假系统自检与恐吓弹窗**：部分样本（如 `6f7e57ed`）先弹出 `"Checking system"` / `"Checking"` 伪造自检进度框，紧接着弹出不可取消的原生引导框或全屏本地 WebView（`assets/chrome.html`），以 `"Welcome to Chrome"`（或 `"Welcome to Aras Kargo"`）与 `"Browser updated successfully"` 为幌子，声称必须完成授权才能继续使用或“保护数据”；
     * **按手机厂商定制三步教学 + 死循环锁死**：`chrome.html` 依据设备型号（如 OPPO、小米分支自动改写为 `Go to Installed apps` / `Go to Additional Settings` / `Go to Accessibility features`）展示编号 1–3 分步教学，底部仅提供单一正向按钮 `"CONTINUE"`（点击触发 `Android.finishInject()`）而无任何取消或跳过按钮；状态栏同步常驻高优通知 `"Update app accesses / Enable access for \"Chrome\""`（或 `"Aras Kargo"`）。真机 UTG 实测表明，若用户拒绝授权并返回，应用随即重新将用户锁死在引导界面（`TRAPPED_ON_LURE_SCREEN`），无法正常退出。
     * **叠加悬浮遮罩与伪 MIUI 索权**：部分变体通过 `OverlayService` 在系统设置页之上叠加全屏黑底遮罩 `"Android is starting ..."` 或指引浮层，并前置弹出伪装系统弹窗 `"Allow pop-ups"` 诱导授予 `SYSTEM_ALERT_WINDOW`。
  3. **盗用开源工具合规文案洗白系统无障碍描述**：在系统无障碍服务列表项中，Sova 将 `android:label` 直接设为与冒用品牌同名的 `Chrome` 或 `Aras Kargo`，同时直接抄袭微软开源无障碍测试工具 `Accessibility Insights` 的合规描述 `"Service allows Accessibility for Android to scan your device for accessibility issues."` 充当 `android:description`，刻意隐瞒 `canRetrieveWindowContent`、`canPerformGestures` 与 `typeAllMask` 的全屏窃密能力。
  4. **自动自授全权与“防卸载保护”锁死**：一旦受害者在系统无障碍列表滑动开关启用服务，木马立即借助无障碍自动点击确认其余高敏权限（SMS 拦截、通讯录、悬浮窗、`REQUEST_INSTALL_PACKAGES` 等）、激活设备管理器并隐藏桌面图标；同时开启 SOVA v4/v5 标志性的**防卸载保护（Anti-Uninstallation）**——每当受害者试图进入系统“设置 → 应用信息”卸载或停用木马时，无障碍服务瞬间截获界面动作并强制退回手机主屏幕，同时弹出“该应用受保护”伪造提示阻断清除。
* **真实诱骗原话 / 界面文案**：

> **【本地实测 Sova 样本诱导文案与仿冒系统框原文】**
> * 伪造系统检查进度框（`6f7e57ed`）：`"Checking system"` / `"Checking"`（“正在检查系统” / “检查中”）
> * 假更新本地 WebView 页（`bbaf483c` / `6f7e57ed`）：`"Welcome to Chrome"`（或 `"Welcome to Aras Kargo"`）、`"Browser updated successfully"`（“浏览器已更新成功”）、`"To use this application, click the \"Continue\" button and then enable Chrome services."`（“要使用本应用，请点击‘继续’按钮，然后启用 Chrome 服务。”）
> * 分步教学清单与按厂商改写路径：`"1. Open settings"` → `"2. Select Accessibility"` → `"3. Slide the switch to enable"`（OPPO/小米机型分支改写为 `"Go to Installed apps"` / `"Go to Downloaded apps"` / `"Go to Accessibility features"` / `"Find and enable <pkgname>"`）
> * 通知横幅与数据保护恐吓弹窗：`"Update app accesses"` / `"Enable access for \"Chrome\""`（或 `"Aras Kargo"`）、`"Accessibility service must be enabled to protect your data!"`（“必须启用无障碍服务才能保护您的数据！”）
> * 伪 MIUI 悬浮窗弹窗与系统遮罩：`"Allow pop-ups"`（“允许弹出窗口”）、`"Android is starting ..."`（“Android 正在启动……”）
> * 盗用微软开源工具 `Accessibility Insights` 洗白无障碍描述：`"Service allows Accessibility for Android to scan your device for accessibility issues."`（“该服务允许 Android 无障碍功能扫描您设备上的无障碍问题。”）

![阶段 2 实景（本机实拍）：Sova 仿 Chrome 实样（7c805f51）入口白色三步指引弹窗叠压无障碍页及常驻通知实测截图](../../../../assets/samples/android/7c805f51ee3b_utg_storyboard.png)

![阶段 2 实景（本机实拍）：Sova 冒用 Aras Kargo 实样（6f7e57ed）假浏览器更新成功欢迎页、三步无障碍教学与通知横幅实采单帧](../../../../assets/samples/android/6f7e57ed7239_raw_frame.png)

![阶段 2 实景（本机实拍）：Sova 仿 Chrome 分机型教学实样（bbaf483c）含三步引导、盗用扫描无障碍问题系统详情页及拒权锁死回跳 UTG 流转](../../../../assets/samples/android/bbaf483c2b6f_utg_storyboard.png)

![阶段 2 实景（本机实拍）：Android 系统无障碍完全控制授权弹窗（Allow full control of your device?）标准授权流转参照](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标金融/加密应用切前台监测与高仿 WebView 登录覆盖层注入

* **行为序列与强迫交互**：
  1. **已安装金融清单上报与注入包动态拉取**：木马通过 `QUERY_ALL_PACKAGES` 扫描受害手机已安装应用并上报 C2（如 `hxxp://5.161.97[.]57:5000`）；C2 比对内置 **200+ 至 450 家**银行及金融应用清单（涵盖土耳其 `Ziraat Mobil`、`Garanti`、`Akbank`、`Yapi Kredi`、`Halkbank`、`Papara`，西班牙 `Banco Santander`、`BBVA`、`CaixaBank`、`Banco Sabadell`、`WiZink`，意大利与全球 `PayPal` 等）后，下发 `enableinject`（或 `openinject`）指令及对应包名，木马随即从 C2 下载高仿该银行界面的钓鱼 HTML 注入页面。
  2. **切前台瞬时压栈 WebView 覆盖层 + 短信/通知静默拦截**：当无障碍服务监测到受害者打开目标网银或支付应用时，木马瞬时在真 App 上方弹起全屏 WebView 钓鱼登录框与二阶段银行卡/CVV 核验表单，同时开启键盘记录（`startkeylogs`）、隐藏短信（`starthidesms`）与隐藏推送通知（`starthidenpush`）及设备静音（`startmute`），确保受害者输入的账号、密码、银行卡信息与后续二次验证短信 OTP 在无任何银行真实风控提醒下全量被窃。
* **真实诱骗原话 / 界面文案**：原文未披露特定银行 HTML 注入页面的逐字文案（由远端 C2 针对 200–450 个目标包名按需动态下发高仿登录表单）。

![阶段 3 实景（本机实拍）：同序列 Android 全屏 WebView 登录覆盖层（Hey, Login Now / 凭据表单）实测界面参照](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：会话 Cookie / 2FA 令牌窃取、钱包助记词掠夺与移动端勒索加密

* **行为序列与强迫交互**：
  1. **Google 会话 Cookie 与验证器 2FA 实时窃取**：SOVA v4/v5 及衍生家族利用无障碍权限执行 `scancookie` 专门收割受害者已登录 Google 账号等高价值网站会话 Cookie（直接绕过密码与二次验证接管 Google 生态与云盘），并通过 `get2fa`（配合 `start2faactivator` / `stop2faactivator`）直接从 Google Authenticator 应用窗口刮取 6 位动态验证码，结合 `getsms`、`getcontacts`、`forwardcall` 与 `sendsms` 完成全维度账号接管（ATO）与转账授权。
  2. **加密货币钱包助记词与余额窃取**：执行 `gettrustwallet`、`getexodus` 等指令，利用无障碍服务读取并外传 Trust Wallet 与 Exodus 钱包的助记词（Seed Phrase）及账户资产余额。
  3. **AES 移动端文件勒索加密与远程擦除（v5 特征）**：SOVA v5 集成 AES 文件加密勒索模块，在完成资金盗刷后或按指令对手机存储中的个人照片、文档等文件进行 AES 加密并索要赎金（衍生家族 Nexus 亦保留了该 AES 加密代码段，用于干扰受害者发现未授权转账；另有本地实样 `b01b74aa` 在 DEX 保留 `device_admin_wipe` / `wipeData` 擦除痕迹）。此外木马支持通过 `http(s)://C2_domain/lastversion?access=XXXXX&key=XXXXXXXX` 定时检测并静默拉取最新构建版本（如 Nexus build `7.20`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体面向用户的勒索页面逐字原文。

---

### 真实样本静态逆向与代码对抗特征

1. **SOVA / Nexus C2 指令集与更新/地理围栏机制（Cyble & Cleafy 逆向披露）**：
   * **全量后门指令集（`PingTasks` 服务调度）**：支持 `get2fa`（提取 Google Authenticator 2FA 码）、`start2faactivator`/`stop2faactivator`、`scancookie`/`stopcookie`（会话 Cookie 窃取）、`enableinject`/`openinject`/`scaninject`/`disableinject`（动态下发/启停 WebView 覆盖层）、`gettrustwallet`/`getexodus`（窃取钱包助记词与余额）、`startkeylogs`/`stopkeylogs`、`starthidesms`/`stophidesms`、`starthidenpush`/`stophidenpush`、`getsms`/`clearsmslist`/`sendsms`/`contactssender`、`forwardcall`/`call`、`startlock`/`stoplock`（锁屏/解锁）、`startmute`/`stopmute`、`getperm`（激活设备管理器）、`delbot`。
   * **自更新端点与地区排除**：`preloadCheck()` 在启动期校验国家码列表（Nexus 排除 `AZ, AM, BY, KZ, KG, MD, RU, TJ, UZ, UA, ID` 及 `Sberbank`）；运行期异步请求 `http(s)://C2_domain/lastversion?access=XXXXX&key=XXXXXXXX` 检查并下载新版 APK；AES 文件加密模块与日志格式 `[ botId : Log Message]`（含调试字串 `"plz report this accident"`）在 Nexus 与 SOVA v5 间高度同源。

2. **4 份本地实测落盘 Sova APK 字节级逆向特征**：
   * **`b01b74aa`（`com.gdwicoopc.mlwmelkys` / 仿 `Chrome`，`2,439,146` 字节，未加壳单 DEX `5,505,316` 字节）**：TargetSDK 31 仅声明 18 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`RECEIVE_SMS`、`SEND_SMS`），以泄露的 AOSP 公开测试密钥签名（`android@android.com`），未在 Manifest 声明 `DeviceAdminReceiver` 却在 DEX 明文携带 `wipeData`（`device_admin_wipe`）与 `DexClassLoader`。
   * **`7c805f51`（`com.bean.cousin` / 仿 `Chrome`，`4,146,369` 字节，单 DEX `1,332,652` 字节）**：TargetSDK 32，Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`，内嵌 7 份 HTML/JS 资产，内部组件命名空间暴露 `com.devapprove.a.ru.news`，以低敏感诊断话术 `"scan your device for accessibility issues"` 伪装无障碍服务。
   * **`6f7e57ed`（`com.armed.little` / 冒用 `Aras Kargo`，`5,171,410` 字节，2 DEX `2,380,112` 字节）**：Manifest 声明 `com.tapston.burgerking.ui.LauncherActivity`、`OverlayService`、`AppAccessibilityService`（`canRetrieveWindowContent=true`、`canPerformGestures=true`、`typeAllMask`），但 `com.tapston.burgerking.*` 类体完全不在明文 DEX 中，实为通过 `DexClassLoader` 运行期解密 `assets/QM.json`（`2.29 MB` 高熵载荷）与 `assets/chrome.html`（`509 KB`）动态加载。
   * **`bbaf483c`（`com.crop.horse` / 仿 `Chrome`，`4,962,211` 字节，2 DEX `2,299,160` 字节）**：Manifest 声明 `by.onliner.catalog.ui.LauncherActivity`、`AccessibilityGuideActivity`、`service.OverlayService`、`service.AppAccessibilityService`，类体同样藏于 `2.3 MB` 高熵 `assets/imbb.json` 中运行期解密；明文 `assets/chrome.html` 内置 `objLang` 多语言字典并调用 `translate.googleapis.com` 实时翻译，且按 `model`（含 `oppo`/`xiaomi` 分支）改写三步教学步骤 `m5`–`m8`，`CONTINUE` 按钮直接绑定 `onclick="Android.finishInject()"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cyble: SOVA Android Banking Trojan Technical Analysis](https://cyble.com/blog/nexus-the-latest-android-banking-trojan-with-sova-connections)
  * [Cleafy Labs: SOVA v4 & v5 Evolution — Protections, Cookie Theft & Ransomware](https://www.cleafy.com/cleafy-labs/nexus-a-new-android-botnet)
* **真实下载样本**：
  * Android `Sova` 仿 Chrome（18 权限 / `wipeData`）实样：SHA-256 `b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52` · 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_b01b74aaf249_b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_b01b74aaf249d074.apk`
  * Android `Sova` 仿 Chrome（无障碍扫描描述伪装）实样：SHA-256 `7c805f51ee3b2994e742d73954e51d7c2c24c76455b0b9a1b44d61cb4e280502` · 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_7c805f51ee3b2994.apk`
  * Android `Sova` 冒用 `Aras Kargo`（盗用 Accessibility Insights 描述）实样：SHA-256 `6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4` · 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_6f7e57ed7239905f.apk`
  * Android `Sova` 仿 Chrome（分机型三步教学）实样：SHA-256 `bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa` · 本地归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_bbaf483c2b6f67f2.apk`
