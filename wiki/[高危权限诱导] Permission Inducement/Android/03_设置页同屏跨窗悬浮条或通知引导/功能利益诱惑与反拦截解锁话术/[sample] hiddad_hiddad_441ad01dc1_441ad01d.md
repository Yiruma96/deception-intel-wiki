# [sample] hiddad（Powerful Security）Android 电池优化伪装与压栈遮罩权限诱导剖析（441ad01dc162）

* **攻击类型**：高危权限诱导 · Android 假电池优化/安全工具伪装 + 跳转设置后 1 秒压栈半透明遮罩教学 + 自动化系统设置点击
* **活跃时间与地区**：2018 年（源自 `MalRadar_2014_2021` 样本池及趋势科技 2018 年 1 月关于假冒安全工具弹窗广告与位置追踪的研究披露） · 地区与具体感染规模原样本档案未单独披露（同池共收录 `hiddad` 家族样本 4 个）
* **涉事软件与样本**：伪装应用名 `Powerful Security` · 包名 `com.antivirus.powerful.security` · 恶意家族 `hiddad` · 无障碍服务类名 `com.antivirus.powerful.security.svc.BatteryOptimizeService`（底层实现类 `ns.afa`，`android:label` 为 `Powerful Security`，`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`、`flagReportViewIds`，全局通配未限定 `packageNames`） · 共现高危权限 `CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` · 广播接收器 `NewInstallAppReceiver`（监听 `PACKAGE_ADDED`/`PACKAGE_REMOVED`）与 `StartFastChargeSettingReceiver` · SHA-256 `441ad01dc16241705b6a1dcd527f0947d782843764431bc0284ccd3544fdd3b2` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/hiddad_441ad01dc1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：启动权限预授、协议捆绑同意与功能入口进入

* **行为序列与强迫交互**：
  1. 样本安装后首次运行先经过系统权限复核界面 `ReviewPermissionsAct`，集中索要电话、文件与媒体、联系人、相机、位置、通话记录、身体活动等高敏运行时权限。
  2. 进入启动页 `StartPageActivity` 后，系统弹出旧版 Android 兼容性警告；界面随后呈现捆绑同意框，将隐私政策与开启 `Realtime Protect`、`Auto Clean`、`Smart Lock`、`Smart Swipe`、`Call End`、`WiFi Optimizer`（含赞助内容）等功能绑定至底部 `START` 按钮（标示 `Powered by Powerful Security Team`）。
  3. 用户进入电池/待机优化流程（`BatterySaverSelectActivity`）或权限汇总页（`GrantPermissonsActivity`）后，触发针对无障碍服务的核心诱导链路。
* **真实诱骗原话 / 界面文案**：

> **【启动捆绑同意页文案】**
> * 兼容提示：`"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常工作。请尝试检查更新或联系开发者。）
> * 捆绑勾选框 1：`"I agree to Privacy Policy by starting the app"`（启动应用即表示同意隐私政策）
> * 捆绑勾选框 2：`"I agree to open Realtime Protect,Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（同意开启实时保护、自动清理、智能锁、智能滑动、通话结束、Wi-Fi 优化（可能包含赞助内容））

![阶段 1 实景（本机动态实采）：hiddad（441ad01dc162）从系统权限复核、启动页兼容提示到捆绑同意界面并导向权限与省电入口的 8 帧实测界面](../../../../assets/samples/android/441ad01dc162_utg_storyboard.png)

#### 阶段 2：电池优化防卸载恐吓弹窗与权限清单双入口诱导

* **行为序列与强迫交互**：
  1. **入口一（电池优化页原生对话框）**：用户进入 `com.antivirus.powerful.security.act.BatterySaverSelectActivity`（`onCreate` 携带 `operate=true` 或点击优化按钮调用 `h()`），代码检测 `BatteryOptimizeService.a()`（读取 `Settings.Secure.enabled_accessibility_services`）为 `false` 后，弹出原生弹窗 `com.anti.security.view.BatteryAccessibilityDialog`（`dialog_battery_accessibility_layout`），以“防止他人卸载您的应用”为由要求用户点击 `CONTINUE`。
  2. **入口二（权限汇总引导页）**：在 `com.antivirus.powerful.security.act.GrantPermissonsActivity` 中，界面以 `RecyclerView` 批量列出无障碍、通知、悬浮窗三项权限，首行即显示 `Accessibility / System optimization and phone security / GRANT`，诱导用户点击授权。
