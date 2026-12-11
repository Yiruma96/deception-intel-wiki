# [事件] EventBot伪装办公软件无障碍监听200家银行与锁屏PIN木马

* **攻击类型**：高危权限诱导 / Android 银行木马与信息窃密者（`EventBot` · 仿冒办公与插件工具侧载、20 秒后台周期弹窗/全屏图文教学强迫开启无障碍服务、全屏假系统更新遮罩、拦截卸载防撤权及 200+ 金融应用与锁屏 PIN 监听）
* **活跃时间与地区**：2020 年 3 月初首次出现并被 Cybereason Nocturnus 追踪（2020 年 5 月 8 日印度 CERT-In / CSK 发布预警，2020 年 5 月 19 日 Cybereason 公布 `0.0.0.1`、`0.0.0.2`、`0.3.0.1`、`0.4.0.1` 四代演进分析；2020–2024 年作为经典无障碍银行监听架构基线）· 目标覆盖**美国与欧洲**（**意大利 26 款、英国 25 款、德国 6 款、法国 5 款、西班牙 3 款**）及罗马尼亚、爱尔兰、**印度**、奥地利、瑞士、澳大利亚、波兰等地，共计 **200 余款**金融应用（含 185 款全球银行官方应用与 111 款汇款、信用卡及加密钱包/交易所应用）
* **涉事软件与样本**：
  * **伪装载体**：`Microsoft Word`、`Adobe Flash Player`、`Flash Update` 等办公软件及系统插件图标（未上架 Google Play，通过第三方 APK 下载站与可疑网站传播）。
  * **报告与基础设施标识**：早期包名 `com.example.eventbot`（`0.4.0.1` 起随机化包名并启用 ProGuard 混淆）；原归档关联哈希 `1cfce7df49ce5dc37d655d80481a3a6637d2e7daff09ceede9d8165fae0fce5f`；C2 路径统一模式 `/gate_cb8a5aea1ab302f0_c`（含 `_b` 及无后缀变体），涉及域名 `themoil[.]site`、`pub.douglasshome[.]com`、`ora.carlaarrabitoarchitetto[.]com`、`marta.martatovaglieri[.]it`、`free.timberlinetraders[.]com`、`ora.studiolegalebasili[.]com`、`ora.blindsidefantasy[.]com`、`rxc.rxcoordinator[.]com`、`pub.welcometothepub[.]com` 及 IP `185.158.249[.]141`、`185.158.248[.]102`、`50.63.202[.]81`、`31.214.157[.]6`（曾托管 2019 年末意大利信息窃密木马 C2 `next.nextuptravel[.]com`）、`208.91.197[.]91`。
  * **高危权限**：`SYSTEM_ALERT_WINDOW`、`READ_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`INTERNET`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WAKE_LOCK`、`ACCESS_NETWORK_STATE`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`RECEIVE_BOOT_COMPLETED`、`RECEIVE_SMS`、`READ_SMS`、`BIND_ACCESSIBILITY_SERVICE` 及 `MediaProjection`。
  * **关联本地实样（2 份真机 UTG 实测 APK）**：
    * `Flash Update`（`com.example.eventbot`，`targetSdk=22`）：SHA-256 `05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_05782e267bd62de7.apk`）
    * `Flash Player`（`com.bf4eba1fcde137.dc20a2a5.bcc9909d03e33ddf0b3d`，2020 年捕获，RC4 解密 `eventBot` 二阶段 DEX）：SHA-256 `1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_1f5e3e5465c6d10e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（第三方 APK 下载站仿冒办公与插件图标侧载）

* **行为序列与强迫交互**：
  1. `EventBot` 未上线 Google Play 官方商店，攻击者盗用 `Microsoft Word`、`Adobe Flash Player`、`Flash Update` 等办公工具和系统运行库图标，上传至非官方第三方应用下载站与可疑网站诱导用户下载侧载。
  2. 自 `0.3.0.1` 版本起，木马在资源目录中增配意大利语和西班牙语多语言图像资源，以贴合南欧目标国家用户的语言环境并提高信任度。
* **真实诱骗原话 / 界面文案**：权威报告未披露第三方下载站落地页的具体宣传文案（本地 `Flash Player` 实样 `1f5e3e54` 在旧版兼容启动阶段会触发 Android 系统原生的旧版本兼容提示 `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`）。

#### 阶段 2：诱导进入与隐身启动（基础权限预授权 + 无界面闪退假象与后台驻留）

* **行为序列与强迫交互**：
  1. **安装后初筛授权与持久化**：应用启动后先以 `Flash Update` / `Flash Player` 名义在旧版运行时权限审核页请求文件存储读写与短信收发权限，同时请求后台运行、忽略电池优化白名单（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）与开机自启（`RECEIVE_BOOT_COMPLETED`），并在较新 Android 版本中隐藏自身桌面启动图标。
  2. **无界面闪退假象与二阶段释载**：本地实样 `05782e26` 逆向与真机 UTG 证实，点完初始权限后 `MainActivity#onCreate` 仅拉起后台 `service` 即立刻调用 `finish()` 退出至桌面，制造程序“已关闭或闪退”的错觉；而在 `1f5e3e54`（`Flash Player`）及 `0.0.0.2+` 版本中，后台服务随即通过 RC4 算法从包内资产（如伪装为字体的 `assets/default.ttf`）解密加载二阶段 `eventBot` 核心 DEX。
