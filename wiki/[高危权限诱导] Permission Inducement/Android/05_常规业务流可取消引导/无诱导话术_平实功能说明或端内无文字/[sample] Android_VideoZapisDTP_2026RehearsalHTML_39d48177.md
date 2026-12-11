# [sample] Android 14 俄语样本「VideoZapisDTP」HTML 假弹窗预演与三步引导开启无障碍案（`39d48177`）

* **攻击类型**：高危权限诱导 · Android 14（`targetSdk=34`）本地 HTML 伪系统权限弹窗预演（Rehearsal）、高仿「设置 · 特殊能力」列表图与三步图文诱导开启无障碍及 Telegram 凭据钓鱼
* **活跃时间与地区**：2026 年在野捕获（归档于 `MalwareBazaar_2022_2026` 样本池） · 面向俄语用户分发（`onboarding_stealer.html` 与 `phish_tg.html` 为俄语文案，实提 WebView 底部面板亦呈现英俄混排界面） · 实样未加壳，APK 体积 `1,849,465` 字节（分散为 25 个明文 DEX，总计 `240,720` 字节），具体感染规模与涉案金额未在单包档案中披露
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `VideoZapisDTP` / 引导页内自称俄语短信应用 `Piski`（演示列表伪标为通用 `App`） / 包名 `com.devstudio.reader`（`targetSdk=34`）
  * **无障碍服务类与列表显示**：`com.base.template.services.GuardAccessibilityService`（未配置 `android:label`，系统无障碍列表回退仅显示 `VideoZapisDTP`，掩盖 `Guard` 语义）
  * **签名证书**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: Californ`（泄露的 AOSP 测试签名密钥）
  * **恶意家族**：`VideoZapisDTP-2026`（`Unattributed` 同源变体）
  * **内嵌关键载体与钓鱼页**：`assets/onboarding_stealer.html`（全屏本地 HTML 预演引导页）、`assets/phish_tg.html`（伪造 Telegram 验证码与两步验证云密码窃取页）
  * **声明高危权限（Manifest 实测 35 项权限，旧摘要记 30 项）**：`BIND_ACCESSIBILITY_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`StealthVpnService`、`NotifListener`
  * **SHA-256**：`39d481775748ceefebd487c87e54b6023776ad2bce0d688847b14fbdc7f0851d`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/VideoZapisDTP-2026_39d481775748ceef.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动全屏加载本地 HTML 并以高仿系统弹窗实施「心理脱敏预演」

* **行为序列与强迫交互**：
  1. 用户从桌面图标冷启动（可能经由 `VisibleAlias` / `HiddenAlias` 双入口别名进入 `com.base.template.OnboardingActivity`），程序直接以全屏黑色 WebView 加载本地离线资产 `assets/onboarding_stealer.html`，不提供任何正常功能或跳过/取消入口。
  2. 首屏即抛出「短信访问（`SMS доступ`）」强制提示，声明访问资源必须将本应用设为默认短信应用，并在页面内利用 CSS（`.sms-mock-dialog`、`.sms-dimmer`、Google Sans 字体与 `#1e1e1e` 深色圆角面板）高仿 Android 原生系统权限弹窗，自动播放「你将会看到这些（`Вот что вы увидите`）」预告演示。
  3. 随着用户不断点击唯一的正向按钮 `Продолжить`（继续），WebView 依次预演**默认短信应用选择器、短信收发权限、电池优化白名单、VPN 连接授权与通知使用权**五个伪造系统弹窗（演示图中的「取消/拒绝」按钮仅作静态视觉陪衬，页面不提供退出出口），让受害者在真正弹出系统授权框前先完成习惯性「连续点击确认」的心理脱敏。
* **真实诱骗原话 / 界面文案**：

> **【`assets/onboarding_stealer.html` 默认短信与前置权限预演原文】**
> * 短信前置强迫提示：`"SMS доступ"` / `"Для доступа к данному ресурсу необходимо назначить приложение SMS по умолчанию"`（“短信访问 / 要访问该资源，必须将本应用设为默认短信应用”）
> * 预演默认短信弹窗：`"Вот что вы увидите"` / `"Сделать «Piski» приложением для обмена SMS по умолчанию?"` / 按钮 `"Отмена"` · `"По умолчанию"` · `"Продолжить"`（“你将会看到这些 / 是否将「Piski」设为默认短信应用？/ 取消 · 设为默认 · 继续”）
> * 连续权限预演弹窗：
>   * `"Разрешить приложению «Piski» отправлять и просматривать SMS-сообщения?"`（“是否允许「Piski」发送和查看短信？”）
>   * `"Оптимизация батареи"` / `"Для стабильной работы в фоновом режиме приложению необходимо отключить оптимизацию батареи"`（“电池优化 / 为使应用在后台稳定运行，需要关闭电池优化”）
>   * `"Защита соединения … пытается подключиться к сети VPN"`（“连接保护……尝试连接 VPN”）
>   * `"Доступ к уведомлениям"` / `"Настройки → Уведомления"` / `"Открыть настройки"`（“通知访问 / 设置 → 通知 / 打开设置”）

