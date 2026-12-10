# [sample] Android Joker 星号伪装安全工具教唆忽略警告与 2.5 秒重跳实样（2019 · 162ee177）

* **攻击类型**：高危权限诱导 · 星号装饰无障碍服务名、假已开启开关卡片、系统说明栏直教忽略隐私警告与 2.5 秒定时器拒权回环（Joker 家族）
* **活跃时间与地区**：2019 年在野捕获（来源：`MalRadar_2014_2021`，关联 CSIS TechBlog 对 Google Play 上 Joker 间谍及付费订阅机器人分析）；具体受害地区与感染量指标未在单包实样中披露
* **涉事软件与样本**：桌面显示名 `Antivirus Security`，无障碍服务列表显示名 `★★Antivirus Security★★`；包名 `com.anti.mysecurity`（`targetSdk=28`，旧统计 `71` 项 / Manifest 实测明文声明 `35` 项权限）；恶意家族 `Joker`；无障碍服务类 `com.bs.common.ui.service.BaseAccessibilityService`；签名证书主题全字段为 `Unknown`；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；SHA-256 `162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a`（体积 `11,785,112` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_162ee177dea9b943.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：欢迎条款铺垫与前置权限索取

* **行为序列与强迫交互**：
  1. 用户点击桌面图标 `Antivirus Security` 启动 `com.bs.antivirus.ui.welcome.WelcomeActivity`，欢迎页以“杀毒安全、保护手机”并默认勾选服务条款与隐私政策建立信任，引导点击绿色 `START`（及 `Accept and continue`）进入主界面 `MainActivity`。
  2. 真机 UTG 实测显示，主界面以红色风险状态（`AT RISK / 2 issues detected`）呈现 `Junk Clean`、`Boost`、`Battery Saver`、`App Manager` 四个工具入口，随即连续弹出系统通讯录与电话拨号权限授权框；点击后续功能后在 `FindActivity` 弹出 `"Warn / Please open this necessary access. / GO SET"` 引导前往系统 `Notification access`（通知使用权）页面，若未开启并返回应用则反复重弹同一警告框。
* **真实诱骗原话 / 界面文案**：

> **【欢迎页条款铺垫文案（`WelcomeActivity`）】**
> * `"Antivirus Security — Protect your phone"`（Antivirus Security — 保护您的手机）
> * `"By clicking START, you agree to our Terms of Service and Privacy Policy. We may use some device information and applications usage behavior to provide a better service You could manage of delete such data at any time in Settings."`（点击 START 即表示您同意我们的服务条款和隐私政策。我们可能会使用部分设备信息和应用使用行为以提供更好的服务，您可随时在设置中管理或删除此类数据。）
> * `"Terms of Service / Accept and continue"`（服务条款 / 接受并继续）
>
> **【应用内警告引导弹窗文案（`FindActivity`）】**
> * 标题：`"Warn"`（警告）
> * 正文：`"Please open this necessary access."`（请开启此必要访问权限。）
> * 按钮：`"GO SET"`（去设置）

