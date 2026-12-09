# [sample] BadBazaar（APT15）重打包仿冒 Telegram 客户端窃密样本（nhbujt.ekapci.vfsctg / 9a88f276）

* **攻击类型**：高危权限诱导 · 仿冒正版即时通讯客户端重打包与正常业务掩护式权限收割（Android APT15 / BadBazaar）
* **活跃时间与地区**：2024-02-26 首次发现（MalwareBazaar / Lookout / FBI IC3 归档） · 面向特定敏感群体（涉藏、涉疆社群及境外华语用户等） · 单包实测在野样本
* **涉事软件与样本**：
  * **伪装应用与包名**：显示名 `Telegram`（原分发文件名 `Messenger.org.apk`，随机三段式包名 `nhbujt.ekapci.vfsctg`；完整克隆官方 6 套桌面图标别名 `org.telegram.messenger.DefaultIcon` / `VintageIcon` / `AquaIcon` / `PremiumIcon` / `TurboIcon` / `NoxIcon`）
  * **恶意家族**：`BadBazaar`（归因 `APT15`）
  * **伪造自签证书**：`CN=zhzc, OU=hx1693612945712, O=in1693612945712, L=Mountain View, ST=California, C=US`（签发于 `2023-09-02`，50 年有效期，证书 SHA-256 指纹 `AB:F4:B7:54...`；`1693612945712` 为 2023-09-02 毫秒时间戳）
  * **高危权限与 API**：`ACCESS_BACKGROUND_LOCATION`、`ACCESS_FINE_LOCATION`、`READ_CALL_LOG`、`READ_CONTACTS`、`WRITE_CONTACTS`、`CALL_PHONE`、`MANAGE_OWN_CALLS`、`RECORD_AUDIO`、`CAMERA`、`READ_EXTERNAL_STORAGE`、`WRITE_EXTERNAL_STORAGE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`MediaProjection` / `createVirtualDisplay`、`DexClassLoader`、`PackageInstaller$Session`、`KeyguardManager`、`WebView.addJavascriptInterface`
  * **SHA-256**：`9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BadBazaar_(APT15)_9a88f276ccd1d7e7.apk`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BadBazaar_(APT15)_9a88f276ccd1_9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向社群与钓鱼站点分发「特供版」Telegram

* **行为序列与强迫交互**：
  1. 攻击者针对特定目标社群（涉藏/涉疆社群、境外华语用户等），通过钓鱼网站或社交群组推荐所谓「免翻墙版 / 中文增强版 / 安全版 Telegram」（如 `Messenger.org.apk`、`Telegram中文.apk`）。
  2. 安装包基于完整开源 Telegram 客户端重打包构建（体积 75.6 MB，包含完整多语种资源与 6 套可切换桌面图标别名），使受害者安装后在桌面图标与外观上难以察觉异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 外部推广与钓鱼站将木马化 APK 包装为「免翻墙版」、「中文增强版」或「安全版 Telegram」诱导目标群体下载侧载安装。

#### 阶段 2：高拟真欢迎页与手机号注册流程掩护

* **行为序列与强迫交互**：
  1. 受害者启动应用后，界面完整复刻官方 Telegram 欢迎引导页与手机号登录页，展示蓝色纸飞机标志、宣传标语与 `Start Messaging` 按钮。
  2. 点击 `Start Messaging` 后进入 `Your phone number` 登录界面，诱导受害者选择国家/地区代码并输入手机号码，同时在后台建立高危监控与窃密会话基础。
* **真实诱骗原话 / 界面文案**：

> **【重打包客户端欢迎页与登录页实采界面文案】**
> * 欢迎页文案：`"Telegram"` / `"The world's fastest messaging app. It is free and secure."`（世界上最快的通讯应用。它免费且安全。） / 按钮 `"Start Messaging"`（开始聊天）
> * 登录页文案：`"Your phone number"`（您的手机号码） / `"Please confirm your country code and enter your phone number."`（请确认您的国家代码并输入您的手机号码。） / 字段 `"Country"`（国家/地区）、`"Phone number"`（手机号码）

![阶段 2 实景 1（本机模拟器实拍）：BadBazaar 样本 9a88f276ccd1 启动后展示像素级仿冒的官方 Telegram 欢迎页与 Start Messaging 按钮](../../../../assets/samples/android/9a88f276ccd1_emu_step1.png)

![阶段 2 实景 2（本机模拟器实拍）：点击开始聊天后进入高拟真 Your phone number 手机号注册登录页，引导输入国家代码与手机号码](../../../../assets/samples/android/9a88f276ccd1_emu_step2.png)

#### 阶段 3：正常聊天功能掩护下的高危权限收割

* **行为序列与强迫交互**：
  1. 在正常登录、同步好友、语音通话、发送定位与收发多媒体文件的日常即时通讯交互流程中，恶意客户端自然而然地向用户请求后台持续定位（`ACCESS_BACKGROUND_LOCATION`）、精细定位（`ACCESS_FINE_LOCATION`）、通话记录（`READ_CALL_LOG`）、通讯录读写（`READ_CONTACTS` / `WRITE_CONTACTS`）、拨打电话与通话管理（`CALL_PHONE` / `MANAGE_OWN_CALLS`）、麦克风录音（`RECORD_AUDIO`）、相机（`CAMERA`）以及外部存储读写权限。
  2. 受害者因正在使用看似完全正常的 Telegram 客户端，往往会逐一点击允许授权，无感知地交出全量设备隐私访问面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐私数据库静默外传与二阶段组件投递

* **行为序列与强迫交互**：
  1. 植入在正版工程代码中的 `BadBazaar` 窃密模块在后台静默外传受害者的 Telegram 聊天数据库、绑定手机号、通话记录、精细位置轨迹与环境/通话录音。
  2. 同时借助清单中声明的 `REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 以及 `MediaProjection`（`createScreenCaptureIntent` / `createVirtualDisplay`）、`DexClassLoader` 和 `PackageInstaller$Session`，在需要时实施屏幕捕获、弹窗遮罩或推送安装二阶段监控组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **完整正版代码包裹重打包与多维度伪装指纹**：
  * 该 APK 体积约 `75.6 MB`，内部包含 `8,034` 个 ZIP 条目、5 个 DEX 文件，以及完整的 Telegram 原生共享库 `libtmessages`、`liblanguage_id_jni` 和内置资产 `assets/youtube_embed.html`，保留了 `org.telegram.messenger.DefaultIcon` 等 6 套图标别名。
  * 与正版 Telegram（官方包名 `org.telegram.messenger` / `org.telegram.messenger.web`，开发者 `Nikolay Kudashov` 签名指纹 `49:C1:52:25...`）相比，本样本包名为随机三段字母 `nhbujt.ekapci.vfsctg`，并使用时间戳自动生成的自签证书 `CN=zhzc, OU=hx1693612945712, O=in1693612945712`（冒充加州山景城地理字段）。
