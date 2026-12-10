# [sample] SOVA（`com.help.marine` / `724a5617`）脱壳全明文样本伪装 Chrome 双离线 HTML 教学与助记词/OTP 收割样本剖析

* **攻击类型**：Android 移动银行与加密钱包窃密木马 · 假 Chrome 更新与 `AC_NAME_HERE` 模板化无障碍教学 + 三权自授 + 网银覆盖层/Trust Wallet 助记词爬取/NPCI OTP 提取
* **活跃时间与地区**：2023 年 4 月（MalwareBazaar 首次捕获 `2023-04-05`；自签证书有效期 `2023-04-04` 至 `2023-07-03`） · 覆盖英语、波兰语、法语、土耳其语用户群体，并定向针对俄罗斯 Tinkoff 银行（`com.idamob.tinkoff.android`）及印度 UPI/NPCI 支付体系 · 原文未披露具体发案数量与涉案金额
* **涉事软件与样本**：外显应用名 `Chrome`（部分诱导弹窗中拼作含尾随空格的 `"Chrome "`） | 包名 `com.help.marine`（内部骨架 `com.tapston.burgerking.*`） | `minSdk=24` / `targetSdk=32` / 版本 `7.2 (7)`（内存脱壳全明文 `dump.apk`，`6,570,308` 字节） | 90 天短命自签证书 `CN=ls, OU=ls, O=ls, L=ls, ST=ls, C=ls`（SHA-256：`69:59:8B:59:84:BC:E8:14...`） | 所属恶意家族 `SOVA` | 三大特权组件：`AppAccessibilityService`、`MyAdminReceiver`、`NotificationService` | 声明 44 项权限（含 `SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`REQUEST_INSTALL_PACKAGES`、`INSTALL_PACKAGES`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS` 等） | SHA-256：`724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b` | 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SOVA_724a56172f40_724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SOVA_724a56172f40177d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假 Chrome 更新页启动与尾随空格微混淆伪装

* **行为序列与强迫交互**：
  1. 样本以 `com.help.marine` 包名伪装为 `Chrome`（部分弹窗与字符串资源刻意拼接尾随空格 `"Chrome "` 以规避精确名称比对），使用仅 90 天有效期的自签证书签名。
  2. 受害者启动入口 `LauncherActivity` 后，应用内嵌 WebView 立即渲染本地 452 KB 的高仿 Google Chrome 升级完成页 `assets/chrome.html`（无网络时另配 `assets/nointernet.html` 兜底），宣称浏览器已完成更新并给出 4 步启用「Chrome 服务」的图文操作清单，要求点击 `CONTINUE`。
* **真实诱骗原话 / 界面文案**：

> **【假 Chrome 升级完成页（`assets/chrome.html` 与包内提取画面）】**
> * `"Welcome to Chrome"`（欢迎使用 Chrome）
> * `"Browser updated successfully"`（浏览器已成功更新）
> * `"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“继续”按钮，然后启用 Chrome 服务。）
> * `"1 Open settings / 2 Select Accessibility / 3 Slide the switch to enable / 4 CONTINUE"`（1 打开设置 / 2 选择无障碍 / 3 滑动开关以启用 / 4 继续）
>
> **【尾随空格催权标题与正文（`strings.xml#enable_accessibility_title/message`）】**
> * `"Update app accesses"` / `"Enable access for \"Chrome \""`（更新应用访问权限 / 为“Chrome ”启用访问权限）
> * 波兰语：`"Zaktualizuj dostęp do aplikacji"`（更新应用访问权限）
> * 法语：`"Mise à jour des accès aux applications"`（更新应用访问权限）
> * 土耳其语：`"Uygulama erişimlerini güncelle"`（更新应用访问权限）

![阶段 1 实景（包内提取）：`assets/chrome.html` 假 Chrome 更新成功引导页展示 Chrome 图标、“Browser updated successfully”、三步无障碍开启提示及蓝色 `CONTINUE` 按钮](../../../../assets/samples/android/724a56172f40_apk_webview_overlay.png)

#### 阶段 2：模板化系统设置克隆教学与多语种数据安全恐吓催权

* **行为序列与强迫交互**：
  1. 除 `chrome.html` 外，样本还内置 21 KB 交互式系统设置克隆页 `assets/unique.html`，页面通过箭头链式模拟真实系统无障碍菜单点击路径，并在运行期将模板占位符 `AC_NAME_HERE` 动态替换为当前伪装应用名。
  2. 同时在 `strings.xml` 中部署英、波、法、土四国语言的数据安全恐吓提示，声称必须启用无障碍服务才能“保护您的数据”。
  3. 针对小米 MIUI 设备，额外配置 `miuipopup` 提示语诱导用户放行后台弹出界面权限。
* **真实诱骗原话 / 界面文案**：

