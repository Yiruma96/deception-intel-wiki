# [sample] Mamont 零宽字符混淆俄罗斯银行名并滥用无障碍截屏权限窃密样本剖析

* **攻击类型**：Android 密码框诱导 · 仿冒俄语银行应用名插入 Unicode 零宽字符（`U+200B`）规避静态匹配，结合无障碍静默截屏（`canTakeScreenshot`）与通知监听双路窃取网银凭据及 OTP
* **活跃时间与地区**：2025 年在野捕获（MalwareBazaar）· 面向俄罗斯及俄语区移动网银用户（仿冒「Халва-Совкомбанк」，本地归档实样，未披露具体发案数与涉案金额）
* **涉事软件与样本**：
  * **伪装应用与包名**：包名 `com.ambervault.krymora5839`（`targetSdk=34`，适配 Android 14）；应用名在「Халва-Совкомбанк」字母间插入 12 个不可见零宽空格 `U+200B`（原码 `'\u200bХ\u200bа\u200bл\u200bва\u200b-\u200bСо\u200bв\u200bком\u200bб\u200bа\u200bн\u200bк'`）
  * **恶意家族**：`Mamont`（关联同包名加壳变体 SHA-256 前缀 `5c875925204c`）
  * **核心恶意服务组件**：无障碍服务 `com.ambervault.krymora5839.Tedokudelo`；通知监听服务 `com.ambervault.krymora5839.Maquhonofu`；残留模板引用 `com.example.root.myapplication.MainActivity`
  * **高危权限与 API**：Manifest 声明 35 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`；无障碍配置启用 `canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`
  * **样本哈希与体积**：SHA-256 `169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f`（未加壳单 DEX `1,677,900` 字节）
  * **本地样本路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Mamont_169756ed63e8_169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Mamont_169756ed63e87525.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与侧载分发（Telegram / 钓鱼短信仿冒银行安装包）

* **行为序列与强迫交互**：
  1. 攻击者通过 Telegram 频道、私信或钓鱼短信向俄语区用户投递伪装成知名银行应用「Халва-Совкомбанк」的 `Mamont` 安装包。
  2. 该 APK 在应用名称每个字符之间插入 `U+200B` 零宽空格（共 12 处），在手机桌面与系统设置列表中的视觉显示与正版「Халва-Совкомбанк」完全一致，借此绕过未做不可见字符清洗的品牌关键词检测规则。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体社交/短信投递话术。

#### 阶段 2：运行时权限铺垫与高危双监听授权

* **行为序列与强迫交互**：
  1. 受害者安装并启动该 `targetSdk=34` 的恶意应用后，应用借助假银行安全校验流程引导用户授予短信、联系人、通话记录等基础敏感权限，随后进一步诱导开启无障碍服务（`Tedokudelo`）与通知使用权（`Maquhonofu`）。
  2. 为规避基于常见资源键名（如 `accessibility_service_description`）的检测，样本将所有 ARSC 字符串键与 XML 配置文件名重命名为 12 位随机串（如 `res/xml/r_vtrgjeybcowy.xml`、`r_kumtbzqzamlf`）。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列俄语银行权限请求页参考文案】**
> * `"Choose what to allow Сбербанк to access"`（选择允许 Сбербанк 访问的内容：文件与媒体、短信、联系人、通话记录、日历、电话）
> * 按钮：`"Cancel"`（取消） / `"Continue"`（继续）

![阶段 2 实景（同行为序列俄语银行权限铺垫参照）：系统权限选择页显示仿冒银行名及文件与媒体、短信、联系人、通话记录、日历、电话六项权限开关](../../assets/samples/android/9d767c415993_emu_step1.png)

#### 阶段 3：端内强迫交互与网银登录密码框覆盖

* **行为序列与强迫交互**：
  1. 无障碍服务开启后，木马利用 `PACKAGE_USAGE_STATS` 与无障碍窗口事件监测受害者是否切入目标移动网银客户端。
  2. 一旦触发条件，立即通过 `WebView`（调用 `WebView.addJavascriptInterface`）在目标银行应用上方叠加高仿俄语网银登录钓鱼覆盖层，或通过 `findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText` 与 `getRootInActiveWindow` 抓取输入控件中的账密。
* **真实诱骗原话 / 界面文案**：

> **【同行为序列俄语网银 WebView 覆盖层参考文案】**
> * `"Для доступа к счетам и картам зарегистрируйте свой телефон."`（要访问账户和银行卡，请注册您的手机号码。）
> * `"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 Сбербанк Онлайн）
> * `"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册）
> * `"Убедитесь, что у Вас подключена услуга \"Мобильный банк\""`（请确保您已开通“手机银行”服务）

![阶段 3 实景（同行为序列俄语网银 WebView 覆盖层参照）：高仿俄语移动网银登录钓鱼页面，含注册手机提示与绿色登录按钮](../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

#### 阶段 4：无感截屏、手势操控与 OTP 双路窃取盗刷

* **行为序列与强迫交互**：
  1. 样本在无障碍配置中启用了 Android 11+ 高敏属性 `android:canTakeScreenshot="true"`，可在**不弹出** `MediaProjection` 系统录屏确认弹窗的情况下直接截取网银密码与转账界面；同时 DEX 中也保留 `createScreenCaptureIntent` 与 `createVirtualDisplay` 作为备用截屏通路。
  2. 在受害者输入银行账户与密码后，木马通过 `NotificationListenerService`（`Maquhonofu`）与 `READ_SMS` 双路拦截银行下发的短信或推送动态验证码（OTP），绕过 Android 13+ 对短信权限的收紧限制。
  3. 配合 `canPerformGestures="true"` 与 `dispatchGesture`、`performGlobalAction` 及 `KeyguardManager` 状态控制，实现自动点击确认转账与资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（后台静默拦截与自动操作）。

---

### 真实样本静态逆向与代码对抗特征

* **Unicode 零宽字符逐字插空混淆**：
  * 应用名称原文：`'\u200bХ\u200bа\u200bл\u200bва\u200b-\u200bСо\u200bв\u200bком\u200bб\u200bа\u200bн\u200bк'`，共插入 12 个 `U+200B` 零宽空格，在渲染层无感知却能绕过未规范化 Unicode `Cf` 格式控制符的规则引擎。
* **无障碍 XML 实测配置（`res/xml/r_vtrgjeybcowy.xml`）**：
```xml
<!-- res/xml/r_vtrgjeybcowy.xml -->
<accessibility-service
    android:settingsActivity="com.example.root.myapplication.MainActivity"
    android:accessibilityEventTypes="0x00000860"
    android:accessibilityFeedbackType="0x00000001"
    android:notificationTimeout="100"
    android:accessibilityFlags="0x00000053"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:canTakeScreenshot="true" />
```
* **资源键名随机化与 DEX 高危 API 实测锚点**：
  * ARSC 字符串键全部重命名为类似 `r_kumtbzqzamlf` 的 12 位随机字符串；无障碍配置保留开发模板残留 `com.example.root.myapplication.MainActivity`。
  * DEX（`1,677,900` 字节未加壳）实测命中 9 项核心交互 API：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`KeyguardManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`WebView.addJavascriptInterface`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样独立逆向档案，暂无外部权威网页报告链接（关联事件档案见同目录 `[事件] BTMobRat与Mamont与Coper实测Unicode品牌混淆样本.md`）。
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（本地实测在野样本归档）
  * **完整 SHA-256**：`169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Mamont_169756ed63e8_169756ed63e87525d19a5ee4821198af82b2dd6721494091b4f1fcbea0e5f68f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Mamont_169756ed63e87525.apk`
