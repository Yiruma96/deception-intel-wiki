# [sample] Svpeng 劫持游戏包名伪装 Avito 并以 10 秒俄语 Toast 死循环诱导开启 Google Play 无障碍样本（3317fae9）

* **攻击类型**：密码框诱导 / Android 银行木马无障碍权限强迫诱导与网银 WebView 凭据覆盖层 · 劫持游戏包名、双品牌错配、`10` 秒 Toast 引导与 `onActivityResult` 拒权死循环重拉
* **活跃时间与地区**：2019 年（归属 `MalRadar_2014_2021` 数据集） · 面向俄语区移动用户（桌面伪装俄罗斯分类信息平台 `Авито`） · 原档案未披露单包具体感染量或涉案金额
* **涉事软件与样本**：伪装桌面应用名 `Авито`（Avito）；劫持包名 `com.nanohead.fort.last.world.war.bestActionGame`（`270,294` 字节，无壳单 DEX `533,620` 字节）；恶意家族 `Svpeng`；宣称伪装品牌 `Google Play`（无障碍服务名硬编码为 `Google Play`，实际服务类为 `com.dubocf.skyrusher.vbutkamd9xn`）；高危权限与组件命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`AccessibilityNodeInfo`、`AccessibilityService`（Manifest 共声明 19 项权限）；SHA-256 `3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3317fae9ed06922a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：劫持热门手游包名并伪装俄罗斯平台 Авито 投放

* **行为序列与强迫交互**：
  1. 攻击者将 `Svpeng` 银行木马载荷打包进被劫持的动作手游包名 `com.nanohead.fort.last.world.war.bestActionGame` 中，并将桌面显示名称伪装为俄罗斯本地高频分类信息平台 `Авито`（Avito），诱使受害者侧载安装。
  2. 样本在 `AndroidManifest.xml` 中大量声明短信、联系人与设备管理器等 19 项权限，并将自身无障碍服务 `com.dubocf.skyrusher.vbutkamd9xn` 的显示标签硬编码为 `Google Play`，同时刻意留空 `android:description` 用途说明。
* **真实诱骗原话 / 界面文案**：原文未披露分发落地页具体话术。

#### 阶段 2：冷启动拦截并先置收割短信、联系人与通话权限

* **行为序列与强迫交互**：
  1. 受害者首次点击运行应用后，系统权限总览界面以 `Авито` 名义默认勾选请求 `SMS`、`Contacts` 与 `Phone` 三项敏感权限，页面仅提供 `Cancel` 与 `Continue` 按钮，诱导用户放行基础窃密权限。
  2. 随后桌面弹出旧版 Android 兼容性提示框，样本不渲染任何自有 UI 引导页或教学图文，直接准备切入无障碍权限强制申请链路。
* **真实诱骗原话 / 界面文案**：

> **【系统权限总览页与旧版兼容提示界面文字】**
> * `"Choose what to allow Авито to access"`（选择允许 Авито 访问的内容）—— 列出 `"SMS (send and view SMS messages)"`、`"Contacts (access your contacts)"`、`"Phone (make and manage phone calls)"`
> * `"Авито — This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Авито——此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 2 实景（本样本实测）：系统权限页以 Авито 名义请求短信、联系人与电话权限](../../../../assets/samples/android/3317fae9ed06_raw_frame.png)

#### 阶段 3：以 10 秒俄语 Toast 指引开启冒名 Google Play 无障碍并触发拒权死循环

* **行为序列与强迫交互**：
  1. 样本全程跳过应用内引导页，仅在屏幕弹出一条持续 10 秒的俄语系统 `Toast` 提示，随即直接跳转至 Android 系统无障碍设置列表页。
  2. 在系统无障碍列表中，恶意服务以官方商店名称 `Google Play` 呈现且显示 `"No description provided."`（未提供说明）；用户点击后弹出系统高危授权框询问是否允许 `Google Play` 完全控制设备（查看并控制屏幕、查看并执行操作）。
  3. 若受害者点击 `Deny` 拒绝授权并返回，恶意程序在 `onActivityResult` 回调中检测到无障碍服务仍未开启，立即无限次重新拉起系统无障碍设置页（真机复测结论 `RELAUNCHED_A11Y_SETTINGS`），形成不可取消的强迫开启死循环。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 通过一条冒充 `Google Play` 的俄语 10 秒 `Toast` 提示，要求用户前往系统无障碍菜单中找到名为 `Google Play` 的服务项并将其开启。
