# [sample] Android EventBot 伪装意大利法定邮箱 PEC 悬浮教程与全屏半透明遮罩窃密实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 政企法定邮箱品牌冒充、2003 型系统悬浮 WebView 图文教程诱导授权、全屏半透明遮罩掩护接管、硬件按键防撤权及逾 200 款欧系银行/钱包凭据窃取
* **活跃时间与地区**：`2020` 年捕获归档（MalRadar 2014–2021 样本池，关联 2020 年披露的 EventBot 欧系银行木马活动） · 意大利及欧洲地区（定向针对意大利政企认证邮箱用户及逾 200 款欧系银行/加密货币钱包用户） · 原有档案未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用名 `Posta Elettronica Certificata`（意大利邮政法定电子认证邮箱 PEC 服务；包名 `com.example.eventbot`，`2020` 年，`targetSdk=21`，体积 `2,033,654` 字节）；恶意家族 `EventBot`（样本内配置 `cfg.botnetID = "pec101"`）；无障碍服务类 `com.example.eventbot.events`；二阶段 RC4 加密载荷 `assets/fonts/default.ttf`（密钥 `cfg.gatePublicKey`，解密为 `102 KB` `classes.dex` 含 23 个 `com.lib*` 类）；C2 端点 `ora.studiolegalebasili.com` 等；Manifest 实测声明 16 项权限（旧档案摘要记为 12 项），含 `SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`，静态另命中 `MediaProjection` 屏幕捕获能力；SHA-256 `64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea`；本地路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_64b9f19911c2e431.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__64b9f19911.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充意大利法定电子邮箱 PEC 侧载与高敏权限索取

* **行为序列与强迫交互**：
  1. 攻击者将 `EventBot` 包装为意大利政企与日常司法文书往来高度依赖的法定电子认证邮箱 `Posta Elettronica Certificata (PEC)`（配以红色蜡封 `PEC` 图标），降低受害者心理防备并诱导侧载安装。
  2. 应用在系统兼容权限授意页面预先勾选开启文件与媒体访问权限（`Files and media`）及短信读写权（`SMS`），引导用户点击 `"Continue"`。
  3. 用户冷启动进入 `com.example.eventbot.MainActivity` 后，随即跳转全屏无标题的 `com.example.eventbot.activity`（仅承载一个全屏 `WebView` `splashView`），并结合 `cfg.permissionsDelay=15` 秒触发后续无障碍索权弹窗。
* **真实诱骗原话 / 界面文案**：

> **【实测权限选择页原文（提取自本样本实拍画面）】**
> * `"Choose what to allow Posta Elettronica Certific... to access"`（选择允许 Posta Elettronica Certific... 访问的内容）
> * `"Files and media: access photos, media, and files on your device"` / `"SMS: send and view SMS messages"`（文件与媒体：访问您设备上的照片、媒体和文件 / 短信：发送和查看短信）

![阶段 1 实景（本样本实测画面）：深色主题权限页展示红色 PEC 蜡封图标与标题“Choose what to allow Posta Elettronica Certific... to access”，预选开启 Files and media 与 SMS 开关，右下角为 Cancel 与 Continue](../../../../assets/samples/android/64b9f19911c2_emu_step1.png)

#### 阶段 2：不可取消 2003 型系统悬浮 AlertDialog 内嵌 HTML 图文教程诱导授权

* **行为序列与强迫交互**：
  1. 后台解密 `assets/fonts/default.ttf` 载入 `com.lib` 后，`activity.onCreate` -> `service.Func.doActivity` -> `lib.doActivity` 调用 `com.lib#requestA11yAlert`（通过 `a11yAlertVisible` 去重）。
  2. 木马弹出一个 `setCancelable(false)` 且设置为 `Window.setType(2003)`（`TYPE_SYSTEM_ALERT`）的系统级悬浮 `AlertDialog`，内嵌 `WebView` 加载 `R.string.hint_text` 本地 HTML 图文教程及 `assets/1.jpg`、`assets/2.jpg` 两张真实系统无障碍设置截图，以应用将无法正常工作为由迫使受害者按两步指引操作。
  3. 弹窗仅保留唯一正向按钮 `"Open PEC"`（无取消、跳过或关闭按键，点空白处与返回键均无效）。用户点击 `"Open PEC"` 后，`lib$3.onClick` 携带 flags `1409286144`（`NEW_TASK | CLEAR_TASK | CLEAR_TOP`）直接跳转系统 `android.settings.ACCESSIBILITY_SETTINGS` 列表页。
* **真实诱骗原话 / 界面文案**：

> **【2003 型系统悬浮图文教学弹窗原文（`res/values/strings.xml`）】**
> * 故障恐吓与分步指示（`hint_text`）：`"Posta Elettronica Certificata will not work correctly."` / `"1. Select Posta Elettronica Certificata in Settings"` / `"2. Turn on it"`（Posta Elettronica Certificata 将无法正常工作。1. 在设置中选择 Posta Elettronica Certificata。2. 将其打开。）
> * 唯一按钮（`hint_button`）：`"Open PEC"`（打开 PEC）
>
> **【系统无障碍列表项说明原文（`accessibility_config_text`）】**
> * `"You must enable Posta Elettronica Certificata in order to get full functionality of the application."`（您必须启用 Posta Elettronica Certificata 才能获得本应用的完整功能。）

#### 阶段 3：拒权轮询重弹与获权后全屏半透明遮罩接管及防撤权

