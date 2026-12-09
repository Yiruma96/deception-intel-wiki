# [sample] [良性对照] Android CClauncher（极简桌面与双击锁屏）合规无障碍引导与深层功能按需触发实证

* **攻击类型**：高危权限诱导（Android 无障碍服务）— 良性防误报对照样本（冷启动零无障碍索权，仅在设置页开启双击锁屏时弹出 Compose 透明说明对话框）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（良性对照基准池，同品类实样 1 个）
* **涉事软件与样本**：
  * **应用名称 / 桌面显示名 / 无障碍服务标签**：`CClauncher`（版本 v10.7.20，F-Droid 开源极简桌面，三方身份完全一致）
  * **应用包名**：`app.cclauncher`
  * **无障碍服务类名**：`app.cclauncher.helper.MyAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`canRequestFilterKeyEvents=False`、`isAccessibilityTool=False`（全局通配，未限定 `packageNames`）；共现权限 `QUERY_ALL_PACKAGES`
  * **样本 SHA-256**：`26c02047aaaaa84ab51882244d6d0fe28b4869999db781f18ddca9182bf5986d`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_26c02047aaaaa84a.apk`（本地落盘文件：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.cclauncher__26c02047aa.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实界面文案 × 对应实景截图）

> 注：本篇为开源良性防误报对照样本，以下按“冷启动常规桌面与设置入口 → 深层子功能开关触发透明说明对话框 → 跳转系统无障碍页手动授权 → 拒权降级与最小化锁屏边界”四阶段还原其实际端侧交互链路；引用块内均为该应用及系统界面实际呈现的原文文案。

#### 阶段 1：冷启动常规桌面与设置页业务入口（零主动索权）

* **行为序列与交互流转**：
  1. `app.cclauncher.MainActivity` 冷启动后直接进入极简桌面主界面，全程不弹出任何无障碍权限引导窗或强制阻断提示（真机 8 步 UTG 实测从桌面长按进入设置页，依次浏览 General、Appearance、Search settings、System、Backup 等真实可用设置项，均未触发无障碍弹窗或遮罩）。
  2. 仅当用户主动进入 Jetpack Compose 设置页 `app.cclauncher.ui.screens.HomeScreenKt.SettingsScreen` 并操作 `"Double Tap to Lock Screen"` 开关（设置项键名 `cclauncher.settings.setting_double_tap_to_lock_screen`）时，才触发后续无障碍说明弹窗；不开启该功能则永远不会出现任何无障碍申请。
* **界面文案**：

> **【设置页功能开关文案（`res/values/strings.xml` `setting_double_tap_to_lock_screen`）】**
> * `"Double Tap to Lock Screen"`（双击锁屏）

![阶段 1 实景（本机真机 UTG 8 步实测流转图，SHA-256 前缀 `26c02047aaaa`）：冷启动直接进入 CClauncher 空白桌面，长按进入深色 Settings 设置菜单并浏览 General / Appearance / System / Backup 等真实功能项（版本 v10.7.20），全程未默认强拉或阻断索要无障碍权限](../../../assets/samples/android/26c02047aaaa_utg_storyboard.png)

#### 阶段 2：深层功能触发的原生 Compose 说明对话框

* **行为序列与交互流转**：
  1. 用户打开 `"Double Tap to Lock Screen"` 开关后，`SettingsScreen` 组合阶段调用 `app.cclauncher.ui.dialogs.ResizeDialogKt.AccessibilityDisclosureDialog(onDismiss, onConfirm, titleText)`（配置为默认 `DialogProperties(4)`，支持外部点击与返回键取消）。
  2. 对话框正文使用原生文本明确说明：该服务**仅用于双击手势熄屏**，不读取任何屏幕内容、按键、应用数据或个人信息，不采集且不向设备外发送任何数据，用户可随时在 `Android Settings > Accessibility` 关闭，并附带路径引导 `"Turn on CClauncher under Accessibility > Downloaded apps"`。
  3. 对话框提供明确的确认与 `onDismiss` 取消回调，未使用 WebView/HTML、悬浮窗或通知栏承载诱导文字。
* **界面文案**：

> **【原生 Compose 对话框标题与正文（`res/values/strings.xml` `accessibility_disclosure_title` / `accessibility_disclosure` / `_data` / `_disable` / `accessibility_settings_hint`）】**
> * 标题：`"CClauncher accessibility service"`（CClauncher 无障碍服务）
> * 用途说明：`"Please turn on or off CClauncher's accessibility service in your device's settings to enable or disable this feature. Please note that this service is only used to let you turn off your device's screen using the double tap gesture. Our accessibility service does not collect or share any data."`（请在设备设置中开启或关闭 CClauncher 的无障碍服务以启用或停用该功能。请注意，本服务仅用于让你通过双击手势关闭设备屏幕。我们的无障碍服务不收集也不共享任何数据。）
> * 访问范围声明：`"What this service accesses: no screen content, no keystrokes, no app data, and no personal information. Nothing is collected and nothing leaves your device."`（本服务访问的内容：无屏幕内容、无按键记录、无应用数据、无个人信息。不收集任何内容，任何数据都不会离开你的设备。）
> * 随时关闭提示：`"You can turn this service off at any time in Android Settings > Accessibility."`（你可以随时在 Android 设置 > 无障碍 中关闭本服务。）
> * 列表定位提示：`"Turn on CClauncher under Accessibility > Downloaded apps (called Installed services on some devices)."`（在“无障碍 > 已下载的应用”（部分设备称为“已安装的服务”）中开启 CClauncher。）

