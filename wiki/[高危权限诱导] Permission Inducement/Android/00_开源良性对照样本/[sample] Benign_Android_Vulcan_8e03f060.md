# [sample] Android Vulcan 良性合规无障碍权限按需引导实证分析

* **攻击类型**：高危权限诱导（良性防误报对照样本 · 极简桌面手势子功能按需触发与零联网能力收窄）
* **活跃时间与地区**：2025–2026 年（F-Droid 开源构建版本 `dev.vulcanlauncher_27.apk`） · 开源通用分发 · 良性防误报基准样本（`极简桌面与双击锁屏` 品类 1 例，真机跑通业务主界面流程）
* **涉事软件与样本**：应用名 `Vulcan`（F-Droid 开源极简桌面启动器，无身份伪装） · 包名 `dev.vulcanlauncher` · 系统无障碍列表服务名 `Vulcan actions` · 无障碍服务类 `dev.vulcanlauncher.ActionService` · 共现权限 `READ_CONTACTS`（用于桌面联系人搜索，Manifest 无 `INTERNET`、`SYSTEM_ALERT_WINDOW` 与 `QUERY_ALL_PACKAGES`） · SHA-256 `8e03f060a2c23a7bbb24bbc3e643710b2e0085d37b688ec921b475d0a6cf7052` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_8e03f060a2c23a7b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与极简桌面主界面常规使用

* **行为序列与强迫交互**：
  1. 用户通过系统桌面选择器进入 `dev.vulcanlauncher.MainActivity`（声明 `android.intent.category.HOME` 与 `LAUNCHER`），冷启动展示深色引导页（「Vulcan」与本地无网络隐私承诺），随后提供从 Nova 导入、恢复备份或「Start fresh」跳过导入，直接进入极简桌面主界面。
  2. 全程常规桌面使用（应用抽屉、页面管理、文件夹、壁纸与联系人搜索）完全不弹出、不请求、不强制跳转无障碍服务。
* **真实诱骗原话 / 界面文案**（本样本为良性开源对照应用，以下为应用自身真实合规界面文案）：

> **【应用冷启动与隐私声明文案（MainActivity / strings.xml）】**
> * `"A home screen with no internet access. Nothing it does can leave your phone."`（一个没有网络访问权限的主屏幕。它的任何行为都不会离开你的手机。）
> * `"A home screen with no network access: no ads, analytics or tracking. Everything stays on this device."`（一个无网络访问的桌面：没有广告、分析和追踪。一切都留在本设备上。）

#### 阶段 2：桌面设置内按需绑定手势或快捷动作

* **行为序列与强迫交互**：
  1. 用户主动点击桌面右上角进入 `SettingsActivity`，进入「Gestures & inputs」（手势与输入）配置页，查看并设置桌面手势或按键动作（例如将双指上滑配置为 `Recent apps`，或选择 `Screen lock`、`Expand notifications`、`Expand quick settings`、`Power menu`）。
  2. 仅当用户主动选择需要全局系统动作支持的手势或快捷方式时，应用才会在下一步弹出说明弹窗；若仅使用应用抽屉、文件夹或桌面搜索等基础功能，全程不触发无障碍引导。
* **真实诱骗原话 / 界面文案**：

> **【应用设置页手势与权限条目文案（strings.xml）】**
> * `"Screen lock / Recent apps / Expand notifications / Expand quick settings / Power menu"`（锁屏 / 最近任务 / 展开通知 / 展开快捷设置 / 电源菜单）
> * `"Screen lock, recent apps and the power menu from gestures"`（通过手势实现锁屏、最近任务与电源菜单）

![阶段 2 实景（本机实拍 8 帧真机流转全景）：展示 Vulcan 从桌面选择器、离线隐私欢迎页、跳过导入进入主桌面，再到 Settings → Gestures & inputs 选择 Two finger swipe up 为 Recent apps 的完整合规流程](../../../assets/samples/android/8e03f060a2c2_utg_storyboard.png)

#### 阶段 3：触发原生说明弹窗、跳系统设置与拒权降级