* **清单权限与 DEX API 实测边界**：
  * 磁盘字节取证确认其具备 `MediaProjection` / `createVirtualDisplay`、`READ_CONTACTS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等 19 项核心敏感权限声明，并含有 `DexClassLoader`、`PackageInstaller$Session`、`KeyguardManager`、`WebView.addJavascriptInterface` 等高危交互调用。
  * 需注意的是，该 APK 的 `AndroidManifest.xml` 中**并未声明** `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 组件（属于无无障碍服务声明的木马化通讯客户端窃密架构）；DEX 中虽检索到 `findAccessibilityNodeInfosByText`（`AccessibilityNodeInfo` 相关引用），但其实际运行期用途尚待动态调试进一步确认。此外，离线解析工具提取的清单权限文本在 `GET_ACCOUNTS` 处存在输出截断，部分后续权限条目依赖多维度交叉提取补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为在野单包实样逆向归档，归属 APT 事件主线：[BadBazaar 与 Moonshine 仿冒社区宗教应用跨平台定向监控](<./[APT] BadBazaar与Moonshine 仿冒社区宗教应用跨平台定向监控.md>)）。
* **真实下载样本**：
  * 来源：MalwareBazaar / Lookout / FBI IC3 关联在野样本（2024-02-26 首次发现）
  * 完整 SHA-256：`9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d`（原文件名 `Messenger.org.apk`）
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BadBazaar_(APT15)_9a88f276ccd1d7e7.apk`
  * 样本总库加密原始包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BadBazaar_(APT15)_9a88f276ccd1_9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.zip`
  * 本地关联样本路径：[9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a88f276ccd1d7e7/9a88f276ccd1d7e77da826cbcebfca128b96d01009795e4cffd7219e8f206e9d.apk)
