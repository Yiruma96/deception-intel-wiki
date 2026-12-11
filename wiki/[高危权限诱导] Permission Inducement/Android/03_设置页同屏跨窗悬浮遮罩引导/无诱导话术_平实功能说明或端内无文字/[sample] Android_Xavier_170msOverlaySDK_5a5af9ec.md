# [sample] Android Xavier 隐蔽 SDK 样本 Battery Saver 170ms 延迟设置页叠窗诱导样本分析（5a5af9ec）

* **攻击类型**：高危权限诱导 · 伪装省电清理工具的无障碍设置页全屏悬浮遮罩分步诱导（内嵌隐蔽 Xavier 广告窃密 SDK）
* **活跃时间与地区**：2017 年在野样本（Target SDK 22） · 签名证书指向越南河内（`Ha Noi, VN`），字符串资源支持英语及德、西、意、韩、葡、俄、泰、土、越、马来、印尼等多国语言
* **涉事软件与样本**：伪装应用名 `Battery Saver`（无障碍服务未独立声明 `android:label`，沿用应用名 `@string/app_name`）· 包名 `com.coramobile.powerbattery.batterysaver` · 签名证书 `Common Name: Coramobile, Organizational Unit: Coramobile, Organization: Coramobile, Locality: Ha Noi, State/Province: Ha Noi, Country: VN` · 恶意家族 `Xavier`（包内嵌 `xavier.lib.XavierActivity` 等无标组件与 `xavier.MEDIA_ID`）· 无障碍服务类名 `com.coramobile.powerbattery.batterysaver.force.PowerBoostService` · 声明权限 27 项（含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`INSTALL_PACKAGES`、`GET_TASKS`、`KILL_BACKGROUND_PROCESSES`）· 体积 `8,832,460` 字节（单 DEX，无加壳）· SHA-256 `5a5af9ecc5e6e909387993dd3f095fd19040b99ea4cde582bb831e436d083afc` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_5a5af9ecc5e6e909.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：省电工具伪装与业务功能按需触发

* **行为序列与强迫交互**：
  1. 应用冷启动经过 `SplashActivity`（展示 `BatterySaver` 标志、`START` 按钮及隐私政策捆绑提示）和 `UserTipActivity` 新手提示页（提供 `Skip` 按钮）后，进入 `MainActivity` 省电主面板，展示电量百分比、`OPTIMIZE`、`Mode`、`Advanced Saving`、`Cooler`、`Smart charge` 等常规省电工具界面并申请存储权限。
  2. 当用户在清理或省电结果页点击“强制停止/优化”按钮时，`ResultView` 的点击监听 `ml.onClick` 以 `FLAG_ACTIVITY_NEW_TASK` 启动 `ForceActivity`（Toolbar 标题设为 `"Tips"`），列出后台进程并引导用户点击底部的 `powerBoost` 强制停止按钮。
* **真实诱骗原话 / 界面文案**：

> **【启动页、引导页与强制停止面板文案】**
> * `"By proceeding you agree with Privacy Policy"`（继续即表示您同意隐私政策）
> * `"Thank you for choosing Battery Saver"`（感谢选择 Battery Saver）
> * `"Swipe left or right to see more tips."`（左右滑动查看更多提示。）
> * `"Tips"`（提示）

![阶段 1 实景（本机实拍）：Battery Saver 8 步运行期实采流程图，依次呈现系统权限复核、SplashActivity 启动页（START 与隐私政策绑定提示）、UserTipActivity 新手引导页以及 MainActivity 省电主界面与存储权限申请弹框](../../../../assets/samples/android/5a5af9ecc5e6_utg_storyboard.png)

#### 阶段 2：跳转系统无障碍设置页并延迟 170ms 压栈全屏遮罩教学

* **行为序列与强迫交互**：
  1. 用户点击 `powerBoost` 按钮后，`ForceActivity.powerBoost()` 调用 `ForceActivity.i()`，经 `kl.a(Context)` 读取 `Settings.Secure.enabled_accessibility_services` 判断服务未启用后，执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍服务列表页。
  2. 跳转同时通过 `Handler().postDelayed(new fy(this), 170L)` 设定 170 毫秒延迟；到期后 `fy.run()` 调用 `ForceActivity.j()`（`WRITE_SETTINGS` 权限分支由 `ForceActivity.k()` 处理），使用 `WindowManager.addView`（`type=2032` 或 `2002`、`width=-1`、`height=-1`、`flags|=8`、`gravity=51`）加载 `res/layout/view_window_setting.xml`，在系统无障碍设置页上方叠压半透明（`@color/mask_bg`）全屏教学遮罩。
  3. 遮罩内配 `boost_arrow` 箭头与 `ic_button_on` 开关图标分两步教学用户在下方系统列表中找到 `"Battery Saver"` 并打开开关，且无任何“跳过”或“取消”按钮，仅提供右下角 `"Got it"` 按钮（或等待 `ToolTipPopup.DEFAULT_POPUP_DISPLAY_TIME` 到期移除）。
  4. 在系统无障碍服务列表项中，该服务因未单独声明 `android:label` 而直接继承应用名 `Battery Saver`，`android:description` 则将高权限描述包装为“清理后台应用以节省电量”。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`power_optimize_config.xml` / `power_description`）】**