* **真实诱骗原话 / 界面文案**：

> **【本地实样（05782e26 / 1f5e3e54）首屏基础权限页原话（英文原版）】**
> * `05782e26`（`Flash Update`）：`"Choose what to allow Flash Update to access"`（选择允许 `Flash Update` 访问的内容：Files and media `access photos, media, and files on your device`、SMS `send and view SMS messages`）
> * `1f5e3e54`（`Flash Player`）：`"Choose what to allow Flash Player to access"`（选择允许 `Flash Player` 访问的内容：Files and media、SMS）

#### 阶段 3：端内强迫交互与无障碍权限死循环诱导

* **行为序列与强迫交互**：
  1. **桌面态每 20 秒后台突弹不可取消图文浮层（`05782e26`）**：当受害者回到系统桌面以为安装器已静默退出时，后台服务 `func#requestPermissions` 按 `cfg.permissionsDelay = 20` 秒周期检测无障碍授权状态；一旦未获权，即在桌面凭空弹出不可取消（`setCancelable(false)`）、**无取消按钮**的悬浮 `AlertDialog + WebView`（窗口类型 `2003`），警告应用无法正常工作，并内嵌两张系统设置实拍截图（标注 `1. Select Flash Update in Settings`、`2. Turn on it`），仅提供单一确认按钮 `Enable Flash Update`。
  2. **全屏图文引导与拒权死循环重弹（`05782e26` & `1f5e3e54`）**：点击引导按钮后直达系统 `Accessibility` 服务列表及服务详情页（`android:description` 再次以“必须开启才能获得完整功能”施压）。真机 UTG 实测证实，当用户在系统高危确认框 `"Allow ... to have full control of your device?"` 点击 `Deny` 拒权并返回后，**`+2.0s` 与 `+10.5s` 采样均捕获木马再度强制弹出同一无障碍诱导浮层（`05782e26`）或将用户死死困在全屏教学引导页（`1f5e3e54`）**，拒权无法摆脱骚扰。
* **真实诱骗原话 / 界面文案**：

> **【本地实样（05782e26 / 1f5e3e54）无障碍诱导浮层、教学页与系统服务说明原话（英文原版）】**
> * `05782e26` 桌面周期悬浮框（`strings.xml#L64`）与服务说明（`accessibility_config.xml`）：`"Flash Update will not work correctly."` / `"1. Select Flash Update in Settings"` / `"2. Turn on it"` / `"Enable Flash Update"` / `"You must enable Flash Update in order to get full functionality of the application. Flash Update will not work correctly."`（Flash Update 将无法正常工作。1. 在设置中选择 Flash Update；2. 打开它；按钮：启用 Flash Update；服务说明：您必须启用 Flash Update 才能获得应用的完整功能，否则将无法正常工作。）
> * `1f5e3e54` 全屏教学引导页：`"Select Flash Player in Settings"` / `"Downloaded services"` / `"Flash Player Off"` / `"2. Turn on it"` / `"Open Flash Player"`（在设置中选择 Flash Player -> 已下载的服务 -> 开启 -> 按钮：打开 Flash Player）

