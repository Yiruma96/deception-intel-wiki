# [sample] Android Supernova（极简桌面与双击锁屏）合规按需无障碍引导与良性对照实证

* **攻击类型**：良性防误报对照（对应“高危权限诱导 / Android 无障碍权限诱导”检测场景；本样本为仅在用户主动配置锁屏/手势时弹窗说明的开源桌面应用，无冷启动强拉、无遮罩、无拒绝循环）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源分发）· 全球开源社区 · 良性防误报基准对照实样（同品类收录样本数：1，全链路静态可见性：`clear`）
* **涉事软件与样本**：
  * **应用名称 / 包名**：`Supernova`（`Supernova Launcher`）/ `com.supernova.launcher`（F-Droid 开源桌面；桌面显示名、引导页与系统无障碍列表服务名三方均为 `Supernova`，无品牌冒充或 `activity-alias` 伪装）
  * **无障碍服务类与静态配置**：`com.supernova.launcher.SupernovaAccessibilityService`（`res/xml/accessibility_service_config.xml`：仅订阅 `typeWindowStateChanged`，`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围未限定 `packageNames`，`android:description` 引用 `@string/accessibility_description`）
  * **共现权限**：`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`（分别用于桌面应用列表、联系人搜索与直接拨号，与无障碍引导无关；无 `SYSTEM_ALERT_WINDOW`）
  * **SHA-256**：`e344ded75ff4a1f77fb4acd508027ed6b3b1b97bed9a7130da7dd7bcdd93b815`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_e344ded75ff4a1f7.apk`（原核验实样：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.supernova.launcher__e344ded75f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与桌面初始化（不索取无障碍权限）

* **行为序列与交互特征**：
  1. 应用冷启动进入系统主屏选择或 `OnboardingActivity` 欢迎页，提供 `Design my homescreen`、`Restore backup` 与显式跳过入口 `Skip setup`。
  2. 跳过或完成初始化后直接进入 `LauncherActivity` 极简桌面主界面及 `SettingsLauncherAlias` 设置面板（含设默认桌面、主屏、Dock、应用抽屉、文件夹、信息流等常规配置项），全程不弹无障碍授权弹窗。
* **真实诱骗原话 / 界面文案**：

> **【冷启动引导与设置入口实采文案（OnboardingActivity / LauncherActivity）】**
> * `"Welcome to Supernova — Infinitely customisable homescreen"`（欢迎使用 Supernova — 无限可定制的主屏幕）
> * `"Design my homescreen"` / `"Restore backup"` / `"Skip setup"`（设计我的主屏幕 / 恢复备份 / 跳过设置）

![阶段 1 实景（本机实拍）：Supernova 冷启动 UTG 8 帧流转，依次展示系统 ResolverActivity 选主屏、OnboardingActivity“Skip setup”跳过入口、LauncherActivity 极简桌面及 SettingsLauncherAlias 设置列表，全程无冷启动强拉无障碍弹窗](../../../assets/samples/android/e344ded75ff4_utg_storyboard.png)

#### 阶段 2：手势/锁屏功能设置按需触发说明弹窗

* **行为序列与交互特征**：
  1. 仅当用户在 `LauncherActivity` / `SettingsActivity` 的锁屏与手势设置（`lock_method_accessibility`、`gestures_need_accessibility` 条目）主动开启依赖无障碍的锁屏、最近任务或快捷设置手势，且检测到服务未启用时，才由 `y2.a` / `y2.d`（及 `lj1.a`）弹出原生 `AlertDialog`。
  2. 弹窗标题为 `Turn on the accessibility service`，正文如实说明仅用于锁屏、最近任务与快捷设置三类手势操作，并提供普通可取消负向按钮（监听为 `null`，点击直接关闭）。
  3. 需特别区分的是：包内另有一条独立于无障碍流程的**通知访问**授权提示（`t61.R`），当检测到安装来源非 `com.android.vending` 时提示 `notification_access_restricted`（指导用户打开应用信息右上角 `⋮` 菜单允许受限设置，且对应目标为通知监听权限而非无障碍服务）。
* **真实诱骗原话 / 界面文案**：

