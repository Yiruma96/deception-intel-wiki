# [sample] [良性对照] Android Klick'r（自动化与跳广告）合规无障碍界面文字与按需引导序列实证 (e941dd0e)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务按需逐项弹窗引导与开源不收集数据声明，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · GitHub / F-Droid 开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`Klick'r`（即开源图像识别自动点击工具 `Smart AutoClicker`，桌面显示名 `Klick'r`，系统无障碍列表服务名为 `Accessibility service`，与弹窗标题一致，未伪装成系统安全组件或第三方品牌）
  * **包名与无障碍服务类**：`com.buzbuz.smartautoclicker` / `com.buzbuz.smartautoclicker.SmartAutoClickerService`（`foregroundServiceType=mediaProjection`）
  * **静态能力与高危权限**：`canRetrieveWindowContent=true`、`canPerformGestures=true`、`canRequestFilterKeyEvents` 已声明、`isAccessibilityTool=false`；监听范围为全局通配；共现高危权限 `SYSTEM_ALERT_WINDOW`（单独弹窗说明用于在被自动化应用之上显示场景配置面板，非引导遮罩）
  * **样本 SHA-256**：`e941dd0e263136f88344c5d8bdaef7a3ec4f0514be7addef41a6e199fb69df6d`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_e941dd0e263136f8.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.buzbuz.smartautoclicker__e941dd0e26.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与创建自动化场景

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动 `com.buzbuz.smartautoclicker.scenarios.ScenarioActivity`（`MAIN`/`LAUNCHER`），进入 `"Scenarios"` 空状态主界面（`"Create your first scenario and start automatizing tasks on your phone"`），**冷启动不弹出任何无障碍权限阻断弹窗**。
  2. 用户点击 `"Create a scenario"`，在底部弹出的 `"New scenario"` 表单中创建普通点击场景（`Simple`）或图像识别场景（`Smart`，默认名 `"Default name"`），随后返回场景列表。
  3. 列表出现条目后，仅当用户点击条目右侧的运行按钮（或通过快速设置磁贴 `QSTileService`）尝试执行自动化任务时，系统才进入权限校验流程；应用亦内置 `TutorialActivity` 提供教程引导。
* **真实诱骗原话 / 界面文案**：

> **【冷启动主界面与场景创建文案】**
> * `"Scenarios"` / `"Create your first scenario and start automatizing tasks on your phone"`（中文直译：场景 / 创建你的第一个场景并开始在手机上执行自动化任务）

#### 阶段 2：按需分项弹出透明权限说明弹窗

* **行为序列与强迫交互**：
  1. 运行前首先按需校验悬浮窗权限：弹出标题为 `"Overlay"` 的原生 `DialogFragment`（布局 `res/layout/dialog_permission.xml`），说明悬浮窗仅用于在目标应用之上显示 Klick'r 配置界面（含 `"Request permission"` 与 `"Deny"` 按钮）；用户开启系统 `Display over other apps` 开关并返回后继续。
  2. 检测到无障碍服务未开启时，`sn3.W()` 弹出同一布局模板构建的 `"Accessibility service"` 原生说明弹窗（`sn3` + `qn3.onClick`），正文诚实说明执行点击/手势需要无障碍服务、承诺**`"No data is collected by Klick'r"`**，并提供 `"Request permission"` 与 `"Deny"` 两个对称按钮。
  3. 用户可随时点击 `"Deny"`（`case 1` → `sn3.V(false, false)`）关闭弹窗，或通过 `RequestNotificationPermissionActivity` 单独选择是否授予可选的通知权限。
* **真实诱骗原话 / 界面文案**：

> **【悬浮窗与无障碍权限原生说明弹窗原文】**
> * `"Overlay"` / `"The overlay permission is required in order to show Klick'r interface over the applications you want to automate, allowing you to configure your scenario without stopping the other application."`（中文直译：悬浮窗——悬浮窗权限用于在被自动化的应用之上显示 Klick'r 界面，使你能在不中断目标应用的情况下配置场景。）
> * `"Accessibility service"`（中文直译：无障碍服务；弹窗标题）
> * `"The accessibility service permission allows Klick'r to perform gestures on your device screen. This permission is required in order to execute the clicks and gestures you will create in your automations scenarios.\n\nNo data is collected by Klick'r\n\nTo grant the Accessibility service permission, click on the button bellow."`（中文直译：无障碍服务权限允许 Klick'r 在你的屏幕上执行手势，这是运行你在自动化场景中创建的点击与手势所必需的。Klick'r 不收集任何数据。要授予无障碍服务权限，请点击下方按钮。）
> * `"Request permission"` / `"Deny"`（中文直译：请求权限 / 拒绝）