![阶段 3 实景（本机实拍）：EventBot 仿 Flash Update 实样（05782e26）11 帧真机 UTG 实测，展示桌面态 20 秒突弹不可取消图文浮层及点 Deny 拒权后 +2.0s/+10.5s 反复重弹行为](../../../../assets/samples/android/05782e267bd6_utg_storyboard.png)

![阶段 3 实景（本机实拍）：EventBot 仿 Flash Player 实样（1f5e3e54）12 帧真机 UTG 实测，展示点击 Deny 拒权返回后仍被持续困在全屏图文引导页的强迫闭环](../../../../assets/samples/android/1f5e3e5465c6_utg_storyboard.png)

#### 阶段 4：窃密、锁屏 PIN 劫持与短信 2FA 绕过

* **行为序列与强迫交互**：
  1. **配置同步与 200+ 金融目标拉取**：获授无障碍权限后，`EventBot` 方才激活核心远控逻辑，先收集设备信息（系统版本、机型）及已安装应用列表回传 C2（`0.0.0.1` 采用 Base64 + RC4，`0.0.0.2+` 叠加 `Curve25519` 与 `ChaCha20`），并从 C2 下载加密 JSON 配置文件，通过 `parseCommand` 方法更新本地 SharedPreferences 目录下的 XML 配置，锁定多达 200 余款目标银行、汇款与加密钱包应用（包括 `PayPal Business`、`Revolut`、`Barclays`、`UniCredit`、`CapitalOne UK`、`HSBC UK`、`Santander UK`、`TransferWise`、`Coinbase`、`paysafecard` 等）。
  2. **无障碍击键记录、通知窃取与 Webinject**：木马滥用 `canRetrieveWindowContent` 全局窗口读取能力充当键盘记录器，监控用户输入的密码与账号、获取其他应用弹出的通知文本，并在命中目标金融 App 时执行预设的 Webinject 注入窃取登录凭据。
  3. **监听并窃取设备锁屏与应用内 PIN（`0.3.0.1+`）**：新增约 800 行的 `grabScreenPin` 方法专门监听 `TYPE_VIEW_TEXT_CHANGED` 无障碍事件（包含针对 Samsung 设备的独立锁屏处理分支），捕获修改与输入的锁屏 PIN 并写入本地 `screenPinPrefs.xml` 后回传 C2，为攻击者后续在设备上执行高特权支付或系统配置变更提供条件。
  4. **短信验证码劫持绕过 2FA**：利用 `RECEIVE_SMS` 与 `READ_SMS` 权限按目标设备 SDK 版本解析截获的短信内容，窃取双因素认证（2FA）动态验证码完成账户接管与资金盗转。
* **真实诱骗原话 / 界面文案**：权威报告未披露具体金融应用 Webinject 页面内的文字文案。

![阶段 4 实景（报告原图）：Cybereason 披露的 EventBot 重点针对的 200 余款全球银行、跨境汇款与加密货币钱包目标应用图标列表](../../../../assets/report_screenshots/p1_perm/www-cybereason-co-jp-ea1e99b906_2925d3e0.png)

#### 阶段 5：全屏假系统更新遮罩掩护与拦截卸载防撤权

* **行为序列与强迫交互**：
  1. **隐藏状态栏/导航栏的全屏假更新幕布（`05782e26` & `1f5e3e54`）**：当后台需要隐蔽操作或转移资金时，木马调用 `func#createOverlay / createOverlayOld`（`TYPE_APPLICATION_OVERLAY` `2032/2006`）拉起全屏遮罩并隐藏系统状态栏与导航栏，显示旋转加载动画与 `"System updating, please wait..."` 伪装提示，令受害者误以为手机正在执行官方系统更新而不敢强制关机或退出。
  2. **拦截卸载页与设备管理页自动按 Back 弹回（`05782e26`）**：无障碍事件监听器 `events#onAccessibilityEvent` 持续监视 `packageinstaller`、`settings`、`gms`、`vending` 等系统包下的 `UninstallerActivity`、`DeviceAdminAdd` 及包含木马应用名称的 `AlertDialog`，一旦受害者进入关闭无障碍或卸载确认页面，木马立即自动派发系统返回键（Back）强制退出设置流程，锁死控制权。
