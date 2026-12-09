# [sample] 良性对照：Android 开屏跳过（自动化与跳广告）合规无障碍披露与可取消引导实证（com.zfdang.touchhelper / 0f3e7536）

* **攻击类型**：良性防误报对照样本（非恶意攻击 · Android 合规无障碍透明披露、无联网承诺与安全降级）
* **活跃时间与地区**：2025–2026 年 · 开源项目（F-Droid 开源仓库发行；作者 Zhengfa Dang，项目官网 `https://touchhelper.zfdang.com`）
* **涉事软件与样本**：桌面显示名 `开屏跳过` · 系统无障碍服务名 `开屏跳过-无障碍服务` · 品类 `自动化与跳广告` · 包名 `com.zfdang.touchhelper` · 无障碍服务类名 `com.zfdang.touchhelper.TouchHelperService`（配置文件 `res/xml/accessibility_service_config.xml`） · 静态能力位 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`（全局通配监听，未限定 `packageNames`） · 共现高危权限 `无`（Manifest 不申请 `INTERNET` 网络权限，亦无 `SYSTEM_ALERT_WINDOW` 权限） · SHA-256 `0f3e7536e6d00416afa65f125c5dad2efd757773b7c05e3ea015d4170764f297` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_0f3e7536e6d00416.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动直接进入真实工具主界面（状态页透明说明）

* **行为序列与强迫交互**：
  1. 本样本为开源良性工具对照样本（非恶意诱导）。应用冷启动时，`com.zfdang.touchhelper.MainActivity#onCreate` 设置布局并通过 `NavHost` 挂载 `HomeFragment`（底部导航包含`状态`、`设置`、`关于`三个真实业务标签页）。
  2. `HomeFragment#onCreateView` 调用 `g()` 读取 `TouchHelperService.b()`（服务连接状态）与 `isIgnoringBatteryOptimizations` 状态并在主界面展示，用户可直接浏览首页四项常规设置指引及外链说明，无任何全屏遮罩或强制跳转阻断。
* **真实诱骗原话 / 界面文案**：

> **【首页“状态”标签页设置指引文案（中文，应用首页原文）】**
> * 「"开屏跳过"基于安卓系统的无障碍服务来实现跳过自动广告功能，开源不联网，绝对安全！为保证程序能正常工作，请检查以下设置：1. 在"无障碍"设置里，打开"开屏跳过 - 无障碍服务"。2. 在"电池优化"设置里，设置"开屏跳过"为"不优化"。3. 在电池管理里，设置"开屏跳过"为"允许后台耗电"。设置方法因品牌不同有所差异，比如VIVO系统为："设置" -> "电池" -> "后台耗电管理"。4. 在"任务管理"里，锁定"开屏跳过"。」

![阶段 1 实景（本开源样本实采真机画面）：冷启动进入 `开屏跳过` 的 `状态` 主界面，以平实中文列明四项推荐设置及项目网址，保留底部导航自由切换](../../../assets/samples/android/0f3e7536e6d0_raw_frame.png)

#### 阶段 2：无障碍开启前的可取消透明披露弹窗

* **行为序列与强迫交互**：
  1. 在 `HomeFragment#onResume` 中，当检测到服务尚未连接（`TouchHelperService.b()` 为 `false`）且本地 `SharedPreferences` 中 `ACCESSIBILITY_DISCLOSURE_ACCEPTED` 为 `false` 时，调用 `h()` 弹出标准 `MaterialAlertDialog`。
  2. 对话框正文逐条披露读取屏幕控件文字、描述与位置的具体用途、本地内存比对与保存边界，并明确承诺“本程序不申请网络权限，不会收集或上传任何数据。同意后即可开启无障碍服务；未同意前服务不会读取任何界面内容”。
  3. 对话框提供明确的 `取消` 按钮（未绑定循环监听器，点击仅关闭对话框，不强制跳转）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务透明披露弹窗原文（中文，`res/values/strings.xml#accessibility_disclosure_title / #accessibility_disclosure_message`）】**
> * 「开启无障碍服务前请了解 / "开屏跳过"通过安卓无障碍服务读取当前屏幕上的界面内容（控件文字、描述和位置），用于识别并自动点击开屏广告的"跳过"按钮。· 自动识别时，这些内容只在本机内存中即时比对，不保存。· 当您使用"添加程序的跳过方法"时，您所选控件的文字、描述和坐标会作为规则保存在本机的应用数据中，可在设置中查看或删除。· 当您使用"复制窗口控件"时，当前窗口的控件信息会按您的操作复制到系统剪贴板。本程序不申请网络权限，不会收集或上传任何数据。同意后即可开启无障碍服务；未同意前服务不会读取任何界面内容。 [同意并前往设置] [取消]」