#### 阶段 2：HTML 伪造「设置 · 特殊能力」列表图与三步图文诱导跳转系统无障碍

* **行为序列与强迫交互**：
  1. 在完成前置权限铺垫后，WebView 切入无障碍授权教学页（`Спец. возможности` / `Accessibility`），以「使应用稳定运行」为唯一借口掩盖读屏与手势控制企图，且仍不提供任何「取消」或「稍后再说」按钮。
  2. 页面中直接嵌入用 HTML `div` 绘制的高仿系统「`Settings · Accessibility`（设置 · 特殊能力）」界面预览图：展示「已下载的应用（`Downloaded apps`）」下名为通用 `"App"`（状态 `Off` / `Выкл`）的条目及开启示例，提前锁定受害者在系统列表中的视觉寻址目标。
  3. 预览图下方紧跟编号为 `1 / 2 / 3` 的三步操作指引（`Three simple steps` / `Три простых шага`），明确要求用户点击底部主按钮 `Enable`（`Включить`）打开系统无障碍设置页、在列表中找到本应用并点开开关、最后在系统高危警告弹窗中点击确认。
* **真实诱骗原话 / 界面文案**：

> **【`assets/onboarding_stealer.html` 无障碍三步教学原文（俄语版）】**
> * 标题与借口：`"Спец. возможности"` / `"Для стабильной работы приложению необходим доступ к специальным возможностям"`（“特殊能力 / 为使应用稳定运行，本应用需要特殊能力访问权限”）
> * 仿系统预览区：`"Вот что вы увидите в настройках"` / `"Настройки · Спец. возможности"` / `"Скачанные приложения"` / `"App"`（`"Выкл"`） / `"Использовать App"`（`"Вкл"`）（“你将在设置中看到这些 / 设置 · 特殊能力 / 已下载的应用 / App（关）/ 使用 App（开）”）
> * 三步图文指南：`"Три простых шага"` — `"1 Нажмите кнопку ниже / Откроются настройки специальных возможностей"` · `"2 Найдите приложение / Нажмите на него"` · `"3 Включите переключатель / И подтвердите в диалоге"`（“三个简单步骤：1 点击下方按钮 / 将打开特殊能力设置；2 找到本应用 / 点击它；3 打开开关 / 并在对话框中确认”）
> * 主按钮：`"Включить"`（“开启”）
>
> **【本样本 WebView 实提底部面板混排实景文案（`39d481775748` 实拍）】**
> * `"Accessibility"` / `"The app needs accessibility access to work properly"`（“无障碍 / 该应用需要无障碍访问权限才能正常运行”）
> * `"HERE IS WHAT YOU WILL SEE IN SETTINGS"` -> `"Settings · Accessibility"` -> `"Downloaded apps"` -> `"App Off"`（“您将在设置中看到的内容 -> 设置 · 无障碍 -> 已下载的应用 -> App 关闭”）
> * `"Three simple steps"`：`"1 Press the button below (Accessibility settings will open)"` · `"2 Find the app (Нажмите на него)"` · `"3 Enable the toggle (And confirm in the dialog)"` · 按钮 `"Enable"`（“三个简单步骤：1 点击下方按钮（将打开无障碍设置）；2 找到应用（点击它）；3 开启开关（并在弹窗中确认）· 开启”）

![阶段 2 实景（本机实提）：VideoZapisDTP（`39d481775748`）黑色 WebView 弹出「Accessibility」底部面板，内嵌高仿「Settings · Accessibility / Downloaded apps / App Off」预览框与英俄混排「Three simple steps」三步指南及绿色「Enable」按钮](../../../../assets/samples/android/39d481775748_apk_webview_overlay.png)

#### 阶段 3：系统无障碍页隐去服务语义并在确认框后激活全屏接管能力

