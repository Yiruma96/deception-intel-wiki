# [sample] Svpeng 伪装俄语二手平台 Авито 并以“完全安全”俄语 Toast 死循环诱导开启 Google Play 无障碍样本（0c4ec6b4）

* **攻击类型**：密码框诱导 / Android 银行木马无障碍权限强迫诱导与网银覆盖层窃密 · 双品牌错配、“已检查完全安全”俄语 Toast 背书与 `startActivityForResult` 拒权死循环重拉
* **活跃时间与地区**：2019 年 · 面向俄语区移动用户（桌面伪装俄罗斯二手交易平台 `Авито`） · 原档案未披露单包具体感染量或涉案金额
* **涉事软件与样本**：伪装桌面应用名 `Авито`（`res/values/strings.xml` 字段 `zscgtqby=Авито`）；包名 `com.seoadvice.swentoday`（`277,927` 字节，无壳单 DEX `546,808` 字节）；恶意家族 `Svpeng`；无障碍服务类 `com.idoing.linefirefree.cqnj67u8hc1`（服务显示名 `yvndrmuf=Google Play`，全局通配监听未限定 `packageNames`）；核心类与代码锚点 `bubbleshooter.orig.jlncg46bksq.gizjsbfmvx` / `esanfvgp` / `oadkzhln`、`com.seoadvice.swentoday.n0m2ouh1fnl.hgyetujraz`；高危权限与组件命中 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`AccessibilityNodeInfo`、`AccessibilityService`（Manifest 共声明 19 项权限）；SHA-256 `0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_0c4ec6b4a8e9674b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以俄罗斯高频二手平台 Авито 伪装诱装

* **行为序列与强迫交互**：
  1. 攻击者将外层桌面应用名称伪装为俄罗斯高频生活与二手交易平台 `Авито`（Avito），对应包名为 `com.seoadvice.swentoday`，诱使目标用户下载并侧载安装。
  2. 在内部资源配置中，样本同时预置了两套相互割裂的品牌名称：`zscgtqby=Авито` 用于桌面与初始权限申请，而 `yvndrmuf=Google Play` 则用于系统无障碍设置列表中的服务命名，且刻意留空无障碍描述文本。
* **真实诱骗原话 / 界面文案**：原文未披露应用外部分发渠道话术。

#### 阶段 2：借系统权限总览页先置收割短信、联系人与电话权限

* **行为序列与强迫交互**：
  1. 启动应用后，系统权限页优先以 `Авито` 名义请求 `SMS`、`Contacts` 与 `Phone` 三项敏感权限，且仅设 `Cancel` 与 `Continue` 操作项，无任何拒绝理由说明。
  2. 随后桌面触发旧版 Android 兼容性警告框，用户关闭后即进入由 `startActivityForResult` 驱动的后台静默跳转链路，开始向系统无障碍列表引流。
* **真实诱骗原话 / 界面文案**：

> **【系统权限总览页与兼容提示界面文字】**
> * `"Choose what to allow Авито to access"`（选择允许 Авито 访问的内容）—— 列出 `"SMS (send and view SMS messages)"`、`"Contacts (access your contacts)"`、`"Phone (make and manage phone calls)"`
> * `"Авито — This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Авито——此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 2 实景（本样本实测）：系统权限页以 Авито 名义请求短信、联系人与电话权限](../../../../assets/samples/android/0c4ec6b4a8e9_raw_frame.png)

#### 阶段 3：弹出“已检查完全安全”俄语 Toast 诱导开启 Google Play 无障碍并陷入拒权死循环

* **行为序列与强迫交互**：
  1. 入口权限向导弹出俄语 `Toast` 提示，一方面谎称应用已通过安全检查且“完全安全”，另一方面宣称应用运行必须开启 `Google Play`，指引用户在随即打开的系统无障碍列表中找到并启用名为 `Google Play` 的服务。
  2. 在系统无障碍详情页中，该服务显示为 `Google Play`（`"No description provided."`）；点击开关后，系统弹出高危授权对话框询问是否允许 `Google Play` 完全控制设备。
  3. 经真机多步状态流转实测（6 节点 / 8 边），当用户点击 `Deny` 拒绝授权并返回列表时，恶意程序在 2 秒内即通过 `startActivityForResult` 回调重新拉起系统无障碍设置页（`RELAUNCHED_A11Y_SETTINGS`），反复胁迫直至用户开启。