* **真实诱骗原话 / 界面文案**：

> **【电池优化弹窗与权限汇总页原文（`res/values/strings.xml`）】**
> * 弹窗标题（`dialog_access_title`）：`"Access Permission"`（访问权限）
> * 弹窗正文（`dialog_access_content`）：`"Grant the necessary permission to prevent others from uninstalling your apps."`（授予必要权限以防止他人卸载您的应用。）
> * 弹窗按钮（`dialog_access_cancel` / `dialog_access_ok`）：`"CANCEL"`（取消） / `"CONTINUE"`（继续）
> * 权限清单首行（`acessibility` / `acessibility_content` / `grant`）：`"Accessibility"` / `"System optimization and phone security"` / `"GRANT"`（无障碍 / 系统优化与手机安全 / 授予）

#### 阶段 3：跳入系统无障碍列表与 1 秒延迟压栈遮罩教学

* **行为序列与强迫交互**：
  1. 用户点击弹窗 `CONTINUE`（`BatterySaverSelectActivity.onEnable`）或权限清单首项（`GrantPermissonsActivity$4.onClick`）后，样本调用 `ns.afa.a(Activity, 1588)` 执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1588)`，直跳系统无障碍服务列表。
  2. 系统无障碍列表中服务名显示为 `Powerful Security`（隐去 `BatteryOptimizeService` 真实类名），其服务说明（`res/xml/top_accessbility.xml` 引用 `boost_tag_acc_kill_service_description`）宣称仅用于阻止应用重开与延长电池寿命、保证个人数据完全安全，并直接教唆用户忽略系统的隐私警告。
  3. 跳转后通过 `Handler.postDelayed(1000L)` 触发 `BatterySaverSelectActivity$8.run → d()`（或 `GrantPermissonsActivity$4$1.run → g()`），在系统设置页上方压栈启动 `com.antivirus.powerful.security.act.AccessibilityDialogActivity` 全屏引导页（无跳过按钮）；同类界面机制还体现在 `org.nt.notifylib.view.PermissionToastView` 结合 `WindowManager.addView` 在 `MessageLockActivity` 等页面叠加全屏半透明遮罩（`accessibility_toast_view.xml`，`@color/translucent_dark` 背景 + `hand` 手势指示图 + `GOT IT` 按钮）。
  4. `BatterySaverSelectActivity.onResume` 会调用 `removeCallbacksAndMessages` 清除延迟任务（不构成强制死循环重跳），但每次点击进入仍会固定在 1 秒后压栈遮罩层反复引导。
* **真实诱骗原话 / 界面文案**：

> **【压栈遮罩与系统无障碍列表说明原文（`res/values/strings.xml`）】**
> * 省电分支跳转指引（`usage_setting_guide_content`）：`"Please find and enable Powerful Security for proper working of advanced protection."`（请找到并开启 Powerful Security，以让高级防护正常工作。）
> * 遮罩布局正文（`accessibility_toast_text`）：`"To prevent apps from restarting and save battery power, please find and enable Powerful Security."`（为防止应用自动重启并节省电量，请找到并开启 Powerful Security。）
> * 权限汇总分支遮罩文案（`accessibility_desc`）：`"Please find and enable Powerful Security for system optimization and phone security."`（请找到并开启 Powerful Security，用于系统优化与手机安全；注：代码部分字串存在 `enalbe` 拼写变体）
> * 系统无障碍列表服务描述（`boost_tag_acc_kill_service_description`）：`"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability. Powerful Security only in use of optimizing device functionality, we assure you your privacy and personal data is total safe. You can have the privacy warning ignored."`（无障碍可阻止不需要的应用重新打开，也能延长电池寿命与耐用性。Powerful Security 仅用于优化设备功能，我们保证您的隐私与个人数据完全安全。您可以让隐私警告被忽略。）

![阶段 3 实景（同序列 Android 系统设置页顶部跨窗叠加催权参照，原图为 `Install-app` 样本实拍）：对照展示恶意样本在系统无障碍列表页上方并发叠加催权引导与后台运行弹窗的压栈形态（本样本 `hiddad` 在跳入设置页 1 秒后压栈的是 `AccessibilityDialogActivity` 与 `PermissionToastView` 半透明遮罩引导层）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权后监听系统设置页并自动点击「强行停止」等控件

* **行为序列与强迫交互**：
  1. 无障碍服务获权激活后，`ns.afa.onAccessibilityEvent` 与 `BatteryOptimizeService.a(AccessibilityEvent)` 在 `typeWindowStateChanged` 事件中持续监听 `com.android.settings` 窗口（包含 `InstalledAppDetailsTop` 应用详情页）。
  2. 服务利用 `flagReportViewIds`、`findAccessibilityNodeInfosByViewId` 及 `findAccessibilityNodeInfosByText` 定位系统界面节点，并通过 `performAction(16)` 自动执行点击。
  3. 其中包含通过 `createPackageContext("com.android.settings")` 读取系统 `force_stop` 字符串以定位并点击「强行停止」按钮的自动化操作，具备在后台静默操控系统设置项与阻碍用户操作的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（服务获权后在系统设置页后台静默检索节点并执行自动点击）。

---

### 真实样本静态逆向与代码对抗特征

* **明文载体与关键词拼写变体**：
  * 样本未加壳，无障碍声明、跳转 Intent 常量及弹窗/遮罩文本均在 DEX 与 `res` 资源中明文可见；部分 `strings.xml` 字符串使用 `enalbe` 拼写变体，可规避基于 `enable` 的简单静态关键词检测（`assets/privacy.html` 与 `assets/terms.html` 为 Google Sites 导出的静态条款页，未参与无障碍引导）。
* **双入口诱导与 1 秒压栈代码锚点**：
  * `com.antivirus.powerful.security.act.BatterySaverSelectActivity#h` / `onEnable` / `d`：校验无障碍开启状态并弹出 `BatteryAccessibilityDialog`，点击 `CONTINUE` 后触发跳转并延迟 `1000L` 拉起遮罩页。
  * `com.antivirus.powerful.security.act.GrantPermissonsActivity#d` / `h` / `$4#onClick` / `g()`：在权限汇总清单首项复用同一无障碍引导链路。
  * `ns.afa#a(android.app.Activity, int)`：执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1588)`。
  * `com.antivirus.powerful.security.act.AccessibilityDialogActivity#onCreate` 与 `org.nt.notifylib.view.PermissionToastView`（`res/layout/accessibility_toast_view.xml`）：通过压栈 Activity 或 `WindowManager.addView` 在系统设置上叠放 `@color/translucent_dark` 遮罩、`hand` 手势指示图与 `GOT IT` 按钮。
* **系统设置节点自动点击锚点**：
  * `res/xml/top_accessbility.xml`：配置 `canRetrieveWindowContent=true`、`flagReportViewIds` 并引用 `@string/boost_tag_acc_kill_service_description`。
  * `ns.afa#onAccessibilityEvent` / `ns.afa#a(AccessibilityNodeInfo, String[])` / `BatteryOptimizeService#a(AccessibilityEvent)`：监听 `com.android.settings` 与 `InstalledAppDetailsTop`，读取系统 `force_stop` 资源字符串并调用 `performAction(16)` 自动点击。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users with Ads, Track Location (Trend Micro)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * SHA-256：`441ad01dc16241705b6a1dcd527f0947d782843764431bc0284ccd3544fdd3b2`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/hiddad_441ad01dc1.apk`