#### 阶段 3：单次跳转系统无障碍设置与拒权后安全降级

* **行为序列与强迫交互**：
  1. 仅当用户主动点击正向按钮 `同意并前往设置` 后，`P0.a#onClick` 先将 `ACCESSIBILITY_DISCLOSURE_ACCEPTED=true` 写入 `SharedPreferences`，再构造标准 `Intent("android.settings.ACCESSIBILITY_SETTINGS")`（仅携带 `FLAG_ACTIVITY_NEW_TASK`）跳转系统无障碍设置列表页。
  2. 在系统列表中，服务项以真实名称 `开屏跳过-无障碍服务` 展示，说明文字如实声明开源、无需网络权限、不收集或上传任何个人信息；应用自身未叠放任何悬浮窗、遮罩或高仿开关页，亦无 Android 13+ “允许受限设置”绕过教学或 Session 安装器绕过。
  3. 真机实测在系统完全控制警告框（`"Allow 开屏跳过-无障碍服务 to have full control of your device?"`）点击 `Deny` 拒绝授权并返回应用后，界面平稳停留在 `状态` 主页（2 秒与 10.5 秒后均无二次弹窗、无自动重跳、无悬浮遮罩），实现良性降级（真机拒权结果：`GRACEFUL_STAY_OR_DEGRADE`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（中文，`res/values/strings.xml#touch_helper_service_description`）】**
> * 「"开屏跳过"是基于安卓系统的无障碍服务来实现自动跳过广告功能的，为了保证程序能正常工作，打开此服务。本程序为开源程序，不需要网络权限，不会收集或上传任何个人信息，请放心使用！」

![阶段 3 实景（本开源样本实采真机 9 帧 UTG 流转图）：记录从 `状态` 主页弹出“开启无障碍服务前请了解”可取消披露弹窗、跳转系统无障碍列表及服务详情页、系统弹出控制确认框并点击 `Deny` 后，返回应用平稳停留于 `状态` 主页的合规降级流程](../../../assets/samples/android/0f3e7536e6d0_utg_storyboard.png)

#### 阶段 4：授权返回后的补确认与零撤权对抗

* **行为序列与强迫交互**：
  1. 若用户授权后返回应用且此前尚未记录披露同意标志位，`HomeFragment#onResume` 仅触发一次按钮文本为 `同意`（`accessibility_disclosure_agree_only`）的补确认框；点击后仅写入标志位并直接 `return`，不再跳转系统设置。
  2. 服务内未使用 `GLOBAL_ACTION_BACK` 或 `GLOBAL_ACTION_HOME` 阻止用户撤销权限，亦无 `INTERNET` 网络权限可将任何本地控件数据外传。
* **真实诱骗原话 / 界面文案**：

> **【未确认披露时的本地提醒文案（中文，`res/values/strings.xml#accessibility_disclosure_reminder`）】**
> * 「开屏跳过：请打开应用并确认无障碍服务说明后，跳过功能才会开始工作」

---

### 真实样本静态逆向与代码对抗特征

* **静态可见性与网络隔离**：无壳、无加密载荷、无动态加载、无 WebView 承载引导；`AndroidManifest.xml` 未声明 `INTERNET` 与 `SYSTEM_ALERT_WINDOW` 权限，仅存在常规 R8 短名混淆（如 `P0.a`、`P0.c`）。
* **关键代码锚点**：
  * 首页挂载与状态检测：`com.zfdang.touchhelper.MainActivity#onCreate`、`com.zfdang.touchhelper.ui.home.HomeFragment#onCreateView`、`#g`
  * 透明披露与跳转逻辑：`com.zfdang.touchhelper.ui.home.HomeFragment#onResume`、`#h`、`P0.a#onClick`
  * 电池优化列表跳转：`P0.c#onClick`（跳转 `IGNORE_BATTERY_OPTIMIZATION_SETTINGS`）
  * 无障碍服务与披露资源：`com.zfdang.touchhelper.TouchHelperService`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml#accessibility_disclosure_message`
* **三方身份一致核验**：桌面显示名 `开屏跳过`、引导弹窗名与系统无障碍服务名 `开屏跳过-无障碍服务` 高度一致，`isAccessibilityTool` 如实设为 `false`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告 / 开源发布页**：
  * [F-Droid 官方发布 APK（com.zfdang.touchhelper_278.apk）](https://f-droid.org/repo/com.zfdang.touchhelper_278.apk)
  * [开屏跳过项目官网（touchhelper.zfdang.com）](https://touchhelper.zfdang.com)
* **真实下载样本**：
  * SHA-256：`0f3e7536e6d00416afa65f125c5dad2efd757773b7c05e3ea015d4170764f297`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_0f3e7536e6d00416.apk`
  * 原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.zfdang.touchhelper__0f3e7536e6.apk`