* **行为序列与强迫交互**：
  1. 由于跳转时使用了 `CLEAR_TASK` 标志位，返回键无法回到原引导页；若用户未开启无障碍开关，`lib.doAutorun`、`requestPermissions`、`parseCommand`、`makeKnockPacket` 等逻辑持续调用 `isA11y(context, "events")` 检查授权状态，并不断重新弹出引导框跳回设置页，`onAccessibilityEvent` 亦持续拉起后台服务形成闭环重试。
  2. 一旦用户开启无障碍服务，`events.onServiceConnected` 立即调用 `Func.minimizeAll`、`setServiceInfo` 与 `doAutorun`，并执行 `com.lib#createOverlay()` 在前台叠加一个 `type=2032`（`TYPE_APPLICATION_OVERLAY`）的全屏半透明 `WebView` 悬浮窗（壁纸背景 + 居中白字与旋转加载动画）。
  3. 该全屏非焦点遮罩以“系统更新中”假象稳住受害者原地等待，掩护后台 `requestOptimizationsIgnored` 与 `requestSmsAdmin` 自动向 `com.android.settings` 注入 `button1`/`button2` 点击事件完成电池豁免与短信管理授权，同时通过 `onKeyEvent -> libInterface.BlockHardwareButtons` 拦截硬件按键妨碍用户撤权。
* **真实诱骗原话 / 界面文案**：

> **【全屏半透明遮罩原文（`res/values/strings.xml` `banner_text`）】**
> * `"System updating, please wait..."`（系统正在更新，请稍候……）

#### 阶段 4：逾 200 款欧系银行/钱包凭据窃取与锁屏 PIN 收割

* **行为序列与强迫交互**：
  1. `events.onAccessibilityEvent` 持续将屏幕事件投入注入队列 `libInterface$injectEvent`，由解密后的二阶段模块配合远端 C2（`ora.studiolegalebasili.com` 等）下发脚本，针对逾 200 款欧洲银行与加密钱包应用触发登录覆盖层或键盘/屏幕捕获。
  2. 静态字节实证显示样本同时具备无障碍内容读取、系统悬浮窗、短信读写、WebView 登录覆盖（`password`/`login`/`bank`/`webview`）及 `MediaProjection` 录屏能力，能够同步收割网银账号密码、银行卡凭据、锁屏 PIN 码与短信 OTP 验证码。
* **真实诱骗原话 / 界面文案**：远端下发覆盖层具体文案未静态落盘；同序列二阶段银行卡核验覆盖层交互形态参见下方参照图。

![阶段 4 实景（同行为序列通用绑卡覆盖层参照，非本样本品牌 UI）：移动网银覆盖层二阶段银行卡信息填写表单（Enter card details / Card number / Continue）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 隐匿与 RC4 伪字体解密链**：
  * 主 `classes.dex` 仅充当 `4 KB` 级启动壳；实际 UI 引导与注入逻辑全数加密存储于 `assets/fonts/default.ttf` 中（伪装为字体资源）。
  * 服务启动后由 `com.example.eventbot.service#loadLib` 使用硬编码密钥 `cfg.gatePublicKey` 对其进行 RC4 解密，释放出 `102 KB`、包含 23 个 `com.lib*` 类的二阶段 DEX 并交由 `DexClassLoader` 载入。
  * 本地静态字节核验确认主/解出 DEX 均无商业加壳保护（`total_dex_bytes=2,752,440`），内含 `cfg.botnetID = "pec101"` 标识及 `password`、`login`、`bank`、`webview` 与 `MediaProjection` 能力命中。
* **高信任身份复用与系统级遮罩参数**：
  * 桌面名、无障碍服务标签（`android:label=@string/app_name`）与 `android:description` 三处统一冒充 `Posta Elettronica Certificata`，而包名 `com.example.eventbot`、服务实现类 `com.example.eventbot.events` 与 PEC 官方身份完全背离。
  * 引导弹窗使用 `Window.setType(2003)`（`TYPE_SYSTEM_ALERT`）+ `setCancelable(false)`；获权遮罩使用 `WindowManager` `type=2032`（`TYPE_APPLICATION_OVERLAY`）全屏半透明窗口叠加壁纸背景与 `banner_text` 动画。
* **关键代码锚点**：
  * `com.example.eventbot.service#loadLib`（`assets/fonts/default.ttf` RC4 解密与 `DexClassLoader`）
  * `com.lib#requestA11yAlert` / `com.lib$3#onClick`（2003 型悬浮图文弹窗与 `CLEAR_TASK` 跳转无障碍设置）
  * `com.lib#isA11y` / `com.lib#doAutorun` / `com.lib#createOverlay`（拒权轮询、全屏半透明遮罩与自动点击注入）
  * `com.example.eventbot.events#onServiceConnected` / `onAccessibilityEvent`（事件队列捕获与硬件按键拦截 `BlockHardwareButtons`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cybereason: EventBot: A New Mobile Banking Trojan is Born](https://www.cybereason.com/blog/eventbot-a-new-mobile-banking-trojan-is-born)
* **真实下载样本**：
  * MalwareBazaar 归档：[64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea](https://bazaar.abuse.ch/sample/64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea/)
  * 完整 SHA-256：`64b9f19911c2e4318048f81f2b32da7cbab0ce818594b2d181b323e0300a68ea`
  * 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/EventBot_64b9f19911c2e431.apk`、`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/EventBot__64b9f19911.apk`（静态审计报告：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/EventBot__64b9f19911/静态审计报告.md`）