> **【可复用系统设置教学模板（`assets/unique.html`）】**
> * `"Get Accessibility"`（获取无障碍权限）
> * `"To work correctly, your application requires Accessibility rights. See how to make them."`（为使应用正常运行，您的应用需要无障碍权限。查看如何开启。）
> * `"View training"`（查看教程）
> * `"Special abilities --> Volume buttons Disabled --> Installed services AC_NAME_HERE Turned off --> Reading the screen --> Speech synthesis"`（特殊功能 --> 音量键 已禁用 --> 已安装的服务 AC_NAME_HERE 已关闭 --> 屏幕朗读 --> 语音合成）
>
> **【四语种强迫开启话术（`strings.xml#str4`）】**
> * 英语：`"Accessibility service must be enabled to protect your data!"`（必须启用无障碍服务以保护您的数据！）
> * 波兰语：`"Usługa dostępności musi być włączona, aby chronić Twoje dane"`（必须启用无障碍服务以保护您的数据）
> * 法语：`"Le service d'accessibilité doit être activé pour protéger vos données."`（必须启用无障碍服务以保护您的数据。）
> * 土耳其语：`"Verilerinizi korumak için erişilebilirlik hizmeti etkinleştirilmelidir"`（必须启用无障碍服务以保护您的数据）
>
> **【MIUI 后台弹窗催权提示（`strings.xml#miuipopup`）】**
> * `"Allow pop-ups"`（允许弹出界面）

#### 阶段 3：冒用微软无障碍诊断描述与三权联锁自授权

* **行为序列与强迫交互**：
  1. 在系统无障碍配置 `res/xml/accessibilityservice.xml` 中，服务描述直接冒用微软官方无障碍检测工具 `Accessibility Insights for Android` 的说明文案以降低用户与系统审视戒心。
  2. 一旦用户开启 `AppAccessibilityService`，木马即借助无障碍手势点击与查找能力，自动授予自身 `DeviceAdminReceiver`（`MyAdminReceiver`，包含锁屏、全局代理与加密存储策略）、`NotificationListenerService`（`NotificationService`）以及默认短信应用角色（`role_sms_default` / `default_sms_change`），完成三权联锁。
* **真实诱骗原话 / 界面文案**：

> **【冒用微软工具的无障碍服务描述（`strings.xml#accessibility_insights_service_description`）】**
> * `"Service allows Accessibility Insights for Android to scan your device for accessibility issues"`（服务允许 Accessibility Insights for Android 扫描您的设备以排查无障碍问题）

#### 阶段 4：银行覆盖层注入、Trust Wallet 助记词爬取与 NPCI OTP 抽取

* **行为序列与强迫交互**：
  1. 无障碍任务引擎 `com.tapston.burgerking.accessibility.engine.tasks` 实时监测前后台应用切换。当受害者打开 Tinkoff 银行（`com.idamob.tinkoff.android`）等金融客户端时，利用 `TYPE_ACCESSIBILITY_OVERLAY` 与 WebView 覆盖层注入全屏账号密码登录框及二次验证采集页。
  2. 当检测到加密钱包 Trust Wallet（`com.wallet.crypto.trustapp.ui.start` / `.wallets`）启动时，直接通过无障碍节点内容读取 API 刮取钱包助记词与密钥信息。
  3. 后台同步监听通知栏与拦截短信，调用内置正则规则文件 `assets/npci/npci_otp_rules.json` 自动抽取 6 至 8 位银行交易密码与动态口令（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发网银覆盖层页面的具体逐字话术；包内 OTP 抽取规则目标关键词为 `"OTP"`、`"one time password"` 与 `"Your Transaction Password"`。

---

### 真实样本静态逆向与代码对抗特征

* **脱壳完整态 DEX 与 15 项高危行为 API**：该样本为内存脱壳全明文态 `dump.apk`（总大小 `6,570,308` 字节，含 2 个未加壳 DEX 合计 `7,951,724` 字节）。DEX 中一次性明文命中 15 项端侧劫持与窃密 API：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`type_accessibility_overlay`、`overlay_settings_jump`、`notif_listener_jump`、`default_sms_change`、`role_sms_default`、`device_admin_lock`、`keyguard_pin_check`、`package_installer_session`、`webview_js_interface`、`dynamic_dex_loader`。
* **无障碍与设备管理器 XML 配置**：`res/xml/accessibilityservice.xml` 配置 `eventTypes=0xFFFFFFFF`、`flags=0x00000017`、`canRetrieveWindowContent=true`、`canPerformGestures=true`；`res/xml/admin.xml` 声明 `<force-lock/>`、`<set-global-proxy/>` 与 `<encrypted-storage/>`。
* **权限杂糅与硬编码目标包名**：Manifest 声明 44 项权限，除 `SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD`、`REQUEST_INSTALL_PACKAGES`、`INSTALL_PACKAGES`、`MediaProjection` 外，还混杂华为应用市场 `GET_COMMON_DATA`、魅族 Push 及茅台商城 `com.moutai.mall.permission.*` 等第三方残余权限噪声；DEX 代码直接硬编码目标包名 `com.idamob.tinkoff.android` 与 `com.wallet.crypto.trustapp.ui.start/.wallets`。
* **本地 HTML 资产与 OTP 规则库**：内嵌 `assets/chrome.html`（`452,247` 字节）、`assets/unique.html`（`21,461` 字节，含动态替换占位符 `AC_NAME_HERE`）、`assets/nointernet.html`（`551` 字节）及 `assets/npci/npci_otp_rules.json`（匹配正则 `\d{6,8}`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本篇基于本地脱壳捕获样本静态逆向归档，关联事件见 [Sova v5 防卸载 Cookie 窃取与勒索加密 Android 银行木马](<./[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md>)）。
* **真实下载样本**：
  * SHA-256：`724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b`
  * 本地样本总库路径（归档压缩包）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SOVA_724a56172f40_724a56172f40177da76242ee169ac336b63d5df85889368d1531f593b658606b.zip`
  * 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SOVA_724a56172f40177d.apk`
