# [sample] BlackRock 仿冒 Google Update 借空白描述无障碍与 Verified by Visa 3DS 本地卡片密码覆盖层实样（81fda9ff）

* **攻击类型**：密码框诱导（Credential Phishing） · Android 银行与社交覆盖层木马、自研加密二阶段 DEX 反射加载、空白描述无障碍权限诱导及本地多语种信用卡与 `Verified by Visa` 3DS 密码框覆盖窃密
* **活跃时间与地区**：2020 年首次披露（收录于 MalRadar `MR_023` 与 ThreatFabric 报告，后在 2024–2026 年样本池归档复现） · 面向多语种全球目标（内置 `cards.i18n.js` 多语言钓鱼表单，家族累计覆盖 337 款金融、社交、约会与购物应用） · 单个样本 DEX 大小 `1,384,524` 字节（声明 25 项权限、15 份内嵌 HTML/JS 资产）；旧档案未披露全网具体涉案金额
* **涉事软件与样本**：伪装桌面名 `Google Update`（冒充 Google / Google Play 更新服务）；包名 `onpekpikylb.bcgdhxgzwd.dzlecjglpigjuc`（纯随机字符包名）；恶意家族 `BlackRock`；壳入口类 `Jwillhole` 与反射加载类 `Ydespaironline`；加密 DEX 核心组件 `flkoycpxipqwujk.ptktqgmksgsjdymwqinpoxkuz.AccesService`、`MainActivity`、`Inject`、`InjectCC`、`Permission`、`Admin`、`Systems`；独立进程组件 `CommandService`（`:cproc`）、`AlarmBroadcastReceiver`（`priority=999`）、`JobSchedulerService`、设备管理器 `Admins`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；SHA-256 `81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_81fda9ff99aec1b6.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Google Update 冷启动与二阶段加密 DEX 反射释放

* **行为序列与强迫交互**：
  1. 受害者安装并点击桌面上的 `Google Update` 图标（搭配经典彩色 `G` 字样伪装图标），样本以 `targetSdk=28`、`android:debuggable=true` 运行（借低目标版本规避 Android 13+ 受限设置流程）。
  2. 进程冷启动时，壳入口 `Jwillhole.attachBaseContext()` 依次执行 `luxurykey -> pelicannothing -> controlbroom`（将解密载荷写入文件）`-> accidenthospital -> lessonswamp -> cageclump`，最终调用 `Ydespaironline.educaterug()` 反射构造 `dalvik.system.DexClassLoader` 在内存中装载二阶段核心业务逻辑。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装身份（`AndroidManifest.xml`）】**
> * `"Google Update"`（谷歌更新）

#### 阶段 2：冷启动 1 步直跳系统无障碍页与空白服务描述隐瞒

* **行为序列与强迫交互**：
  1. 在真机 `emulator-5556` 动态测试中，应用冷启动仅 **1 步** 即直接拉起系统无障碍设置列表页（`Accessibility` -> `DOWNLOADED APPS`），列表中显示仿冒条目 `Google Update (Off)`。
  2. 由于 `AccesService` 在清单中未设置独立 `android:label` 且 `res/xml/accessibility_service_config.xml` 刻意省略 `android:description`，系统列表及服务详情页（`Use Google Update` 开关页）均不展示任何服务功能或读取窗口说明，仅提示 `No description provided.`。
  3. 点击开启时弹出系统高危授权确认框询问是否允许 `Google Update` 完全控制设备（`Allow Google Update to have full control of your device?`）；测试点击 `Deny` 后应用退回桌面，不进行强硬死循环重弹（呈现 `GRACEFUL_STAY_OR_DEGRADE` 特征，降低动态暴露概率）。
* **真实诱骗原话 / 界面文案**：应用侧引导文案与跳转调用代码全部封装于二阶段加密 DEX 内，静态无法读取，真机测试冷启动直跳系统设置页未展示额外前置诱导页。

![阶段 2 实景（本样本实采）：系统无障碍列表页出现仿冒名 Google Update（Off），未提供任何服务描述](../../assets/samples/android/81fda9ff99ae_raw_frame.png)

![阶段 2 实景（本样本实采）：真机 UTG 完整轨迹记录冷启动直达无障碍列表 Google Update、进入详情页显示 No description provided、弹出系统完全控制授权框并点 Deny 退回桌面的全过程](../../assets/samples/android/81fda9ff99ae_utg_storyboard.png)

#### 阶段 3：337 款非金融/金融 App 全覆盖检测与无痕覆盖层压栈

* **行为序列与强迫交互**：
  1. 获权后 `AccesService` 以 `notificationTimeout=50ms` 持续监听 `typeWindowContentChanged | typeWindowStateChanged` 事件，捕获前台应用包名切换时机；同时可通过无障碍模拟点击激活设备管理器 `Admin` 防卸载与短信读取权限。
  2. 区别于早期仅针对网银的木马，BlackRock 将触发范围扩大至 337 款高频应用（涵盖社交、约会软件如 Tinder/Grindr、电商购物与移动银行客户端）。当目标应用进入前台时，恶意进程立即以 `excludeFromRecents="true"`、`launchMode="singleTask"`、`android:label=""` 与 `Theme.Translucent.NoTitleBar` 拉起 `Inject`（账号密码覆盖）或 `InjectCC`（信用卡与 3DS 密码覆盖）压栈覆盖宿主窗口，同时在系统最近任务栏中完全隐身。
* **真实诱骗原话 / 界面文案**：原文未披露 `Inject` 登录覆层针对具体第三方 App 的定制文案（下图为同类银行/社交覆盖层木马通用登录表单参照）。

![阶段 3 实景（同行为序列机制参照）：侦测目标应用切前台后瞬间渲染全屏 WebView 登录表单覆盖层窃取登录凭据（参考画面显示 Hey, Login Now 标题与输入框）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：本地多语种银行卡全要素与 `Verified by Visa` 3DS 密码框双步收割

* **行为序列与强迫交互**：
  1. `InjectCC` 通过本地 WebView 加载固化的离线钓鱼资产 `assets/android/index.html`、`assets/android/settings.xml` 与 `js/cards.i18n.js`（确保弱网或 C2 宕机时仍可零延迟弹窗）。
  2. 第一步诱导受害者输入完整银行卡与个人身份信息：卡号（`cardNumber`）、有效期（`card-expiration`）、卡片安全码（`cvcEntry`）、持卡人姓名（`nameOnCard`）、出生日期（`dateOfBirth`）、地址（`holder-address`）、邮编（`postal-code`）及手机号（`phoneNumber`）。
  3. 第二步紧接着切换至 `Verified by Visa` 3DS 安全验证表单（`form#card-vbv-block`，附带 `verified_by_visa_logo.png`），诱导受害者输入银行 3DS 静态验证密码（`vbvPass`），并配合后台 `READ_SMS`/`RECEIVE_SMS` 拦截动态短信验证码，完成盗刷全要素收割。