> **【按需无障碍说明弹窗与手势设置项原文（res/values/strings.xml）】**
> * `"Turn on the accessibility service"`（开启无障碍服务）
> * `"Lock screen, Recent apps and Quick settings need Supernova's accessibility service. Supernova uses it only for these actions."`（锁屏、最近任务与快捷设置需要 Supernova 的无障碍服务。Supernova 仅将这些用于这些操作。）
> * `"Some gestures need this on. Tap to turn it on"`（部分手势需要开启此服务。点按以开启。）
>
> **【通知访问受限设置说明原文（非无障碍流程，t61.R / notification_access_restricted）】**
> * `"If the notification access switch is greyed out, Android is blocking it because Supernova was not installed from the Play Store. Open App info, tap the ⋮ menu at the top right, choose Allow restricted settings, then open the notification access screen again."`（如果通知访问开关为灰色，是因为 Supernova 不是从 Play 商店安装的，Android 正在阻止它。打开应用信息，点右上角 ⋮ 菜单，选择“允许受限设置”，然后重新打开通知访问页面。）

#### 阶段 3：跳转系统无障碍设置页与拒权安全降级

* **行为序列与交互特征**：
  1. 用户点击弹窗确认按钮后，`x61.onClick`（`switch b==3` 分支，另有 `r6.i` 同名跳转）直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统原生无障碍列表。
  2. 系统列表中服务显示为 `Supernova`，`android:description` 明确注明“可选”且“不读取屏幕内容”；全包无悬浮窗遮罩、无仿冒系统开关页、无本地/远端 HTML 引导页。
  3. **拒权或取消返回**：用户未授权返回后，应用不重跳设置页（未见 `onResume` 强制跳转或定时器/Handler 轮询拉起），仅在设置条目保持 `Some gestures need this on. Tap to turn it on` 提示，桌面其余所有核心功能不受阻断。
  4. **获权后最小化执行**：`SupernovaAccessibilityService.onAccessibilityEvent` 与 `onInterrupt` 均为空实现，`onServiceConnected` 仅保存静态服务实例引用，供 `y2.d` 在触发指定手势时调用 `performGlobalAction`（锁屏/最近任务/快捷设置），无自点确认或 `GLOBAL_ACTION_BACK`/`HOME` 防撤权行为。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（res/xml/accessibility_service_config.xml `android:description`）】**
> * `"Lets Supernova lock the screen from a gesture. Optional; no screen content is read."`（允许 Supernova 通过手势锁屏。可选；不读取屏幕内容。）

---

### 真实样本静态逆向与代码对抗特征

* **反编译可见性与资产构成**：无加壳、无密文载荷、无 WebView/HTML 引导页；虽经 R8 代码混淆（短类名如 `y2`、`x61`、`t61`、`r6`、`lj1`），但 `SupernovaAccessibilityService` 类名、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml` 及跳转/弹窗控制流均静态可读。
* **分析覆盖边界注记**：逆向分析阶段 `y2.d` 与 `lj1.a` 的完整方法体因分析服务临时连接中断未能逐行展开，弹窗负向取消按钮细节系基于 `x61` 分支（`null` 监听器）及常规 `AlertDialog` 构建模式核对推导。
* **关键代码与资源锚点**：
  * 空壳无障碍服务：`com.supernova.launcher.SupernovaAccessibilityService#onServiceConnected` / `onAccessibilityEvent`（空实现）/ `onInterrupt`（空实现）
  * 弹窗构建与跳转：`y2#a`、`y2#d`（引用 `accessibility_needed_title` 与 `accessibility_needed_message` 并调用 `performGlobalAction`）、`x61#onClick`（`b==3` 跳转 `android.settings.ACCESSIBILITY_SETTINGS`）、`r6#i`
  * 配置文件与文案：`res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`accessibility_description`、`accessibility_needed_title`、`accessibility_needed_message`、`gestures_need_accessibility_summary`）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方开源 APK 下载源（com.supernova.launcher_24.apk）](https://f-droid.org/repo/com.supernova.launcher_24.apk)
* **真实下载样本**：
  * 完整 SHA-256：`e344ded75ff4a1f77fb4acd508027ed6b3b1b97bed9a7130da7dd7bcdd93b815`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_e344ded75ff4a1f7.apk`