>
> **【伪造无障碍服务与系统授权弹窗界面文字】**
> * 系统无障碍详情页：`"Use Google Play"` / `"No description provided."`（未提供说明）
> * 系统高危授权弹窗：`"Allow Google Play to have full control of your device?"`（允许 Google Play 完全控制您的设备吗？）—— `"View and control screen"` / `"View and perform actions"`

![阶段 3 实景（本样本实测）：真机 12 步交互流转记录从 Авито 权限请求到系统无障碍列表开启 Google Play 及拒绝授权后重拉起设置页的死循环过程](../../../../assets/samples/android/3317fae9ed06_utg_storyboard.png)

#### 阶段 4：获取控制权后注入网银 WebView 覆盖层窃密并截获短信

* **行为序列与强迫交互**：
  1. 一旦受害者在死循环压迫下开启名为 `Google Play` 的无障碍服务，木马即获得全局窗口内容读取与界面交互能力，并配合 `BIND_DEVICE_ADMIN` 权限阻碍卸载。
  2. 当检测到受害者打开目标移动金融或银行 App 时，恶意代码利用无障碍与悬浮窗能力压栈渲染高仿俄语网银（如 Сбербанк Онлайн）WebView 登录与绑卡凭据覆盖层，诱骗输入账号密码与银行卡信息，同时借助已获取的 `READ_SMS`、`RECEIVE_SMS` 与 `SEND_SMS` 权限拦截短信验证码完成盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本包内嵌网银覆盖层的逐字文本；同序列俄语网银 WebView 覆盖层（非本样本自身 UI）常见引导话术示例如下：

> **【同序列俄语网银 WebView 覆盖层实景参照文案（非本样本自身界面）】**
> * `"Сбербанк Онлайн"` / `"Для доступа к счетам и картам зарегистрируйте свой телефон."`（为访问账户和银行卡，请注册您的手机。）
> * `"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 Сбербанк Онлайн） / `"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册） / `"Убедитесь, что у Вас подключена услуга "Мобильный банк""`（请确保您已开通“手机银行”服务）

![阶段 4 实景（同序列俄语网银覆盖层参照，非本样本自身 UI）：高仿 Сбербанк Онлайн 的 WebView 登录凭据诱导覆盖层示例](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与多身份错配特征**：
  * 样本为标准未加壳 APK（`270,294` 字节），包含 1 个未加壳 DEX（`533,620` 字节，无商用加壳特征），Manifest 声明 19 项权限。
  * 身份高度伪装与错配：APK 包名劫持游戏 `com.nanohead.fort.last.world.war.bestActionGame`，桌面显示为 `Авито`，而无障碍服务 `com.dubocf.skyrusher.vbutkamd9xn` 的标签却硬编码为 `Google Play`，类中同时出现 `com.google.android.` 前缀伪装。
* **无障碍配置缺陷与模板残留**：
  * 无障碍服务刻意缺失 `android:description`，导致系统列表内不向用户展示任何服务用途说明。
  * `accessibility-service` 配置中直接残留开发模板默认值：`settingsActivity="com.example.root.myapplication.MainActivity"`。
* **高危权限与组件命中**：`AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本与真机交互实测整理的分析档案，原始样本源自 `MalRadar_2014_2021` 数据集，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md`）。
* **真实下载样本**：
  * SHA-256：`3317fae9ed06922a5508689237f44fe3dfb56150b6f8c015fba5deb8525b5fab`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_3317fae9ed06922a.apk`