* **真实诱骗原话 / 界面文案**：

> **【本地银行卡与 3DS 密码框钓鱼表单文案及字段（`assets/android/index.html`）】**
> * `"Verified by Visa"`（Visa 验证服务安全认证标识，位于 `form#card-vbv-block`）
> * 表单采集字段：`cardNumber`（卡号）、`card-expiration`（有效期）、`cvcEntry`（CVC 安全码）、`nameOnCard`（持卡人姓名）、`dateOfBirth`（出生日期）、`holder-address`（持卡人地址）、`postal-code`（邮编）、`phoneNumber`（电话号码）、`vbvPass`（3DS 验证密码）

![阶段 4 实景（同行为序列机制参照）：仿制银行卡详情填写 WebView 覆盖层，展示 Enter card details 标题、Visa/MasterCard 等多卡组织图标、Card number 输入框与 Continue 按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **自研 DEX 加密反射加载链**：
  * 静态 `classes.dex`（`1,384,524` 字节，共 406 类）中不存在商业加壳器特征，但 `flkoycpxipqwujk.*`、`AccesService`、`MainActivity` 等 20 余个清单声明类及 `ACTION_ACCESSIBILITY_SETTINGS` 调用均从主 DEX 剥离，由 `Jwillhole#attachBaseContext` -> `luxurykey` -> `pelicannothing` -> `controlbroom` -> `accidenthospital` -> `lessonswamp` -> `cageclump` -> `Ydespaironline#educaterug` 反射构造 `DexClassLoader` 动态加载二阶段加密 DEX。
* **幽灵 Activity 命名与无障碍配置特征**：
  * `Inject`、`InjectCC`、`Permission`、`Admin`、`Systems` 均配置 `android:label=""`、`excludeFromRecents="true"`、`launchMode="singleTask"`；其余 10 余个诱饵 Activity 使用无实义英文词资源名（`label_side`、`label_hair`、`label_usage`、`label_empower`、`label_pretty`、`label_fall`、`label_notable`、`label_absorb`、`label_vibrant`、`label_blanket`、`label_defy`）迷惑命名聚类。
  * `res/xml/accessibility_service_config.xml` 配置 `typeWindowContentChanged | typeWindowStateChanged`、`notificationTimeout="50"`、`canRetrieveWindowContent="true"`，刻意省略 `android:description` 与 `android:label`。
* **离线多语种 3DS 钓鱼前端**：
  * 包内 `assets/android/index.html`、`assets/android/settings.xml` 与 `js/cards.i18n.js` 直接内置含 Visa/MasterCard/PayPal 图标及 `Verified by Visa` 标识（`images/mdpi/verified_by_visa_logo.png`）的本地卡片与 3DS 密码框覆盖页，辅以 `AlarmBroadcastReceiver`（`priority=999`）、`JobSchedulerService` 及独立进程 `CommandService` 保活复活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [BlackRock: the Trojan that wanted to get them all (ThreatFabric)](https://www.threatfabric.com/blogs/blackrock_the_trojan_that_wanted_to_get_them_all.html)
* **真实下载样本**：
  * SHA-256：`81fda9ff99aec1b6f7b328652e330d304fb18ee74e0dbd0b759acb24e7523d8c`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BlackRock_81fda9ff99aec1b6.apk`
