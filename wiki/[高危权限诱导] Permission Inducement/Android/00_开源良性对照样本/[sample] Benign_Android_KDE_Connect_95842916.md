# [sample] [良性对照] Android KDE Connect（系统效率与通用辅助）合规无障碍界面文字与按需引导序列实证 (95842916)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务深层子功能按需引导与可取消合规流程，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · F-Droid / KDE 官方开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`KDE Connect`（桌面显示名 `KDE Connect`，KDE 官方开源跨设备协同项目；无障碍服务未单独声明 `android:label`，系统列表回退显示为应用名 `KDE Connect`，身份三方如实一致，无伪装混淆）
  * **包名与无障碍服务类**：`org.kde.kdeconnect_tp` / `org.kde.kdeconnect.KdeConnectAccessibilityService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=false`；监听范围为全局通配；共现既有业务高危权限 `CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`（均对应跨设备协同既有插件，未与无障碍引导耦合）
  * **样本 SHA-256**：`95842916f30215c56b051d2068b258cfb156de93984a4ea79e7ce250bb22e14f`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_95842916f30215c5.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/org.kde.kdeconnect_tp__95842916f3.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与常规设备管理

* **行为序列与强迫交互**：
  1. 用户冷启动 `org.kde.kdeconnect.ui.MainActivity`，进入已连接/可用设备列表主界面，侧边栏提供配对新设备（`Pair new device`）、`Settings` 与 `About`。
  2. 冷启动及常规浏览设置过程中**不主动弹出任何无障碍权限请求**，剪贴板同步、文件传输、通知同步、多媒体控制等常规功能完全不需要无障碍权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段无障碍引导话术（冷启动仅展示常规设备发现与连接界面）。

![阶段 1 实景（本机实拍真机流转）：KDE Connect 冷启动与设置浏览（设备列表主界面、侧边栏菜单、Settings 页面及未连接 Wi-Fi 提示），全程无任何无障碍诱导弹窗或遮罩](../../../assets/samples/android/95842916f302_utg_storyboard.png)

#### 阶段 2：特定插件触发与可取消说明弹窗

* **行为序列与强迫交互**：
  1. 用户完成桌面端设备配对后，进入 `org.kde.kdeconnect.ui.DeviceFragment` 查看或启用远程输入插件（`Remote input` / `Mouse receiver`、`Remote keyboard`）。
  2. `DeviceFragment#refreshUI$lambda$0$0$0$6$0` 检测到该插件所需的无障碍权限尚未授予时，在插件条目下显示权限需求提示；用户主动点击该提示后，由 `MouseReceiverPlugin#getPermissionExplanationDialog` 或 `RemoteKeyboardPlugin#getPermissionExplanationDialog` 构造并展示 `StartActivityAlertDialogFragment`（原生 `AlertDialogFragment`）。
  3. 弹窗明确包含标题、用途说明正文、正按钮 `"Open accessibility settings"` 与负按钮 `"cancel"`，用户可直接点击 `"cancel"` 关闭弹窗放弃授权。
* **真实诱骗原话 / 界面文案**：

> **【插件权限提示与原生说明弹窗原文】**
> * `"Receive remote mouse movement"`（中文直译：接收远程鼠标移动；弹窗标题）
> * `"To receive touch inputs remotely you need to grant Accessibility permissions"`（中文直译：要远程接收触控输入，你需要授予无障碍权限；插件提示及弹窗正文）
> * `"Open accessibility settings"` / `"cancel"`（中文直译：打开无障碍设置 / 取消；弹窗正负按钮）

#### 阶段 3：单次直达系统无障碍设置页

* **行为序列与强迫交互**：
  1. 用户点击弹窗正按钮 `"Open accessibility settings"` 后，`StartActivityAlertDialogFragment#onCreate` 通过 `ActivityResultLauncher` 启动 `setIntentAction` 指定的系统设置页面 `android.settings.ACCESSIBILITY_SETTINGS`。
  2. 类内设有 `launched` 标志位防止重复拉起，且不经过任何 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转或 Android 13+“受限设置”绕过教学。
  3. 在系统无障碍服务列表中，`KDE Connect` 条目如实展示源自 `res/xml/mouse_receiver_service.xml` 的 `android:description`，无悬浮引导遮罩、无高仿系统开关页。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表条目说明（`android:description`）】**
