# [sample] Chameleon 交友与高等数学计算器双重外壳及 21 个大厂桌面入口伪装实样（15569757）

* **攻击类型**：密码框诱导（Credential Phishing） · Android 银行木马伪装交友与高等数学计算器外壳、21 个主流大厂品牌桌面入口动态伪装（`activity-alias`）、二阶段动态 DEX 加载与全屏 WebView 登录/卡密覆盖窃密
* **活跃时间与地区**：2023 年 4 月（归档标识 `Chameleon 2023-04-13`） · 全球多区域主流消费与金融应用生态（伪装入口覆盖美银 `Bank of America`、美国运通 `Amex`、亚马逊、速卖通、Google、Meta、TikTok 等） · 单个样本大小 `3,629,925` 字节（主 DEX `1,252,384` 字节、声明 35–43 项权限、内嵌 120 份 Web/Lottie 掩护资产）；旧档案未披露全网具体感染量与涉案金额
* **涉事软件与样本**：主伪装桌面名 `DirtyMeets`（交友应用诱饵）；包内 20 个默认禁用的品牌 `activity-alias` 入口包括 `Gmail`、`Facebook`、`Chrome`、`Youtube`、`Google Play`、`Telegram`、`TikTok`（含 `com.tiktok.tv` / `com.ss.android.ugc.trill` / `com.zhiliaoapp.musically` 三重映射）、`Instagram`、`WhatsApp`、`Contacts`、`Discord`、`Bank of America Mobile Banking`（`com.infonow.bofa`）、`AVG Antivirus & Security`（`com.antivirus`）、`Avast Antivirus & Security`、`Amex`、`Amazon Shopping`（×2）、`AliExpress`；包名 `com.because.toe`（`minSdk=16` / `targetSdk=26` / `compileSdk=23`）；AOSP 公开测试签名 `CN=Android, Email=android@android.com`；恶意家族 `Chameleon`；主入口别名 `cb0666d436d81.c7704d5c9ab2d.MainActivity -> cd936dd3308cb.c058204ab7c37`；无障碍服务 `cb0666d436d81.c7704d5c9ab2d.c0b47397f6a66.cb8f0fc53340b`（`res/xml/accessibility.xml`）；设备管理器组件 `c31f33d270b03`（`@xml/admin`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`；SHA-256 `15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Chameleon_155697571719_15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Chameleon_15569757171999c1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：交友外壳、数学计算器掩护资产与 21 个大厂别名入口隐匿

* **行为序列与强迫交互**：
  1. 样本以交友应用 `DirtyMeets`（图标 `@mipmap/ic_dating1`）作为初始桌面入口，同时在 `assets/` 目录中塞入 120 份前端资产（含 `assets/index.html` Desmos 计算器、`assets/keyboard.html` Guppy/KaTeX 高等数学公式键盘、`assets/editor.html` 富文本编辑器及 `assets/history_loading.json` Lottie 动画），拉低文件熵值并以正常工具外壳掩护恶意意图。
  2. 在 `AndroidManifest.xml` 中额外预置 20 个默认 `enabled="false"` 的主流应用 `activity-alias`（与 `MainActivity` 共计 21 个桌面入口），各别名均通过 `meta-data` 绑定对应正版应用包名并指向同一混淆目标类 `c058204ab7c37`，以便在运行期按需切换成 `Chrome`、`Gmail`、`Bank of America Mobile Banking` 或 `AVG` 图标与名称欺骗受害者。
  3. 承载无障碍服务与核心 UI 的 `cb0666d436d81.*` 类并未置于主 `classes.dex` 中，而是依托动态 DEX 加载机制在运行期释放或下发；离线沙箱实测启动 `MainActivity` 时，应用未显示自身界面而是退回系统桌面并静默切换 `GmailNew`、`Facebook`、`Chrome`、`Youtube`、`Play` 等内部入口状态。
* **真实诱骗原话 / 界面文案**：

> **【主入口与伪装大厂入口标签（`AndroidManifest.xml`）】**
> * 主入口桌面名：`"DirtyMeets"`
> * 部分预置仿冒大厂入口标签：`"Bank of America Mobile Banking"`（绑定 `com.infonow.bofa`）、`"AVG Antivirus & Security"`（绑定 `com.antivirus`）
>
> **【合法掩护外壳资产文案（`assets/index.html`、`assets/keyboard.html`）】**
> * `"Loading..."`（加载中……）
> * `"Basic Math Pre-Algebra Algebra Trigonometry Precalculus Calculus Statistics Finite Math Linear Algebra Chemistry"`（基础数学、预备代数、代数、三角学、预备微积分、微积分、统计学、有限数学、线性代数、化学）

![阶段 1 实景（本样本实采）：真机 UTG 实测记录主入口启动后未展示可见诱导页而是反复驻留系统桌面并静默切换 GmailNew、Facebook、Chrome、Youtube、Play 等内部入口](../../assets/samples/android/155697571719_utg_storyboard.png)

