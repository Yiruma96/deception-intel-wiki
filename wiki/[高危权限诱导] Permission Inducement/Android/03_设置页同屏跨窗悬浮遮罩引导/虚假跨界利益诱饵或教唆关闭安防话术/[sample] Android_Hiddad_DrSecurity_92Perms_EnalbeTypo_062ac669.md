# [sample] Android Hiddad（Dr. Security）92 项权限与拼写变异“enalbe”压栈引导防卸载样本

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 / 假杀毒清理伪装 / 延时压栈引导与 500ms 轮询逼权 / 拼写变异规避审计与自动强停防卸载）
* **活跃时间与地区**：2018 年在野样本（源自 Trend Micro 2018 年 1 月披露的伪装安全工具恶意软件研究集群）
* **涉事软件与样本**：伪装桌面名与无障碍列表服务名 `Dr. Security` · 包名 `com.clean.antivirus.security`（`targetSdkVersion=22`） · 签名证书 `Common Name: dr security, Organizational Unit: dr. security, Organization: dr, Locality: Losangeles, State/Province: Losangeles, Country: US` · 恶意家族 `Hiddad-Cleaner`（`Hiddad` 家族；与同架构换皮样本 `Easy Cleaner` 共享核心代码但各自使用独立自签证书） · 无障碍服务类 `com.clean.antivirus.security.svc.BatteryOptimizeService` · 核心界面与工具类 `ReviewPermissionsAct`、`StartPageActivity`、`MainActivity`、`GrantPermissonsActivity`、`AccessibilityDialogActivity`、`ns.aeu`、`ns.afu`、`ns.act` · 声明 `92` 项权限（高敏命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`READ_CONTACTS`、`SEND_SMS`、`PROCESS_OUTGOING_CALLS`；无障碍配置 `canRetrieveWindowContent=true`、`isAccessibilityTool=false`；DEX 原语命中 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`notif_listener_jump`、`package_installer_session`、`screen_brightness_zero`、`webview_js_interface`） · SHA-256 `062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-Cleaner_062ac66902344053.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动前置多权限复核、赞助功能捆绑同意与安全风险扫描页

* **行为序列与强迫交互**：
  1. 在真机动态运行序列中，应用首先通过系统权限总览页 `ReviewPermissionsAct` 一次性请求电话（Phone）、文件媒体（Files and media）、通讯录（Contacts）、相机（Camera）、定位（Location）、通话记录（Call logs）、短信（SMS）与身体活动（Physical activity）等敏感权限，引导点击右下角 `Continue` 放行。
  2. 随后进入启动页 `StartPageActivity`，先弹出针对旧版 Android 构建的兼容性警告弹窗（点击 `OK` 关闭），紧接着呈现两条同意复选框，在绑定隐私政策的同时捆绑开启实时防护、自动清理、智能锁、Wifi 优化等包含赞助广告内容的功能模块，点击 `START` 进入主界面。
  3. 主界面 `MainActivity` 呈现大号蓝色背景与橙色圆环警示标识，显示 `RISKY / NEVER SCANNED BEFORE` 与显眼的橙色 `SCAN` 按钮（底部附带 Junk Clean、Phone Boost、Battery Saver、Applock 入口），借安全风险告警推动进入核心授权页面。
* **真实诱骗原话 / 界面文案**：

> **【实测运行期启动与风险扫描主界面文案】**
> * `"Choose what to allow Dr. Security to access"`（选择允许 Dr. Security 访问的内容）
> * `"I agree to Privacy Policy by starting the app"`（启动应用即表示我同意隐私政策）
> * `"I agree to open Realtime Protect,Auto Clean,Smart Lock,Smart Swipe,Call End,Wifi Optimizer(May contain sponsored contents)"`（我同意开启实时防护、自动清理、智能锁、智能划屏、通话结束、Wifi 优化（可能包含赞助内容））
> * `"RISKY"` / `"NEVER SCANNED BEFORE"` / `"SCAN"`（有风险 / 从未扫描过 / 扫描）

![阶段 1 实景（本样本实拍）：Dr. Security（062ac6690234）真机运行流转，依次通过系统权限复核页、旧版兼容警告弹窗、隐私与赞助功能捆绑同意页，进入“RISKY / NEVER SCANNED BEFORE”主扫描页并向内部授权界面流转](../../../../assets/samples/android/062ac6690234_utg_storyboard.png)

#### 阶段 2：“系统优化与手机安全”权限清单页（无跳过出口）

* **行为序列与强迫交互**：
  1. 应用拉起原生权限清单引导页 `GrantPermissonsActivity`（加载 `activity_grant_permission` 布局），在 `onCreate` 中构建三项以“提升安全等级”为名义的权限条目：**无障碍（Accessibility）**、**通知使用情况（Notification usage）** 与 **应用使用情况统计（App with usage）**。
  2. 无障碍列表项将高危的读屏与全局自动化控制权包装为「系统优化与手机安全（System optimization and phone security）」，且页面不提供任何“跳过”或“取消”按钮。
* **真实诱骗原话 / 界面文案**：

> **【权限清单列表项文案（`res/values/strings.xml`）】**
> * `"Accessibility"` / `"System optimization and phone security"`（无障碍 / 系统优化与手机安全）
> * `"Notification usage"` / `"App with usage"`（通知使用情况 / 应用使用情况统计）

#### 阶段 3：跳转设置页、1 秒延时压栈（`enalbe` 拼写变异）与 500ms 轮询逼权

* **行为序列与强迫交互**：
  1. 点击无障碍行后，`GrantPermissonsActivity$4.onClick()` 判断 `!BatteryOptimizeService.a()`，调用 `ns.aeu.a(this, 1588)` 执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1588)`，将用户直接带入系统无障碍列表页。
  2. 跳转同时，代码通过 `postDelayed(..., 1000L)` 在 1 秒后触发 `GrantPermissonsActivity.g()`，启动全屏原生页面 `AccessibilityDialogActivity`（`accessibility_toast_view` 布局）直接压栈覆盖在系统无障碍列表上方，指示用户查找并启用 `Dr. Security`。
  3. 引导文案 `accessibility_desc` 刻意将 `enable` 拼写变异为 **`enalbe`** 以规避安全规则的关键词匹配；而在点击 `App with usage` 条目跳转 `USAGE_ACCESS_SETTINGS` 时，`GrantPermissonsActivity.j()` 通过 `ns.afu.a()` 展示的 `dialog_usage_guide_content` 同样使用拼写变异词 `enalbe`。
  4. 在系统无障碍服务列表中，`Dr. Security` 的 `android:description` 声称无障碍仅用于阻止多余应用重开、延长电池寿命并保证隐私完全安全，甚至**直接教唆用户忽略系统弹出的隐私警告**。
  5. 若用户未完成开启即返回，`GrantPermissonsActivity$3.run()` 启动每 `500 ms` 执行一次的 `Handler` 轮询复查，保持页面滞留并持续催促授权，无任何“稍后再说”退出路径。
