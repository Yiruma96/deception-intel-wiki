# [sample] Android TrickMo 伪装 Google services 全空证书无图标窃 PIN 银行木马样本（b80c00bc：抄袭官方描述与 ZIP 加密资产释放）

* **攻击类型**：Android 银行覆盖层木马与设备锁屏 PIN 窃密（`TrickMo` 家族 · 伪装 `Google services` 抄袭 Google Play 服务官方无障碍描述 + 伪造 `isAccessibilityTool="true"` + 全空字段 X.509 证书 + 无桌面图标全隐身架构 + 黑屏窃取锁屏 PIN 与网银凭据）
* **活跃时间与地区**：2025 年活跃 · 载荷内嵌入多国/地区旗帜图标资源（如 `flag_TW.png`、`flag_UK.png`、`flag_UA.png`、`flag_TZ.png`、`flag_tj.png`）及多语种 Google Play 服务提示模板（本档案为单体在野 APK 静态逆向实样，未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`Google services`（应用信息页与系统无障碍服务列表均显示 `Google services`，但桌面彻底无启动图标）
  * 包名与基础信息：`orkei.ti981.pay`（`targetSdkVersion` 31，体积 `9,244,362` 字节；含壳 `Application` `com.dad.acquire.Rthingworld`，53 个 `assets/` 条目在 ZIP 层置加密标志 `flag_bits & 0x1`）
  * 恶意家族：`TrickMo`
  * 签名证书主体：`Common Name: , Organizational Unit: , Organization: , Locality: , State/Province: , Country: `（全部 6 个 DN 字段完全留空的异常 X.509 证书）
  * 无障碍服务组件：`orkei.ti981.pay.ZNmNNvl7NO`（配置 `res/xml/accessibilityservice.xml`：`isAccessibilityTool="true"`、`accessibilityEventTypes="0xFFFFFFFF"`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`、`canRequestFilterKeyEvents="true"`，监听范围全局通配）
  * 高危权限与内置能力：`AndroidManifest.xml` 实测声明 52 项 `android.permission.*`（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`CALL_PHONE`、`CAMERA`、`DISABLE_KEYGUARD`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等）；DEX 命中 `keyguard_pin_check`、`screen_brightness_zero`、`webview_js_interface` 原语；并发集成设备管理（`res/xml/device_admin.xml`）、通知监听 `gX2k3Fx`、输入法 `SoftKeyboardService`（`res/xml/method.xml`）、`VpnService` 与 FCM `PushService`
  * 样本哈希与本地归档：`SHA-256: b80c00bc987ea9acacec57eeaf299421da8e083f611084816bf0c015c7088ded`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_b80c00bc98.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__b80c00bc98.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无桌面图标全隐身部署与加密 `assets` 载荷落地

* **行为序列与强迫交互**：
  1. 样本以与 Google 官方毫不相干的支付风格包名 `orkei.ti981.pay` 分发，但其签名证书的 6 个主题字段（`CN/OU/O/L/ST/C`）全部留空。
  2. `AndroidManifest.xml` 中不声明任何 `MAIN` / `LAUNCHER` 入口（桌面彻底无图标），且全部 `orkei.ti981.pay.*` `Activity` 均设置 `excludeFromRecents="true"`、`noHistory="true"` 与空 `taskAffinity`，另预置 `enabled="false"` 的备用活动 `dZ9jgilhHwzgNQKEdtB` 供远程动态启用；进程需由导出 `Activity` `orkei.ti981.pay.mNGrwzrxXIO9Azr`、`StubActivity` 或 FCM `PushService` 唤醒。
  3. 进程拉起时，`com.dad.acquire.Rthingworld.attachBaseContext()` 通过 `getDir()` 创建私有目录，并调用 `Rthingworld.yellowjob()` 从 `assets/` 读取 53 个在 ZIP 层置加密标志（`flag_bits & 0x1`）的资产（包含 829 KB 的 `assets/www/index.html`、5.4 MB 的 `assets/EDcb.json`、`assets/clicker.json`、`assets/googleinfo.txt`、`assets/data.json` 及 `assets/1165.js`–`1173.js`）解密释放至私有目录。
* **真实诱骗原话 / 界面文案**：本阶段为无桌面图标的静默唤醒与加密资产释放，仅在应用信息页及资源内展示伪装名称与系统级提示。

> **【应用名称与 GMS 故障恐吓资源串（`resources.arsc`）】**
> * `"Google services"`（Google 服务）
> * `"Enable Google Play services"`（启用 Google Play 服务）
> * `"%1$s won't work unless you enable Google Play services."`（%1$s 无法运行，除非你启用 Google Play 服务。）
> * `"%1$s won't run without Google Play services, which are missing from your device."`（%1$s 无法运行，因为设备缺少 Google Play 服务。）

#### 阶段 2：私有目录 WebView 引导页释放与跳转诱导

* **行为序列与强迫交互**：
  1. 加密资产释放完成后，宿主组件通过 `WebView` 加载释放到应用私有目录中的本地页面 `assets/www/index.html`（配套 `assets/www/inject.js` 与多段 JS 脚本）呈现诱导说明。
  2. 由于 `assets/www/index.html` 在 ZIP 层被加密标志保护且静态 DEX 经大量无意义算术花指令混淆（`classes.dex` 中完全不存在 `ACTION_ACCESSIBILITY_SETTINGS` 字符串与无障碍实现类 `ZNmNNvl7NO`），页面加载与跳转系统无障碍设置的触发完全由运行期解密释放后的逻辑动态拼接执行。
  3. 样本同时声明了 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，具备在跳转设置前后叠加引导遮罩层或强迫指引控件的能力。
* **真实诱骗原话 / 界面文案**：引导正文 `assets/www/index.html` 处于 ZIP 层加密保护状态，静态阶段无法直接读取该 WebView 内的逐字文案。

#### 阶段 3：抄袭 Google Play 服务官方说明与伪造 `isAccessibilityTool`

* **行为序列与强迫交互**：
  1. 受害者被引导至系统“无障碍 → 已下载的服务”设置页后，将看到服务名称为 `"Google services"`（资源 `@7F0E001C`）的条目。
  2. 为打消受害者疑虑，木马在 `res/xml/accessibilityservice.xml` 中将 `android:description`（资源 `@7F0E001B`）原封不动抄袭正版 Google Play 服务的官方功能说明（强调“Google 服务身份认证、联系人同步、隐私设置与低功耗定位、加快离线搜索”），以此掩盖其实际申请的 `0xFFFFFFFF` 全事件监听、读屏、模拟点击与截屏权限。
  3. 同时，配置显式声明 `android:isAccessibilityTool="true"`，企图在系统中伪装成合法无障碍辅助工具以削弱高危权限警告提示。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项伪装名称与抄袭自 Google 官方的功能描述（`@7F0E001C` & `@7F0E001B`）】**
> * `"Google services"`（系统无障碍列表服务名）
> * `"This component provides core functionality like authentication to your Google services, synchronized contacts, access to all the latest user privacy settings, and higher quality, lower-powered location based services. Google play services also enhances your app experience. It speeds up offline searches, provides more immersive maps, and improves gaming experiences."`（本组件提供核心功能，例如 Google 服务身份认证、联系人同步、访问最新的用户隐私设置，以及更高质量、更低功耗的基于位置的服务。Google Play 服务还会提升您的应用体验：加快离线搜索、提供更沉浸的地图与更好的游戏体验。）

#### 阶段 4：黑屏掩护、锁屏 PIN 窃取与网银覆盖盗刷

* **行为序列与强迫交互**：
  1. 受害者启用无障碍服务 `orkei.ti981.pay.ZNmNNvl7NO` 后，运行期释放的载荷立即获得全量读屏、手势点击与截屏能力。
  2. 根据 DEX 明文原语命中，木马集成 `KeyguardManager` 锁屏检测与 PIN 窃取逻辑（`keyguard_pin_check`）、屏幕亮度调零黑屏掩护（`screen_brightness_zero`）以及 `WebView` JS 桥接接口（`webview_js_interface`），并可联动设备管理员权限（`wipe-data`、`reset-password`、`disable-camera`）、自定义输入法 `SoftKeyboardService`、通知监听 `gX2k3Fx`、`VpnService` 及默认短信接管能力。
  3. 在后台黑屏或仿冒锁屏/安全核验界面套取设备锁屏 PIN 码后，木马可在用户打开目标银行应用时弹出高仿 `WebView` 覆盖层窃取网银凭据，并利用截获的短信 OTP 与自动化点击完成资金盗刷。
* **真实诱骗原话 / 界面文案**：锁屏 PIN 伪造界面与银行覆盖层具体文字由运行期加密资产及远端指令动态加载，静态未明文披露该界面独立话术。

![阶段 4 实景（同序列真机参照）：无障碍获权后触发的挂锁安全引导与口令/PIN 强制输入流转对照（来自 Hawkshaw 样本实采 UTG：展示隐私授权后连续跳转挂锁图标引导页与数字/口令输入界面，用于对照说明本样本获权后结合 `KeyguardManager` 与 `screenBrightness=0` 弹出伪锁屏/安全校验页窃取解锁 PIN 码的交互形态）](../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **全空字段签名证书与无图标隐身架构**：
  * 签名证书 X.509 `Subject` 全部 6 个字段（`CN/OU/O/L/ST/C`）完全为空，却以 `Google services` 名义抄袭 Google Play 官方文案；`AndroidManifest.xml` 无任何 `MAIN`/`LAUNCHER` 入口，所有 `Activity` 均带 `excludeFromRecents="true"`、`noHistory="true"` 与空 `taskAffinity`，并设有 `enabled="false"` 的备用活动 `dZ9jgilhHwzgNQKEdtB`。
* **花指令混淆与 ZIP 加密标志对抗**：
  * `classes.dex` 充斥大量无意义算术花指令，核心无障碍服务类 `orkei.ti981.pay.ZNmNNvl7NO` 在明文 DEX 中完全缺失（全库仅在 `Rthingworld.onCreate` 出现 1 处 `"orkei.ti981.pay.OJICKFuNSkxW"` 字符串），且不含 `ACTION_ACCESSIBILITY_SETTINGS` 常量。
  * APK 内 53 个 `assets/` 条目在 ZIP 文件头设置了加密标志（`flag_bits & 0x1`），包含 `assets/www/index.html`（829 KB）、`assets/EDcb.json`（5.4 MB）、`assets/clicker.json`、`assets/googleinfo.txt`、`assets/data.json` 及 `assets/1165.js` 等，运行期由 `com.dad.acquire.Rthingworld.attachBaseContext()` 经 `getDir()` 与 `yellowjob()` 释放到应用私有目录。
* **多模块协同与核心代码锚点**：
  * `com.dad.acquire.Rthingworld#attachBaseContext` / `#yellowjob`：创建私有目录并释放加密 `assets/` 载荷。
  * `res/xml/accessibilityservice.xml` & `AndroidManifest.xml`：声明 `orkei.ti981.pay.ZNmNNvl7NO`（`isAccessibilityTool="true"`、`accessibilityEventTypes="0xFFFFFFFF"`、`canRetrieveWindowContent`、`canPerformGestures`、`canTakeScreenshot`、`canRequestFilterKeyEvents`）。
  * 并行恶意组件：`res/xml/device_admin.xml`（设备管理员锁机与擦除权限）、`gX2k3Fx`（通知监听服务）、`SoftKeyboardService`（`res/xml/method.xml` 键盘记录输入法）、`VpnService` 与 `PushService`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为单体在野 Android APK 样本的静态逆向与取证记录（无新增独立外网网页报道）；关联主事件档案：[[事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] TrickMo变种弹出高仿安卓系统锁屏界面诱骗输入解锁图案与PIN码.md)
* **真实下载样本**：
  * `SHA-256: b80c00bc987ea9acacec57eeaf299421da8e083f611084816bf0c015c7088ded`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_b80c00bc98.apk`
  * 原始样本与静态审计目录：[TrickMo__b80c00bc98.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__b80c00bc98.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__b80c00bc98/静态审计报告.md)