#### 阶段 2：复用应用名作无障碍描述，隐瞒读屏能力诱导授权

* **行为序列与强迫交互**：
  1. 样本声明导出无障碍服务 `cb0666d436d81.c7704d5c9ab2d.c0b47397f6a66.cb8f0fc53340b`，配合 `res/xml/accessibility.xml` 开启 `canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`、`flagReportViewIds` 并监听点击、文本变更与通知状态变化事件。
  2. 服务配置中将 `android:description` 直接指向 `@string/app_name`，使系统无障碍设置列表里该服务条目仅显示 `DirtyMeets`，没有任何辅助功能用途说明，以此降低用户或审核机制对窗口内容读取权限的警觉，并辅以动态加载逻辑引导用户完成授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目展示文案（`res/xml/accessibility.xml`）】**
> * `"DirtyMeets"`（服务说明直接复用应用名，未披露读取屏幕与交互能力）

#### 阶段 3：目标应用切前台监测与全屏 WebView 登录/卡密覆盖窃密

* **行为序列与强迫交互**：
  1. 获权后无障碍服务以 `notificationTimeout=100ms` 持续监测前台窗口变化，一旦目标银行、支付或社交应用切至前台，即拉起 `excludeFromRecents="true"` + `launchMode="singleTask"` 隐藏 Activity（`theme=@style/MyTheme`）并叠加全屏 WebView 登录覆盖层诱骗输入账号与密码。
  2. 后续可进一步串联银行卡信息及安全码核验表单，同时后台凭借声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 权限与通知监听服务同步窃取一次性验证码。
* **真实诱骗原话 / 界面文案**：因二阶段动态载荷未在离线静态 DEX 中留存远端覆盖层 HTML，原文未披露该样本针对特定银行的覆盖页原话（以下两张机制参照图展示 Chameleon 同家族及银行木马通用登录与卡密覆盖形态）。

![阶段 3 实景（同家族机制参照）：Chameleon 家族样本在 WebView 中渲染仿冒账号登录覆盖层，界面显示 Hey, Login Now 标题、输入栏与 Next 按钮](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同行为序列机制参照）：二阶段银行卡核验 WebView 覆盖层展示 Enter card details 标题、卡组织图标、Card number 输入框与 Continue 按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：设备管理器、通知监听与自启抗清理驻留

* **行为序列与强迫交互**：
  1. 样本同时配置了设备管理器组件 `c31f33d270b03`（`@xml/admin`，监听 `DEVICE_ADMIN_ENABLED` 与 `DEVICE_ADMIN_DISABLE_REQUESTED`）、通知监听服务以及 `respawnService` 自杀重启接收器。
  2. 结合 `BOOT_COMPLETED`、`LOCKED_BOOT_COMPLETED`、`REBOOT` 广播接收器与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES` 等全量权限，维持长期驻留、抗卸载及敏感数据外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **主 DEX 剥离与多品牌 `activity-alias` 矩阵**：
  * 主 `classes.dex`（`1,252,384` 字节）仅包含 `com.because.{toe,slight,appear,dynamic,snake}` 共 150 个类，无商业加壳特征；清单中所有涉及无障碍服务、主 UI 与控制逻辑的 `cb0666d436d81.*` 十六进制随机命名类全部从主 DEX 中剥离，依赖动态 DEX 加载器（`dynamic_dex_loader`）在运行期补充。
  * Manifest 声明 `sharedUserId` 与 `usesCleartextTraffic`，并设置 `compileSdk=23`（`minSdk=16 -> targetSdk=26`）规避高版本 Android 的 `isAccessibilityTool` 与受限设置校验；清单内 20 个 `enabled="false"` 的大厂 `activity-alias` 均绑定真实包名 `meta-data`，可在运行期切换桌面图标与身份。
* **高密度合法前端资产掩护与无障碍配置**：
  * 包内混杂 120 份计算器与编辑器静态资产（`assets/index.html`、`assets/keyboard.html`、`assets/editor.html`、`assets/history_loading.json` 等，其中含 11 份核心 HTML/JS 资源），无障碍诱导文案完全不在静态资产内。
  * `res/xml/accessibility.xml` 配置 `android:description="@string/app_name"`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows | flagReportViewIds | flagIncludeNotImportantViews`、`notificationTimeout="100"`，监听 `typeViewClicked`、`typeViewTextChanged`、`typeWindowContentChanged` 与 `typeNotificationStateChanged` 事件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部 URL（本篇基于 `live_malwarebazaar` 真实样本静态逆向与本地 UTG 实测档案重构）。
* **真实下载样本**：
  * SHA-256：`15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Chameleon_155697571719_15569757171999c15ac7ab7248bb75efb9bcb7a273c5fe4e59fde2d7582e0e0d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Chameleon_15569757171999c1.apk`
