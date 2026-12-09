# [sample] [良性对照] Android Minimo Launcher（极简桌面与双击锁屏）合规按需无障碍弹窗与低版本降级实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍权限按需引导（极简桌面与双击锁屏品类防误报基准）
* **活跃时间与地区**：2025–2026 · IzzyOnDroid / F-Droid 开源生态 · 单包静态反编译与真机动态 UTG 实测对照样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`Minimo Launcher`（引导语称 `Minimo`）· `com.minimo.launcher`（桌面显示名、弹窗文本与系统无障碍服务名三方一致，无伪装）
  * **无障碍服务类名**：`com.minimo.launcher.utils.MinimoAccessibilityService`
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`eventTypes=0`、未限定 `packageNames`；未单独声明 `android:label`（继承 `@string/app_name` 显示 `Minimo Launcher`），`android:description` 为 `"Accessibility permission is needed for double tap to turn off the screen"`
  * **共现高危权限**：`BIND_NOTIFICATION_LISTENER_SERVICE`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`（未声明 `SYSTEM_ALERT_WINDOW` 悬浮窗权限）
  * **样本 SHA-256**：`7fb711c88da575a836de8f4d200b0a4abbea6dc09f255e54ba228beb46660292`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_7fb711c88da575a8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动极简桌面与初始引导（无任何无障碍请求）

* **行为序列与强迫交互**：
  1. 用户启动主入口 `com.minimo.launcher.ui.main.MainActivity`（声明为 `HOME/LAUNCHER`，`singleTask`）。
  2. 首次进入仅展示欢迎页（`Minimo Launcher` / `Distraction free home screen` / `Get Started`），随后进入 `Favorite Apps` 勾选常用应用并点击 `Continue`，并在「设为默认桌面」页明确提供 `Set Default Launcher` 与 `Skip` 选项，跳过后直接进入极简文字主屏（如仅显示 `Calendar`）。
  3. 长按主屏空白处可打开 `Settings` 菜单（含 `Favorite Apps`、`Hidden Apps`、`Customization` 等项），冷启动与常规初始向导全程不弹出任何无障碍权限窗口或强迫跳设置行为。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何无障碍权限引导文案（初始向导仅涉及常用应用勾选与可跳过的默认桌面选择）。

![阶段 1 实景（本机实拍）：Minimo Launcher 8 帧真机交互流转：Get Started 欢迎页 → Favorite Apps 勾选应用 → Set Default Launcher / Skip 可跳过引导 → 极简主屏 → 长按进入 Settings 与 Customization，全程无无障碍弹窗或遮罩](../../../assets/samples/android/7fb711c88da5_utg_storyboard.png)

#### 阶段 2：用户主动开启「双击锁屏」开关时弹出原生 Compose 说明弹窗

* **行为序列与强迫交互**：
  1. 当且仅当用户自主进入设置页并点击「双击锁屏（`Double Tap To Lock`）」开关（触发 `onClick` 回调 lambda `j10.a` `case 0` 分支）时，才弹出原生 Compose `AlertDialog`（由组合 lambda `zd.h` `case 15/16` 渲染）。
  2. 弹窗标题为 `Enable Accessibility`，正文直白说明仅因双击熄屏才需要无障碍权限，**明确声明「此过程中不会收集任何数据（No data is being collected during the process.）」**，并提示需在系统设置中为 Minimo 开启；弹窗内置 `Back` 返回控件，用户可随时退出不授权。
* **真实诱骗原话 / 界面文案**：

> **【原生 Compose AlertDialog（zd.h）开关与隐私说明原文（res/values/strings.xml）】**
> * `"Double Tap To Lock"`（双击锁屏——设置页开关项名称）
> * `"Enable Accessibility"`（开启无障碍——弹窗标题）
> * `"Accessibility permission is required for double tap to turn off the screen.\nNo data is being collected during the process.\n\nTo allow the permission, enable accessibility for %s in the settings."`（双击熄屏需要无障碍权限。此过程中不会收集任何数据。若要授予该权限，请在设置中为 %s 开启无障碍。）

#### 阶段 3：Toast 提示并跳转系统原生无障碍设置（含低版本降级路径）

* **行为序列与强迫交互**：
  1. 用户在说明弹窗确认继续后，`qy.D` 先通过系统 `Toast` 显示短提示 `"Enable accessibility permission for Minimo"`，随后直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").setFlags(FLAG_ACTIVITY_NEW_TASK))` 跳转系统原生无障碍设置页。
  2. 跳转后应用不在系统设置页上方叠放悬浮窗或半透明遮罩，也不存在高仿系统开关页或「受限设置」分步教唆；用户在系统列表找到 `Minimo Launcher` 并展开条目时，可见来自 `res/xml/accessibility_service_config.xml` 的 `android:description` 用途说明，由用户自行决定是否开启。
  3. **Android < 28 低版本降级路径**：在低于 Android 9（API < 28，不支持 `GLOBAL_ACTION_LOCK_SCREEN`）的设备上，应用不引导无障碍服务，而是改用设备管理器方案（`ScreenOffAdminReceiver` + `ADD_DEVICE_ADMIN` + `ADD_EXPLANATION`）并 Toast 提示 `"Enable Device Admin First!"`。