* **真实诱骗原话 / 界面文案**：

> **【1 秒延时压栈全屏引导与使用情况引导文案（含 `enalbe` 拼写变异）】**
> * `"Please find and enalbe Dr. Security for system optimization and phone security."`（请找到并启用 Dr. Security，用于系统优化与手机安全。）
> * `"Please find and enalbe Dr. Security for personal information protection."`（请找到并启用 Dr. Security，用于个人信息保护。）
>
> **【系统无障碍列表服务说明（`android:description`，显式教唆忽略隐私警告）】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Dr. Security only in use of optimizing device functionality, we assure you your privacy and personal data is total safe. You can have the privacy warning ignored."`（无障碍可阻止不需要的应用被重新打开，也能延长电池寿命与耐用度。Dr. Security 仅用于优化设备功能，我们保证您的隐私和个人数据完全安全。您可以忽略隐私警告。）

![阶段 3 实景（同序列系统/机制真实界面参照）：在系统设置列表页上方并发叠加引导提示卡片与确认对话框，分散用户对系统权限边界与安全警示的注意力](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后安全等级刷新与 `BatteryOptimizeService` 自动强停防卸载

* **行为序列与强迫交互**：
  1. 一旦 `500 ms` 轮询检测到 `BatteryOptimizeService.a()` 返回已开启，`GrantPermissonsActivity.i()` 即以 `FLAG_ACTIVITY_CLEAR_TOP` 重建清单页，将状态刷新为 `security_level_best` 并继续引导后续权限授权。
  2. 后台名为“电池优化”的无障碍服务 `BatteryOptimizeService` 实则专职监听系统设置包 `com.android.settings` 的 `TYPE_WINDOW_STATE_CHANGED` 窗口变化事件，利用 `createPackageContext` 读取系统本地化 `force_stop` 字符串。
  3. 进入应用详情或强停确认页后，服务通过 `findAccessibilityNodeInfosByText("force stop")` 查找按钮并执行 `performAction(16)` 自动模拟点击，借此强行停止竞品/安全软件或阻挠用户自主停止与卸载；同时 DEX 中还内置动态加载、屏幕亮度置零、锁屏密码检测与 WebView JS 注入原语。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **19 DEX 未加壳结构与商业换皮特征**：全包包含 19 个未加壳 DEX（总计 `24,414,996` 字节），无商业加壳特征；与 `Easy Cleaner` 虽采用不同自签证书，但完整复用相同的 92 项权限清理木马框架（共享 `BatteryOptimizeService` 伪装名、1 秒压栈时序、500ms 轮询与 `enalbe` 拼写变异文案），体现黑灰产源码换皮分发特征。
* **延时压栈与高频轮询代码链**：`GrantPermissonsActivity$4#onClick` 调用 `ns.aeu.a(Activity, 1588)` 拉起 `android.settings.ACCESSIBILITY_SETTINGS`，并经 `postDelayed(..., 1000L)` 触发 `GrantPermissonsActivity#g()` 启动 `AccessibilityDialogActivity`（`res/layout/accessibility_toast_view`）；`GrantPermissonsActivity$3#run()` 每 `500L` ms 自我重投轮询 `BatteryOptimizeService.a()`。
* **拼写变异与反警示文案对抗**：`res/values/strings.xml` 中 `accessibility_desc`（行 163）与 `dialog_usage_guide_content`（行 383）故意将 `enable` 拼写为 `enalbe`（副文案键名亦存在 `acessibility_content` 拼写变体），同时在 `AndroidManifest.xml` 的 `android:description` 中直接劝诱忽略隐私警告（`"You can have the privacy warning ignored."`）。
* **设置页自动强停与高危 DEX 原语**：`com.clean.antivirus.security.svc.BatteryOptimizeService#onAccessibilityEvent` 监听 `com.android.settings` 并对 `force stop` 节点执行 `performAction(16)`；DEX 字节另命中 `dynamic_dex_loader`、`keyguard_pin_check`、`notif_listener_jump`、`package_installer_session`、`screen_brightness_zero` 与 `webview_js_interface`，并内嵌 `assets/privacy.html` 与 `assets/terms.html` 静态条款页。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users With Ads, Track Users’ Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * 完整 SHA-256：`062ac669023440539db71922982181206a6311e21ad88879cd1ce8e135647ee1`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hiddad-Cleaner_062ac66902344053.apk`