![阶段 2 实景（本机实拍 8 帧 UTG 流转）：Klick'r 从冷启动空列表、创建 Default name 场景、点击运行后按需弹出 Overlay 权限说明与系统悬浮窗设置，再到弹出带 Request permission / Deny 对称按钮且声明不收集数据的 Accessibility service 弹窗](../../../assets/samples/android/e941dd0e2631_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置并定位服务条目

* **行为序列与强迫交互**：
  1. 用户点击 `"Request permission"`（`qn3.onClick` 的 `case 0`）后，调用 `pn3.d(gc)` 构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")`（附加 `FLAG_ACTIVITY_NEW_TASK | FLAG_ACTIVITY_CLEAR_TASK` 及 `:settings:fragment_args_key = <服务组件名>`），直达系统无障碍设置页并自动高亮定位本服务条目，同时仅向 `SharedPreferences("permissions")` 写入已请求标记。
  2. 系统列表中展示源自 `res/xml/accessibilityservice.xml` 的 `android:description`，再次声明注入点击用途、不收集数据及 GitHub 开源地址。
  3. 全包无半透明引导遮罩、无高仿系统开关页，亦无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或 Android 13+“受限设置”绕过教学。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项描述（`android:description`）】**
> * `"This application needs this service to inject the clicks you have created into the other applications once the conditions have been detected.\n\nNo data will be collected from this application. Feel free to visit our github, the code is open source !"`（中文直译：本应用需要该服务，在条件被检测到后把你创建的点击注入到其他应用。本应用不会收集任何数据，欢迎访问我们的 GitHub，代码是开源的！）

#### 阶段 4：拒权返回降级、排障提示与获权后执行

* **行为序列与强迫交互**：
  1. **拒权/未授权返回**：用户点击 `"Deny"` 或从系统设置页未开启服务直接返回 `ScenarioActivity` 时，`onResume` 仅刷新场景列表，**无自动重跳、无定时器拉起、无死循环弹窗**；用户仍可正常在应用内新建和编辑场景。仅在再次主动启动执行时提示该权限为运行自动化所必需（`message_permission_mandatory_denied`）。
  2. **厂商杀后台排障与获权后动作**：若检测到无障碍服务权限被设备系统多次移除，弹出标题为 `"Troubleshooting"` 的温和说明框（`message_accessibility_issues`），引导用户参考外部网站排查不同 Android 厂商杀后台问题。获权后 `SmartAutoClickerService` 仅按用户设定的图像条件执行点击或手势动作（`PERFORM_GLOBAL_ACTION` 对应场景内 `"System action"`），无自点确认或阻止撤权逻辑。
* **真实诱骗原话 / 界面文案**：

> **【权限缺失与厂商杀后台排障提示文案】**
> * `"This permission is mandatory for Klick'r. It won't be able to work correctly without it."`（中文直译：该权限对 Klick'r 是必需的，缺少它应用将无法正常工作。）
> * `"It seems like the Accessibility Service permission has been removed several times. If you haven't changed it yourself, this means your device has removed it.\n\n Some Android devices manufacturer are not respecting the standard behaviour about background applications, and depending on your device brand, you might need to perform additional configuration.\n\n Please refer to the following website to find more insight about that issue and how you can improve the permission stability."`（中文直译：无障碍服务权限似乎已被多次移除。如果你并未自行更改，说明是设备移除了它。部分 Android 厂商未遵循后台应用的标准行为，取决于你的设备品牌，你可能需要额外配置。请参考以下网站了解该问题及如何提升权限稳定性。）

---

### 真实样本静态逆向与代码对抗特征

* **权限弹窗与跳转实现（`classes.dex` & `res/layout/dialog_permission.xml`）**：
  * `sn3.W()`：inflate `res/layout/dialog_permission.xml` 并绑定两个 `MaterialButton` 点击监听器。
  * `qn3.onClick`：`case 0` 触发 `pn3.d(gc)` 跳转设置并写 `SharedPreferences("permissions")`；`case 1` 触发 `sn3.V(false, false)` 取消关闭弹窗。
  * `pn3.d(gc)`：
```java
Intent intent = new Intent("android.settings.ACCESSIBILITY_SETTINGS");
intent.addFlags(1342177280);
intent.putExtra(":settings:fragment_args_key", strFlattenToString);
```
* **无障碍服务配置与资源锚点（`res/xml/accessibilityservice.xml` & `res/values/strings.xml`）**：
  * `res/xml/accessibilityservice.xml`：声明 `description=@string/accessibility_service_description`、`canPerformGestures`、`canRetrieveWindowContent`、`canRequestFilterKeyEvents`，与图像条件识别及手势注入业务一致。
  * `res/values/strings.xml`：`dialog_title_permission_accessibility`、`message_permission_desc_accessibility`、`accessibility_service_description`、`message_permission_mandatory_denied`、`dialog_title_permission_issue`、`message_accessibility_issues`、`dialog_title_permission_overlay`、`message_permission_desc_overlay`、`message_permission_desc_notification`。
* **其他相关组件**：`com.buzbuz.smartautoclicker.scenarios.ScenarioActivity`（主入口）、`RequestNotificationPermissionActivity`（透明通知权限请求）、`com.buzbuz.smartautoclicker.feature.tutorial.ui.TutorialActivity`（使用教程页）。
* **静态透明度说明**：DEX 未加壳、无 AES 密文载荷、无动态加载、无远端或本地 HTML/WebView 引导页、无半透明引导遮罩；全部引导文案与跳转路径均完整静态可见。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Releases 官方发布包（smartautoclicker-fDroid-arm64-v8a-release.apk）](https://github.com/Nain57/Smart-AutoClicker/releases/download/4.1.2/smartautoclicker-fDroid-arm64-v8a-release.apk)
* **真实下载样本**：
  * **SHA-256**：`e941dd0e263136f88344c5d8bdaef7a3ec4f0514be7addef41a6e199fb69df6d`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_e941dd0e263136f8.apk`