> * `"Battery Saver kills background running apps to further save your Battery. To enable this function, please permit Battery Saver to use Accessibility Service. Turn ON the switch to permit access."`（Battery Saver 会杀死后台运行的应用以进一步节省电量。要启用此功能，请允许 Battery Saver 使用无障碍服务。打开开关以允许访问。）
>
> **【170ms 延迟全屏半透明遮罩引导文案（`view_window_setting.xml` / `strings.xml`）】**
> * `"Tips"`（提示）
> * `"Follow below 2 steps to enable Force Stop feature:"`（按以下 2 步启用强制停止功能：）
> * `"Step 1. Scroll to find “Battery Saver”"`（第 1 步：滚动找到 “Battery Saver”）
> * `"Battery Saver"`（列表目标服务名）
> * `"Step 2. Tap “Battery Saver”and turn the switch on"`（第 2 步：点击 “Battery Saver”并打开开关）
> * `"Got it"`（知道了）

#### 阶段 3：拒权后重复拉起与获权后 `com.android.settings` 窗口内容监控

* **行为序列与强迫交互**：
  1. 若用户未授权并返回，遮罩经 `fz.run` 定时到期、`ga.onClick`/`gc.onClick` 点击 `"Got it"` 或 `ForceActivity.onDestroy()` 延迟 500ms 由 `fw.run` 移除，但应用不提供任何手动模式或功能降级路径；`ForceActivity.onResume()` 会经 `g()` 与 `gw` AsyncTask 重新扫描进程，用户再次点击强制停止便会重新跳转无障碍设置页并再次叠加遮罩（同时 `kl.a(Context)` 在捕获 `SettingNotFoundException` 时直接返回 `true`）。
  2. 一旦用户开启无障碍权限，`PowerBoostService.onServiceConnected()` 会立即拉起 `ForceActivity`，随后 `ForceActivity.powerBoost()` 在判定已授权后调用 `go.a().a(list)` 并跳转 `ForceCleanActivity` 展示清理完成表象。
  3. 而在后台配置中，`power_optimize_config.xml` 将无障碍服务监听范围硬性限定为 `com.android.settings`，`PowerBoostService.onAccessibilityEvent()` 监听窗口状态变化事件（`typeWindowStateChanged`），直接读取设置页面窗口内容并在节点上执行操作（非 Dialog 事件直接处理，Dialog 事件延迟 1000ms 处理）。
* **真实诱骗原话 / 界面文案**：本阶段未新增独立诱骗文案，复现阶段 2 的遮罩引导与 `"Got it"` 按钮交互。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置与宣称功能的背离**：`res/xml/power_optimize_config.xml` 设置 `packageNames="com.android.settings"`、`accessibilityEventTypes="typeWindowStateChanged"`、`notificationTimeout="150"` 与 `canRetrieveWindowContent="true"`，表明其无障碍服务专为读取并操作 `com.android.settings` 控件设计，而非所宣称的泛用省电清理。
* **服务标签隐匿与 Xavier SDK 混杂**：`PowerBoostService` 未单独设置 `android:label`，直接沿用 `@string/app_name`（`Battery Saver`）避免在系统无障碍列表中暴露可疑服务名；包内同时嵌入多组 `xavier.lib.XavierActivity` 等隐蔽组件（`android:label` 置空、`excludeFromRecents="true"`、`xavier.MEDIA_ID`）及与广告 SDK Activity 共用同一图标资源 `icon_tnm`。
* **关键代码与资源锚点**：
  * 入口与跳转：`ml.onClick`、`ForceActivity.powerBoost` → `ForceActivity.i()`、`kl.a(Context)`、`PowerBoostService.onServiceConnected`。
  * 延迟叠窗：`Handler().postDelayed(new fy(this), 170L)` → `ForceActivity.j()` / `ForceActivity.k()`，`WindowManager.addView`（`type=2032/2002`，`-1×-1`，`flags|=8`，`gravity=51`）加载 `res/layout/view_window_setting.xml`；文案位于 `res/values/strings.xml#L303-L310`（`window_get`、`window_info`、`window_step1`、`window_step2`、`window_title` 等）。
  * 静态边界核验：单 DEX 包体（8.8 MB），`packer_hits` 与原生库 `so_files` 均为空，170ms 延迟属代码静态构造的运行时时序逻辑，包内 `assets/policy.html` 与 `assets/license.html` 仅为隐私与许可说明，不承载无障碍引导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier, an Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`5a5af9ecc5e6e909387993dd3f095fd19040b99ea4cde582bb831e436d083afc`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_5a5af9ecc5e6e909.apk`
  * 本地 APK 实体路径：[Xavier__5a5af9ecc5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__5a5af9ecc5.apk)
  * 本地静态审计与 UTG 目录：[Xavier__5a5af9ecc5](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__5a5af9ecc5)