* **真实诱骗原话 / 界面文案**：

> **【跳转前 Toast 与系统无障碍列表项描述（res/values/strings.xml）】**
> * `"Enable accessibility permission for Minimo"`（为 Minimo 开启无障碍权限——`qy.D` 跳转前 Toast 文案）
> * `"Accessibility permission is needed for double tap to turn off the screen"`（双击关闭屏幕需要无障碍权限——`accessibility_service_description` 系统列表描述）
> * `"Enable Device Admin First!"`（请先启用设备管理器！——Android < 28 降级路径 Toast）

#### 阶段 4：拒权只读校验与获权后零事件监听锁屏

* **行为序列与强迫交互**：
  1. **拒权或返回行为**：用户从系统设置页返回应用后，`r8.a` 调用 `qy.r` 只读比对 `Settings.Secure.enabled_accessibility_services` 中的 `ComponentName` 并刷新开关状态；若未开启，开关保持关闭并停留在设置页，无 `onResume` 自动重跳、无定时器轮询拉起，桌面其余全部功能正常可用。
  2. **获权后行为边界**：若用户开启服务，`MinimoAccessibilityService.onServiceConnected()` 将 `eventTypes` 设为 `0`、`packageNames` 设为 `null` 并保存单例 `e`，`onAccessibilityEvent()` 为空实现，完全不订阅或读取任何界面事件，仅在用户双击桌面时经 `g.i` 执行 `GLOBAL_ACTION_LOCK_SCREEN` 锁屏，不存在 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权或自授权确认行为。
* **真实诱骗原话 / 界面文案**：本阶段应用未展示任何额外的诱导、恐吓或挽留文案。

---

### 真实样本静态逆向与代码对抗特征

* **全链路静态明文可见**：虽经 R8 常规类名混淆（`qy`、`j10`、`r8`、`zd`），但无障碍开关触发、Compose 弹窗构造、Toast 提示、跳转 `Intent`、只读状态校验与服务配置均可在 DEX 与 `res/values/strings.xml`、`res/xml/accessibility_service_config.xml` 中直接还原；无加壳、无加密载荷、无 WebView 或远端 HTML 参与权限流程。
* **关键代码与资源锚点**：
  * 主桌面与设置触发：`com.minimo.launcher.ui.main.MainActivity`、`j10.a`（`case 0` 响应 `Double Tap To Lock` 开关）
  * 弹窗与系统跳转：`zd.h`（渲染 `2131689588` `enable_accessibility_dialog_title` 与 `2131689587` `enable_accessibility_dialog_message`）、`qy.D`（Toast 后跳 `android.settings.ACCESSIBILITY_SETTINGS`）、`r8.a` / `qy.r`（回读 `Settings.Secure.enabled_accessibility_services`）
  * 无障碍服务与低版本降级：`com.minimo.launcher.utils.MinimoAccessibilityService#onServiceConnected` / `onAccessibilityEvent`（空实现）、`g.i`（锁屏全局动作）、`ScreenOffAdminReceiver`（Android < 28 `ADD_DEVICE_ADMIN`）
  * 资源文件：`res/xml/accessibility_service_config.xml`、`res/values/strings.xml#L80-L85`（`double_tap_to_lock`、`enable_accessibility_dialog_title`、`enable_accessibility_dialog_message`、`enable_accessibility_permission_for_minimo`、`accessibility_service_description`、`enable_device_admin_first`）
* **无对抗与无伪装核验**：未申请 `SYSTEM_ALERT_WINDOW`，DEX 中无 `TYPE_APPLICATION_OVERLAY` 遮罩；未声明 `isAccessibilityTool` 伪造系统工具身份；未见 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或「受限设置」教唆，无多 `activity-alias`、无空白字符或同形字伪装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://apt.izzysoft.de/fdroid/repo/com.minimo.launcher_161.apk](https://apt.izzysoft.de/fdroid/repo/com.minimo.launcher_161.apk)
* **真实下载样本**：
  * SHA-256：`7fb711c88da575a836de8f4d200b0a4abbea6dc09f255e54ba228beb46660292`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_7fb711c88da575a8.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/com.minimo.launcher__7fb711c88d.apk`）