#### 阶段 3：跳转真实系统无障碍设置页

* **行为序列与交互流转**：
  1. 仅当用户在说明弹窗中点击确认按钮后，才会触发 `ResizeDialogKt$$ExternalSyntheticLambda7.invoke`，执行 `context.startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(FLAG_ACTIVITY_NEW_TASK))`。
  2. 系统无障碍列表内直接以 `@string/app_name`（`"CClauncher"`）作为服务标签展示，服务说明 `android:description` 如实声明仅用于双击锁屏且数据不出设备。
  3. 应用不叠放半透明遮罩或高仿开关页；代码中虽存在位于 `SettingsScreenKt$$ExternalSyntheticLambda54` 的 `APPLICATION_DETAILS_SETTINGS` 跳转，但属常规查看应用信息入口，未用于 Android 13+ 受限设置引导或绕过。
* **界面文案**：

> **【系统无障碍服务列表项与说明（`res/values/strings.xml` `accessibility_service_description`，由 `res/xml/accessibility_service_config.xml` 引用）】**
> * 服务名（`android:label=@string/app_name`）：`"CClauncher"`
> * 服务说明：`"The accessibility permission is required to enable double tap to lock. Any data acquired by CClauncher via this service will not leave your device."`（启用双击锁屏需要无障碍权限。CClauncher 通过该服务获取的任何数据都不会离开你的设备。）

#### 阶段 4：拒权安全降级与极小能力锁屏边界

* **行为序列与交互流转**：
  1. **拒权零循环**：用户取消说明弹窗或从系统无障碍设置页未开启服务直接返回后，`MainActivity$onCreate$4$1#emit` 仅处理屏幕方向与常规默认桌面设置（`MANAGE_DEFAULT_APPS_SETTINGS`），不存在 `onResume` 重跳、定时器轮询或二次弹窗催促；仅双击锁屏不可用，隐藏应用、搜索、壁纸等启动器核心功能全部正常可用。
  2. **获权后极小化能力边界**：`MyAccessibilityService.onAccessibilityEvent` 为空实现（仅调用 `getClass()`，完全不读取界面节点）；在 `accessibility_service_config.xml` 中静态关闭 `canRetrieveWindowContent="false"` 与 `canRequestFilterKeyEvents="false"`；`onStartCommand` 仅当收到 `action == "LOCK_SCREEN"` 时调用 `performGlobalAction(8)`（`GLOBAL_ACTION_LOCK_SCREEN`）执行锁屏，未监听设置页、未调用 `GLOBAL_ACTION_BACK`/`HOME` 阻止用户撤权。

---

### 真实样本静态逆向与代码对抗特征

* **反编译与静态可见性**：DEX 未加壳，Kotlin 与 Jetpack Compose 实现全部可反编译，仅存在 R8 编译生成的 `ExternalSyntheticLambda` 常规短类名，无加密资源、无二阶段载荷、无远端 HTML（注：弹窗确认/取消按钮具体 string key 在定向分析时未映射至资源行，属纯界面文案细节）。
* **关键代码与资源锚点**：
  * 功能开关入口：`app.cclauncher.ui.screens.HomeScreenKt#SettingsScreen`、`app.cclauncher.settings.AppSettingsSchema.<clinit>`（`setting_double_tap_to_lock_screen`）。
  * 原生披露弹窗与跳转：`app.cclauncher.ui.dialogs.ResizeDialogKt#AccessibilityDisclosureDialog`（`DialogProperties(4)`）、`ResizeDialogKt$$ExternalSyntheticLambda7#invoke`（跳转 `android.settings.ACCESSIBILITY_SETTINGS`）。
  * 极小能力无障碍服务：`app.cclauncher.helper.MyAccessibilityService#onServiceConnected` / `#onStartCommand`（仅 `action == "LOCK_SCREEN"` → `performGlobalAction(8)`）/ `#onAccessibilityEvent`（空实现）；`res/xml/accessibility_service_config.xml` 关闭 `canRetrieveWindowContent`、`canRequestFilterKeyEvents` 且未设置 `isAccessibilityTool`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 开源安装包：app.cclauncher_1450.apk](https://f-droid.org/repo/app.cclauncher_1450.apk)
* **真实下载样本**：
  * SHA-256：`26c02047aaaaa84ab51882244d6d0fe28b4869999db781f18ddca9182bf5986d`
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_26c02047aaaaa84a.apk`
  * 原本地良性样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\app.cclauncher__26c02047aa.apk`