![阶段 1 实景（本样本实采）：Antivirus Security 真机 8 帧 UTG——WelcomeActivity 隐私条款诱导点击 START，随后连续请求通讯录与电话权限，并由 FindActivity 反复弹出“Warn / Please open this necessary access. / GO SET”引导进入系统 Notification access 页](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

#### 阶段 2：业务功能触发“假已开启开关”无取消浮层

* **行为序列与强迫交互**：
  1. 用户在 `JunkCleanActivity`（垃圾清理）、`BatterySaverActivity`（电池省电）或 `AppLockFragment`（应用锁）点击功能按钮时，代码调用 `PermissionGuideActivity.a(ctx, new PermissionGuideResourceBean(R$string.permission_guide_accessibility, R$string.accessibility_label))` 拉起底部引导浮层（`res/layout/activity_permission_guide.xml`）。
  2. 浮层展示应用图标、`Antivirus Security` 名称，以及一个 `clickable="false"`、`checked="true"` 且旋转 180°（`rotation=180`）的 `SwitchCompat` 控件配合手指点击指引图（`icon_permission_finger`），在视觉上伪装成系统已开启开关样式。
  3. 浮层无“取消”或“跳过”按钮，整屏点击仅作计数（`fW++`，连续点击两次才 `finish`）或由 `tv_title.postDelayed(new tj(this), 4000L)` 在 4 秒后自动关闭。
* **真实诱骗原话 / 界面文案**：

> **【仿系统开关浮层标题文案（`res/values/strings.xml#permission_guide_accessibility`）】**
> * `"Enable Antivirus to close auto-starting apps."`（启用 Antivirus 以关闭自动启动的应用。）

#### 阶段 3：安全等级红点跳转与系统说明栏“教唆忽略警告”

* **行为序列与强迫交互**：
  1. 在安全等级页 `SecurityLevelActivity` 中，程序通过 `g.c.ev.a()` 结合 `us.i()` 检测无障碍服务尚未开启，于 `"Accessibility"` 列表项旁挂出红色角标施加心理压力；用户点击 `case 4` 项后，`SecurityLevelActivity#b(int, int)` 直接调用 `g.c.us#L(Context)` 无中间用途说明裸跳 `android.settings.ACCESSIBILITY_SETTINGS`。
  2. 系统无障碍服务列表中，服务名以双星号装饰为 `★★Antivirus Security★★` 吸引视觉聚焦；其 `android:description` 声称仅用于关闭自启应用以延长电池续航、绝不收集个人信息，并显式教唆用户“若收到隐私警告请忽略”。
* **真实诱骗原话 / 界面文案**：

> **【安全等级页列表项文案（`SecurityLevelActivity` / `res/values/strings.xml#level_des_accessibility`）】**
> * `"Accessibility — Close auto-starting , battery draining apps in order to extend your battery life."`（无障碍 — 关闭自动启动、耗电的应用以延长电池续航。）
>
> **【系统无障碍服务名称与说明栏文案（`accessibility_label` / `accessibility_service_description`）】**
> * 服务列表显示名：`"★★Antivirus Security★★"`
> * 说明栏正文：`"Enabling this option will help Antivirus shut down applications to extend the life of your battery.\n\n Antivirus uses the accessibility service to optimize your device only. We will never use it to collect your personal information. If you have received a privacy warning, please ignore it."`（启用此选项将帮助 Antivirus 关闭应用以延长电池续航。Antivirus 仅使用无障碍服务优化您的设备。我们绝不会用它收集您的个人信息。如果您收到了隐私警告，请忽略它。）
>
> **【包内备用分步指引文案（`res/values/strings.xml#accessibility_message`，静态未见代码引用）】**
> * `"Scroll to find \"%1$s\" and turn it on"`（滑动找到“%1$s”并打开它）

#### 阶段 4：2.5 秒定时器前台监控与拒权拉回循环

* **行为序列与强迫交互**：
  1. 在 `g.c.us.a(String, Context, int)` 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS` 后，程序经 `handler.post(new ut(i))` → `g.c.ut#run` → `g.c.us#q` 启动 `CountDownTimer(2500L, 500L)`。
  2. 2.5 秒倒计时结束时回调 `g.c.us$1#bS` → `g.c.us#fC()` 静默读取当前前台包名，若仍停留在 `com.android.settings`、`com.miui.securitycenter`、`com.miui.appmanager` 或 `com.android.packageinstaller`，即再次触发跳转分支，在无“稍后再说”降级出口的情况下反复将用户拉回设置页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前台文字提示（由后台定时器静默判定前台包名并触发重跳）。

#### 阶段 5：获权后全局界面读取与模拟点击

* **行为序列与强迫交互**：
  1. 用户开启开关后，系统回调 `com.bs.common.ui.service.BaseAccessibilityService#onServiceConnected`（`eventTypes=4194336`、`flags=1`、`notificationTimeout=200`）。
  2. 清理或加速流程注册 `uu` 节点操作器后进入 `fi()`，利用 `canRetrieveWindowContent="true"` 读取窗口节点并执行 `performAction(16)` 模拟点击，通过 `fj()` 信号量循环推进待处理目标包名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳多 DEX 结构与高敏权限面**：APK 全包 `11,785,112` 字节，含 4 个未加壳 DEX（总计 `15,338,724` 字节），签名证书所有主题字段均为空占位 `Unknown`；`AndroidManifest.xml` 明文声明 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等高敏权限。
* **假开关浮层与无取消倒计时退出**：`PermissionGuideActivity#a(android.os.Bundle)` 加载 `res/layout/activity_permission_guide.xml`，绘制 `checked="true"`、`clickable="false"`、`rotation="180"` 的 `SwitchCompat` 控件并叠加 `icon_permission_finger` 指引图；`PermissionGuideActivity#l(View)` 需整屏点击 `fW >= 2` 次或等待 `tv_title.postDelayed(new tj(this), 4000L)` 超时才会关闭页面。
* **全局监听能力与电池优化说明严重背离**：`res/xml/accessibility_config.xml` 未限定 `packageNames`，直接配置 `typeAllMask`（`eventTypes=4194336`）与 `canRetrieveWindowContent="true"`，具备全系统窗口文本读取与模拟点击能力，与 `android:description` 宣称的“仅用于关闭自启应用省电、绝不收集个人信息”完全不符。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analysis of Joker, a spy & premium subscription bot on Google Play（CSIS TechBlog / MalRadar 原始来源分析）](https://medium.com/csis-techblog/analysis-of-joker-a-spy-premium-subscription-bot-on-googleplay-9ad24f044451)
* **真实下载样本**：
  * `Joker` 实样（SHA-256：`162ee177dea9b94366063de63dffd97f92f7a50e0e429d54fea73dc3a52f1b3a`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_162ee177dea9b943.apk`（另存及静态审计目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Joker__162ee177de/静态审计报告.md`）