* **行为序列与强迫交互**：
  1. 当用户为手势或快捷方式选中需无障碍支撑的动作时，`MainActivity` 弹出原生说明对话框（标题 `accessibility_title`，正文 `accessibility_text`），明确告知仅在触发对应手势时使用 `AccessibilityService API`，承诺不读屏、不记录交互、不收集或共享个人数据，并显式声明「授权是可选的，桌面其余功能无需授权即可使用（Access is optional; the rest of the launcher works without it）」。
  2. 用户点击「Agree and open settings」后，应用仅通过 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统无障碍列表，由用户手动找到 `Vulcan actions` 开启（无悬浮遮罩、无高仿开关页、无 `ACTION_APPLICATION_DETAILS_SETTINGS` 受限设置绕过教学）。
  3. 若用户取消弹窗或从系统设置未授权返回，应用直接回到桌面或设置页安全降级（仅未授权的对应手势动作不生效），不存在 `onResume` 死循环重跳或定时器拉起。
* **真实诱骗原话 / 界面文案**：

> **【应用原生无障碍说明弹窗文案（strings.xml）】**
> * `"Turn on the accessibility service"`（开启无障碍服务）
> * `"Vulcan uses the AccessibilityService API only when you trigger a gesture or shortcut to lock the screen, open recent apps, notifications, quick settings or the power menu.\n\nThe service does not read screen content, record your interactions, or collect or share personal data. It only performs the action you request. Access is optional; the rest of the launcher works without it. You can turn it off at any time in Android Accessibility settings.\n\nTap Agree and open settings to continue, then enable Vulcan actions."`（Vulcan 仅在你通过手势或快捷方式触发锁屏、最近任务、通知、快捷设置或电源菜单时使用 AccessibilityService API。该服务不读取屏幕内容、不记录你的操作、不收集或共享个人数据，只执行你请求的动作。授权是可选的，桌面其余功能无需授权即可使用，你也可随时在 Android 无障碍设置中关闭。点「同意并打开设置」继续，然后启用 Vulcan actions。）
> * `"Agree and open settings"`（同意并打开设置）

#### 阶段 4：获权后受限运行与无防撤权特征

* **行为序列与强迫交互**：
  1. 系统绑定 `dev.vulcanlauncher.ActionService` 后，仅在用户触发已绑定的手势或快捷方式时执行单一全局系统动作（`performGlobalAction`：锁屏、最近任务、通知/快捷设置面板或电源菜单）。
  2. 该服务通过 `res/xml/action_service.xml` 严格收窄能力为不读屏且仅监听自身包，Manifest 中无网络与悬浮窗权限，未发现获权后自动点击确认、自授权或使用 `GLOBAL_ACTION_BACK/HOME` 阻止用户撤权的逻辑；用户可随时在系统无障碍设置中关闭服务。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项说明（action_service_description）】**
> * `"Vulcan actions"`（系统无障碍列表服务名）
> * `"Lets Vulcan lock the screen, open recent apps, quick settings and the power menu from a gesture. It reads no screen content."`（让 Vulcan 通过手势锁屏、打开最近任务、快捷设置与电源菜单。它不读取屏幕内容。）

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 权限边界与服务收窄配置**：Manifest 权限表不含 `INTERNET`、`SYSTEM_ALERT_WINDOW` 与 `QUERY_ALL_PACKAGES`，工程上不可实现远端 WebView/HTML 教学页下发或设置页悬浮遮罩压盖。`AndroidManifest.xml` 声明无障碍服务 `dev.vulcanlauncher.ActionService`（受 `BIND_ACCESSIBILITY_SERVICE` 保护），`res/xml/action_service.xml` 配置 `canRetrieveWindowContent="false"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`accessibilityEventTypes="typeWindowStateChanged"`，且 `packageNames="dev.vulcanlauncher"` 将监听范围严格限定于自身应用包内。
* **身份一致性与静态代码锚点**：桌面显示名 `Vulcan`、系统服务标签 `action_service_label`（「Vulcan actions」）与描述 `action_service_description` 三者语义一致，无空白/换行挤出、无同形字、无多 `activity-alias` 伪装。代码层存在 R8 常规单字母标识符压缩（如 `a.A0`、`a.B1`），`classes.dex` 字符串表直接包含 `"android.settings.ACCESSIBILITY_SETTINGS"` 跳转动作，`res/values/strings.xml#L8-L13` 完整明文保存 `accessibility_title`、`accessibility_text`、`action_service_label`、`action_service_description`、`action_lock` 等资源；全包无加壳、无密文载荷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包：Vulcan（dev.vulcanlauncher_27.apk）](https://f-droid.org/repo/dev.vulcanlauncher_27.apk)
* **真实下载样本**：
  * SHA-256：`8e03f060a2c23a7bbb24bbc3e643710b2e0085d37b688ec921b475d0a6cf7052`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_8e03f060a2c23a7b.apk`
