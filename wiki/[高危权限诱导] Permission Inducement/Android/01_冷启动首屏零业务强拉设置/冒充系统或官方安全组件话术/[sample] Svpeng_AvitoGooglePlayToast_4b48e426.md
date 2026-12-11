# [sample] Svpeng 伪装 Avito 无界面权限门串行索权与 Google Play 无障碍死循环样本（4b48e426）

* **攻击类型**：密码框诱导 / Android 银行木马无障碍权限强迫诱导、默认短信劫持与网银覆盖层窃密 · 无界面权限门 Activity 串行索权、10 秒 Toast 引导与 `onActivityResult` 死循环重跳
* **活跃时间与地区**：2019 年（归属 `MalRadar_2014_2021` 数据集） · 面向俄语区与俄罗斯分类信息平台 `Avito` 用户 · 原档案未披露单包具体感染量或涉案金额
* **涉事软件与样本**：伪装桌面应用名 `Avito`；包名 `com.ufotosoft.justshot`（`272,460` 字节，无壳单 DEX `536,860` 字节）；恶意家族 `Svpeng`；宣称伪装品牌 `Avito`（桌面名称）与 `Google Play`（无障碍服务标签）；包名/类名批量伪装特征 `com.gameloft.android.A`；高危权限与组件命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`AccessibilityNodeInfo`、`AccessibilityService`（Manifest 共声明 19 项权限）；SHA-256 `4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_4b48e4268b0befdf.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装俄罗斯分类信息平台 Avito 诱导侧载安装

* **行为序列与强迫交互**：
  1. 攻击者将 `Svpeng` 木马挂载在包名 `com.ufotosoft.justshot` 上，并将桌面显示名称设置为俄罗斯主流分类信息平台 `Avito`，诱骗受害者下载安装。
  2. 样本内部将无障碍服务标签直接冒充为 `Google Play`，同时在 `AndroidManifest.xml` 中刻意缺失 `android:description`，并将包名/类名批量伪造为 `com.gameloft.android.A` 等形态以混淆静态归类。
* **真实诱骗原话 / 界面文案**：原文未披露应用分发落地页具体话术。

#### 阶段 2：无界面权限门串行索取短信、联系人与设备控制权限

* **行为序列与强迫交互**：
  1. 启动后，系统权限页率先以 `Avito` 名义列出 `SMS`、`Contacts`、`Phone` 三项敏感权限并默认开启开关，引导用户点击 `Continue` 放行。
  2. 在应用内部，一个无界面权限门 Activity 串行检查无障碍服务、默认短信应用、设备管理器与悬浮窗四项核心权限的授予状态，一旦缺权即直接发起系统跳转；期间桌面仅短暂出现旧版 Android 兼容性警告框。
* **真实诱骗原话 / 界面文案**：

> **【系统权限总览页与兼容提示界面文字】**
> * `"Choose what to allow Avito to access"`（选择允许 Avito 访问的内容）—— 列出 `"SMS (send and view SMS messages)"`、`"Contacts (access your contacts)"`、`"Phone (make and manage phone calls)"`
> * `"Avito — This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Avito——此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 2 实景（本样本实测）：系统权限页以 Avito 名义请求短信、联系人与电话权限](../../../../assets/samples/android/4b48e4268b0b_raw_frame.png)

#### 阶段 3：10 秒俄语 Toast 指引开启冒名 Google Play 无障碍并陷入拒权死循环

* **行为序列与强迫交互**：
  1. 权限门 Activity 在屏幕上弹出一条持续 10 秒的俄语系统 `Toast` 气泡充当操作指引，同时直接调用 `ACTION_ACCESSIBILITY_SETTINGS` 拉起系统无障碍设置列表。
  2. 系统列表中出现冒名为 `Google Play` 的服务项且详情页显示 `"No description provided."`（未提供说明）；点击开启后，系统弹出高危授权警告询问是否允许 `Google Play` 完全控制设备。
  3. 当用户点击 `Deny` 拒绝授权并返回后，木马在 `onActivityResult` 中检测到权限未生效，立即再次拉起 `ACCESSIBILITY_SETTINGS`（真机实测 `RELAUNCHED_A11Y_SETTINGS`），迫使用户在反复跳转中妥协。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹出 10 秒俄语 `Toast` 气泡指使用户在系统无障碍列表中找到并开启名为 `Google Play` 的服务。
>
> **【伪造无障碍服务与系统授权弹窗界面文字】**
> * 系统无障碍详情页：`"Use Google Play"` / `"No description provided."`（未提供说明）
> * 系统高危授权弹窗：`"Allow Google Play to have full control of your device?"`（允许 Google Play 完全控制您的设备吗？）—— `"View and control screen"` / `"View and perform actions"`

![阶段 3 实景（本样本实测）：真机 12 步交互流转记录从 Avito 基础权限索取到系统无障碍设置诱导开启 Google Play 及拒权后重拉起设置页过程](../../../../assets/samples/android/4b48e4268b0b_utg_storyboard.png)

#### 阶段 4：自动确认默认短信、压制卸载并注入网银 WebView 覆盖层

* **行为序列与强迫交互**：
  1. 受害者一旦开启无障碍服务，木马立即利用自动化点击能力，在后续弹出的“设为默认短信应用”系统对话框中自动确认，从而接管全机短信收发。
  2. 同步激活设备管理器权限压制用户卸载，并在目标银行或支付应用切至前台时压栈渲染高仿俄语网银 WebView 登录覆盖层，协同截获的短信验证码完成账户盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本包内嵌网银覆盖层的逐字文本；同序列俄语网银 WebView 覆盖层（非本样本自身 UI）常见引导话术示例如下：

> **【同序列俄语网银 WebView 覆盖层实景参照文案（非本样本自身界面）】**
> * `"Сбербанк Онлайн"` / `"Для доступа к счетам и картам зарегистрируйте свой телефон."`（为访问账户和银行卡，请注册您的手机。）
> * `"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 Сбербанк Онлайн） / `"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册） / `"Убедитесь, что у Вас подключена услуга "Мобильный банк""`（请确保您已开通“手机银行”服务）

![阶段 4 实景（同序列俄语网银覆盖层参照，非本样本自身 UI）：高仿 Сбербанк Онлайн 的 WebView 登录凭据诱导覆盖层示例](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与权限规模**：标准未加壳 APK（`272,460` 字节），包含 1 个未加壳 DEX（`536,860` 字节，无商用加壳特征），`AndroidManifest.xml` 共声明 19 项权限。
* **无界面权限门与多品牌身份错配**：
  * 桌面名 `Avito`（包名 `com.ufotosoft.justshot`），但无障碍服务标签硬编码为 `Google Play`，包名/类名批量伪装为 `com.gameloft.android.A`，借由“无界面权限门 Activity + 10 秒 `Toast` 气泡”替代自绘引导页面。
  * 无障碍配置中完全缺失 `android:description`，且 `settingsActivity` 指向不存在的模板路径 `com.example.root.myapplication.MainActivity`。
* **高危权限与组件命中**：`AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本与真机交互实测整理的分析档案，原始样本源自 `MalRadar_2014_2021` 数据集，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md`）。
* **真实下载样本**：
  * SHA-256：`4b48e4268b0befdfa3ce11c258d2fdd54096256312b3e31cc217994c30b8d123`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_4b48e4268b0befdf.apk`