> * `"Receive remote mouse movement and Keyboard input"`（中文直译：接收远程鼠标移动与键盘输入）

#### 阶段 4：返回重载、良性降级与获权后运行

* **行为序列与强迫交互**：
  1. **取消或未授权返回**：用户点击 `"cancel"` 或从系统设置页未开启服务直接返回 `DeviceFragment` 时，`StartActivityAlertDialogFragment#reloadPluginsOnResultLauncher$lambda$0` 回调重载插件并读取真实授权状态，仅保持远程鼠标/键盘插件禁用，**无 `onResume` 死循环重跳、无 `Timer` 定时拉起、无通知催促**；应用内其余所有插件正常可用。
  2. **获权后行为**：服务启动后 `KdeConnectAccessibilityService#onServiceConnected` 仅加载一个光标视图并通过 `WindowManager.addView` 添加隐藏状态（`setVisibility(8)`）的鼠标指针 View 作为远程光标叠层；`onAccessibilityEvent` 与 `onInterrupt` 均为空实现，不读取屏幕内容、不监听用户操作。`performGlobalAction(1/2/3/21)` 仅在收到已配对桌面端发来的鼠标报文时用于模拟 `BACK`/`HOME`/`RECENTS`/右键，不存在监听设置页或阻断撤权的逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面话术。

---

### 真实样本静态逆向与代码对抗特征

* **无障碍服务实现（`org.kde.kdeconnect.KdeConnectAccessibilityService`）**：
  * `onServiceConnected` 仅 inflate 光标 View（资源 ID `2131492956`）并挂载到 `WindowManager`（初始隐藏，`setVisibility(8)`），绝非引导遮罩；
  * `onAccessibilityEvent` 与 `onInterrupt` 均为空实现——虽在 `res/xml/mouse_receiver_service.xml` 声明了 `canRetrieveWindowContent="true"`（能力超声明），但静态代码证实实际未使用该能力读取界面内容。
* **插件引导与防重跳机制（`classes.dex`）**：
  * `org.kde.kdeconnect.plugins.mousereceiver.MouseReceiverPlugin#getPermissionExplanationDialog` 与 `RemoteKeyboardPlugin#getPermissionExplanationDialog` 复用 `org.kde.kdeconnect.ui.StartActivityAlertDialogFragment`。
  * `StartActivityAlertDialogFragment` 内置 `launched` 标志位、`setIntentAction("android.settings.ACCESSIBILITY_SETTINGS")`、`setReloadPluginsOnResult(true)` 与 `reloadPluginsOnResultLauncher`，实现单次跳转并在返回后客观读取系统真实授权状态。
* **字符串与配置锚点（`res/xml/` & `res/values/strings.xml`）**：
  * `res/xml/mouse_receiver_service.xml`：`android:description=@string/mouse_keyboard_receiver_service_description`（第 210 行）。
  * `res/values/strings.xml`：`mouse_receiver_no_permissions`（第 211 行）、`mouse_receiver_plugin_description`（`0x7f120155`）、`open_accessibility_settings`（`0x7f1201f3`）、`cancel`（`0x7f120060`）。
* **静态透明度说明**：全链路静态明文可见，无加壳、无 AES 密文载荷、无 WebView 或远端/本地 HTML 引导页（仅 `StartActivityAlertDialogFragment.onCreate` 方法体未逐行反编译，其单次启动与结果回调行为由类字段及 Builder 配置完整支撑）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（org.kde.kdeconnect_tp_13703.apk）](https://f-droid.org/repo/org.kde.kdeconnect_tp_13703.apk)
* **真实下载样本**：
  * **SHA-256**：`95842916f30215c56b051d2068b258cfb156de93984a4ea79e7ce250bb22e14f`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_95842916f30215c5.apk`