* **真实诱骗原话 / 界面文案**：

> **【本地实样（05782e26 / 1f5e3e54）全屏假系统更新遮罩原话（英文原版）】**
> * 全屏遮罩文字（`strings.xml#L44` / `banner_text`）：`"System updating, please wait..."`（系统正在更新，请稍候…）

---

### 真实样本静态逆向与代码对抗特征

* **Cybereason `0.0.0.1` 至 `0.4.0.1` 快速迭代对抗特征**：
  * **动态载荷隐藏（`0.0.0.2+`）**：核心恶意类不再直接驻留主 DEX，而是以 RC4 加密并伪装成字体资产 `assets/default.ttf` 动态释放至 `app_dex` 目录加载；支持按 C2 指令下载更新第二个库（以设备多属性拼接的 MD5 命名，更新时将 build model 串联两次）。
  * **通信加密升级**：从早期的硬编码密钥 RC4 + Base64 演进为 `Curve25519` 叠加加密，并在后续版本引入 `ChaCha20` 加密库提升加解密性能。
  * **包名随机化与 ProGuard 混淆（`0.4.0.1`）**：废弃固定包名 `com.example.eventbot` 改为随机包名，对 Loader 和释放类采用 ProGuard 字母表混淆（如 `cfg` 类混淆映射为 `c/b/a/a/a` 或 `c/a/a/a/a`），并将加密库路径、输出文件夹、RC4 密钥、C2 URL、无障碍类名及按序递增的 `botnetID`（如 `word100`~`word102`、`test2005`~`test2006`）藏入嵌套配置类；同时观测到样本上传者哈希 `22b3c7b0` 持续向 VirusTotal 提交递增编号样本进行免杀检测测试。
* **2 份本地实样字节级实测指纹**：
  * **`05782e26`（`com.example.eventbot` / `Flash Update`）**：未加壳单 DEX（`2,798,848` 字节），`targetSdk=22`；Manifest 声明 `BIND_ACCESSIBILITY_SERVICE`（服务类 `com.example.eventbot.events`，`canRetrieveWindowContent=true`）、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED` 与 `MediaProjection`；DEX 命中 `password`/`login`/`signin`/`sign-in`/`bank` 字符串以及 `func#requestPermissions`（20s 轮询）、`func#createOverlay`、`UninstallerActivity` 拦截逻辑。
  * **`1f5e3e54`（`com.bf4eba1fcde137.dc20a2a5.bcc9909d03e33ddf0b3d` / `Flash Player`）**：APK 体积 `1,472,591` 字节，未加壳单 DEX（`1,302,132` 字节），Manifest 声明 18 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`）；服务/类名为随机小写串（`erhesr`、`tblvifn`、`tvpeqghuln`、`vkiiukmqt`），启动后 RC4 解密二阶段 `eventBot` DEX，在未获无障碍权限前保持 200+ 银行监控与锁屏 PIN 窃密核心休眠。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cybereason Nocturnus: EventBot Mobile Banking Trojan Analysis](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/4652)
  * [CERT-In / Cyber Swachhta Kendra: Android EventBot Banking Trojan Alert](https://www.csk.gov.in/alerts/EventBot.html)
* **真实下载样本**：
  * `05782e26`（`com.example.eventbot` / `Flash Update`）· SHA-256：`05782e267bd62de78a3db22b1a83ddd3c72cbef95f5a5bc9defdd42a4f5786ec` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_05782e267bd62de7.apk`
  * `1f5e3e54`（`Flash Player`）· SHA-256：`1f5e3e5465c6d10ea80960a908dd75c123a295a4a49edf593f458a6253a3b773` · 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/EventBot_1f5e3e5465c6d10e.apk`