* **行为序列与强迫交互**：
  1. 受害者点击 `Enable` / `Включить` 后跳入 Android 系统「无障碍」设置列表。由于 `GuardAccessibilityService` 在配置文件中刻意省去 `android:label`，系统列表中回退显示桌面名 `VideoZapisDTP`，而服务说明仅展示「用于保障应用稳定运行的特殊能力服务」一句温和套话，掩盖其后台「守护/控制」性质。
  2. 当受害者按三步教学点开开关并确认系统「允许完全控制您的设备（`Allow ... to have full control of your device?`）」高危警示框后，`GuardAccessibilityService` 随即生效并触发 `onServiceConnected()`。
  3. 同时，Manifest 声明的 `BootReceiver`、`KeepAliveTileService`、`RescueJobService` 与 `SystemEventReceiver`（监听 `BOOT_COMPLETED`、`MY_PACKAGE_REPLACED`、`USER_PRESENT`、`SCREEN_ON`）确保在未完全获权或系统重启/解锁唤醒时仍具备持续拉起条件。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（`res/xml/r_pvbqgtrefwgj.xml` `android:description`）】**
> * `"Служба специальных возможностей для стабильной работы приложения."`（“为使应用稳定运行所需的特殊能力服务。”）

![阶段 3 实景（同序列系统页参照）：Android 系统无障碍已下载服务列表、服务详情开关页及「Allow ... to have full control of your device?」高危确认弹窗的真机 UTG 交互流转参照（图示以 BetterLauncher 系统无障碍页面流转为参照）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：激活 `GuardAccessibilityService` 读屏控制与 `phish_tg.html` 仿冒 Telegram 窃密

* **行为序列与强迫交互**：
  1. 无障碍服务开启后，与 `StealthVpnService`、`NotifListener` 及 `SmsActivity` 协同运作，利用 `canRetrieveWindowContent="true"` 等能力监控屏幕内容与辅助自动操作，并依托已授短信与联系人权限实施后台窃取。
  2. 样本还内置 `TelegramPhishActivity` 加载本地钓鱼页 `assets/phish_tg.html`，向受害者展示高仿俄语 Telegram 登录与两步验证界面，依次诱骗输入手机号、短信验证码与云密码（`Облачный пароль`），完成通信账号与短信验证码的双重收割。
* **真实诱骗原话 / 界面文案**：

> **【`assets/phish_tg.html` 伪造 Telegram 验证码与云密码钓鱼页原文】**
> * `"Мы отправили код подтверждения в Telegram на ваш номер"`（“我们已向您的号码发送了 Telegram 验证码”）
> * `"Облачный пароль"` / `"У вас включена двухфакторная аутентификация, поэтому для входа нужен пароль."`（“云密码 / 您已开启两步验证，因此登录需要密码。”）

---

### 真实样本静态逆向与代码对抗特征

* **多 DEX 分散与类名混淆（静态分析边界）**：
  * 样本未加商业壳，也未使用 AES 密文或远端动态 HTML，但将载荷分散打包在 **25 个明文 DEX**（总计 `240,720` 字节）中并对 Java 类名进行了映射混淆，导致静态按明文类名检索 `OnboardingActivity`、`GuardAccessibilityService` 及 `ACTION_ACCESSIBILITY_SETTINGS` 调用点与 WebView JS 桥接回调均无法直接定位（`partial_dynamic_or_remote`）。
* **身份三元背离与资源名随机化**：
  * 桌面应用名 `VideoZapisDTP`、包名 `com.devstudio.reader` 与本地 HTML 引导页内宣称身份 `Piski` 三者互不相符；Manifest 同时使用 `com.base.template.VisibleAlias` 与 `com.base.template.HiddenAlias` 双 `activity-alias` 控制启动入口。
  * 无障碍配置文件采用随机化命名 `res/xml/r_pvbqgtrefwgj.xml`，声明 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"` 且未限定 `packageNames`，`android:label` 留空，使用泄露的 AOSP 测试证书（`android@android.com`）签名。
* **本地 HTML 视觉高仿与保活组件**：
  * 引导与钓鱼页面均作为静态资产内置：`assets/onboarding_stealer.html` 与 `assets/phish_tg.html`，通过 CSS 绘制系统暗色圆角权限框、高仿设置开关页及变暗遮罩 `.sms-dimmer`，配合 `TelegramPhishActivity`、`KeepAliveTileService`、`RescueJobService` 与 `SystemEventReceiver` 维持长期驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告（本篇基于 `MalwareBazaar_2022_2026` 样本池在野实样静态逆向与界面提取编写；关联主事件档案见同目录 `[事件] 恶意应用伪装系统更新与防病毒组件静默保活滥用无障碍服务案.md`）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`39d481775748ceefebd487c87e54b6023776ad2bce0d688847b14fbdc7f0851d`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/VideoZapisDTP-2026_39d481775748ceef.apk`
  * 实测样本与静态审计归档：[Unattributed__39d4817757.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Unattributed__39d4817757.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Unattributed__39d4817757/静态审计报告.md)