* **真实诱骗原话 / 界面文案**：

> **【样本实提俄语 `Toast` 诱导与虚假安全背书原文】**
> * `"Для работы приложения требуется включенный: Google Play — найдите его в этом меню и включите!"`（为使应用正常运行，需要开启：Google Play —— 请在此菜单中找到它并开启！）
> * `"Приложение проверено и является полностью безопасным! Выполнить запуск?"`（应用已通过检查且完全安全！是否执行启动？）
>
> **【伪造无障碍服务与系统授权弹窗界面文字】**
> * 系统无障碍详情页：`"Use Google Play"` / `"No description provided."`（未提供说明）
> * 系统高危授权弹窗：`"Allow Google Play to have full control of your device?"`（允许 Google Play 完全控制您的设备吗？）—— `"View and control screen"` / `"View and perform actions"`

![阶段 3 实景（本样本实测）：真机 11 步流转记录冒充 Google Play 跳转系统无障碍列表、弹出完全控制授权框以及点击 Deny 后立即重拉设置页的过程](../../../../assets/samples/android/0c4ec6b4a8e9_utg_storyboard.png)

#### 阶段 4：利用全局无障碍监听、悬浮窗与短信权限实施网银覆盖窃密

* **行为序列与强迫交互**：
  1. 该无障碍服务（`com.idoing.linefirefree.cqnj67u8hc1`）声明 `canRetrieveWindowContent=True` 且未限定 `packageNames`，一旦获权即可对全机前台窗口执行通配监控。
  2. 结合 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、`BIND_DEVICE_ADMIN` 防卸载能力以及短信收发读取权限，木马可在目标移动金融应用切入前台时注入高仿俄语网银 WebView 覆盖层窃取登录凭据与银行卡信息，并静默截获短信一次性验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本包内嵌网银覆盖层的逐字文本；同序列俄语网银 WebView 覆盖层（非本样本自身 UI）常见引导话术示例如下：

> **【同序列俄语网银 WebView 覆盖层实景参照文案（非本样本自身界面）】**
> * `"Сбербанк Онлайн"` / `"Для доступа к счетам и картам зарегистрируйте свой телефон."`（为访问账户和银行卡，请注册您的手机。）
> * `"ВОЙТИ В СБЕРБАНК ОНЛАЙН"`（登录 Сбербанк Онлайн） / `"ЗАРЕГИСТРИРОВАТЬСЯ"`（注册） / `"Убедитесь, что у Вас подключена услуга "Мобильный банк""`（请确保您已开通“手机银行”服务）

![阶段 4 实景（同序列俄语网银覆盖层参照，非本样本自身 UI）：高仿 Сбербанк Онлайн 的 WebView 登录凭据诱导覆盖层示例](../../../../assets/samples/android/9d767c415993_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳包体与权限组合**：标准未加壳 APK（`277,927` 字节），含 1 个未加壳 DEX（`546,808` 字节，无商用加壳特征），`AndroidManifest.xml` 声明 19 项权限，共现高危权限包括 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`。
* **无障碍能力位与代码锚点**：
  * 无障碍服务类：`com.idoing.linefirefree.cqnj67u8hc1`，静态能力位配置为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`（全局通配）。
  * 关键代码包/类锚点：`bubbleshooter.orig.jlncg46bksq.gizjsbfmvx` / `esanfvgp` / `oadkzhln`，以及 `com.seoadvice.swentoday.n0m2ouh1fnl.hgyetujraz`。
  * `res/values/strings.xml` 双品牌混淆映射：`yvndrmuf=Google Play`、`zscgtqby=Авито`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本与真机交互实测整理的分析档案，关联母事件 `wiki/[密码框诱导] Credential Phishing/[事件] Svpeng劫持移动金融与Google界面窃卡并弹出假执法勒索锁屏.md`）。
* **真实下载样本**：
  * SHA-256：`0c4ec6b4a8e9674bf7af120b767477fdc460753eda860a73b270d08ff9b0c841`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Svpeng_0c4ec6b4a8e9674b.apk`
