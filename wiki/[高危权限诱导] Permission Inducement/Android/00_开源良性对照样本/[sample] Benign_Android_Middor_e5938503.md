# [sample] [良性对照] Android Middor（系统效率与通用辅助）按需触控回放申请与仅观看降级实证

* **攻击类型**：良性对照样本（Benign Control）· 合规 Android 无障碍权限按需引导（系统效率与通用辅助品类防误报基准）
* **活跃时间与地区**：2025–2026 · F-Droid 开源生态 · 单包代码级静态完整审计与良性对照样本（非恶意攻击事件）
* **涉事软件与样本**：
  * **应用名称与包名**：`Middor` · `org.nktnet.middor`（系统无障碍列表服务名为 `Middor Touch`，与桌面名 `Middor` 如实对应，无伪装、无多 `activity-alias`）
  * **无障碍服务类名**：`org.nktnet.middor.services.MirrorInputService`（另有前后台镜像服务 `MirrorService`）
  * **服务静态能力位**：`canRetrieveWindowContent="false"`、`canPerformGestures="true"`、`isAccessibilityTool="false"`、`accessibilityEventTypes="typeTouchInteractionEnd|typeTouchInteractionStart"`、未限定 `packageNames`；`android:description` 如实声明仅用于镜像期间拦截并回放手势、不读取窗口内容且不存储不共享数据
  * **共现高危权限**：`SYSTEM_ALERT_WINDOW`（仅用于屏幕镜像悬浮层显示自身功能，不用于遮罩引导系统设置页）
  * **样本 SHA-256**：`e5938503b3ef4e591c7101839c2d68c94dc3642ed7dfaf8095ad346c7dbe69f4`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_e5938503b3ef4e59.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动主页与常规镜像功能入口（无权限强拉）

* **行为序列与强迫交互**：
  1. 用户点击桌面图标启动主入口 `org.nktnet.middor.MainActivity`（声明 `LAUNCHER`、`singleTask`，为 Compose 单 Activity 应用）。
  2. `MainActivity.onCreate` 渲染应用首页，提供「开始镜像悬浮显示（`Start Mirror Display Overlay`）」、「使用说明（`Instructions`）」与「帮助（`Help`）」等常规功能入口；冷启动不弹出任何无障碍强制提示，不直接跳转系统设置，用户可自由浏览或退出。
* **真实诱骗原话 / 界面文案**：

> **【主页（MainActivity）功能入口按钮文案（res/values/strings.xml）】**
> * `"Start Mirror Display Overlay"` / `"Instructions"` / `"Help"`（开始镜像悬浮显示 / 使用说明 / 帮助）

#### 阶段 2：设置页 Permissions 分区与帮助页透明说明

* **行为序列与强迫交互**：
  1. 用户自主进入设置页 `Permissions` 分区（`settings_permissions_title`），查看 `Accessibility` 权限行（`settings_accessibility_permission_label`）及右侧的 `Request` 按钮（`settings_request_text_button`），同区还并列 `Overlay` 悬浮窗行与标记为可选（Optional）的 `Notifications` 行。
  2. 页面说明文案与帮助页（`Help`）均明确告知：启用 `Middor Touch` 仅用于在镜像画面上支持触控回放，**「仅观看镜像（view-only mirroring）不需要开启无障碍，可跳过此步」**；设置页触控开关说明亦明确指出关闭该项即退回仅观看模式并阻止对被隐藏应用的触摸。用户可选择点击 `Request`，也可直接跳过或放弃。
* **真实诱骗原话 / 界面文案**：

> **【设置页 Permissions 分区与帮助页（res/values/strings.xml）透明说明原文】**
> * `"Accessibility / Enable Middor Touch in Android Accessibility settings for touch controls. Not needed for view-only mirroring. If it stops working after an update, turn it off and on. / Request"`（无障碍 / 在 Android 无障碍设置中启用 Middor Touch 以使用触控；仅观看镜像不需要。若更新后失效，请关闭再重新开启。 / 申请）
> * `"3. For touch controls, enable Middor Touch in Android Accessibility settings. Skip this for view-only mirroring."`（3. 如需触控，请在 Android 无障碍设置中启用 Middor Touch。仅观看镜像可跳过此步。）
> * `"Enable Middor Touch in Android Accessibility settings to tap and swipe the mirror. Gestures replay after you lift your fingers. Turning this off makes the mirror view-only and blocks touches to the hidden app. Restart to apply."`（在 Android 无障碍设置中启用 Middor Touch 后即可点击和滑动镜像。手势会在你抬指后回放。关闭此项后镜像变为仅观看，并阻止对被隐藏应用的触摸。重启后生效。）
> * `"Overlay / Required to show the mirror over other apps. / Request"`（悬浮窗 / 用于在其他应用之上显示镜像。 / 申请）
> * `"Open Settings and grant %1$s the overlay permission. This is for displaying an overlay over other apps."`（打开设置并为 %1$s 授予悬浮窗权限，用于在其他应用之上显示悬浮层。）
> * `"To exit, tap on the red Close (×) icon in the configured corner of the overlay (top right by default). Alternatively, you can pull down on your status bar and tap the notification."`（退出时，点击悬浮层指定角落（默认右上角）的红色关闭（×）图标；也可以下拉状态栏并点击通知退出。）

![阶段 2 实景（良性同序列对照参照 · 开源工具 SuperFreezZ 8 步真机 UTG）：展示同类开源合规工具的按需透明引导序列——正常进入欢迎页与主界面且全程不强迫跳设置，仅在用户主动选择自动冻结等子功能时弹出透明用途说明对话框并保留 CANCEL 取消通道](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：按需跳转系统原生无障碍设置与权限入口

* **行为序列与强迫交互**：
  1. 当用户点击 `Accessibility` 行的 `Request` 按钮后，协程分支 `r41.a` 构造 `new Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并调用 `startActivity` 跳转系统无障碍服务列表页。
  2. 系统列表中显示服务条目 `Middor Touch` 及其 `android:description` 描述，完整说明仅拦截并回放手势、不读取窗口内容且不存储或共享手势数据，关闭触控或服务即可停止回放；应用不叠放引导遮罩、不伪造系统开关页，由用户自主手动开关。
  3. 此外，用户点击 `Overlay` 行 `Request` 时，`r3.a` 跳转 `android.settings.action.MANAGE_OVERLAY_PERMISSION`；点击 `App Info`（`settings_app_info`）时，`r3.a` 跳转 `android.settings.APPLICATION_DETAILS_SETTINGS`，后者仅作普通应用详情入口，不含任何教唆开启 Android 13+「受限设置」的分步话术。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项描述（res/values/strings.xml#accessibility_service_description）】**
> * `"Middor Touch"`（系统无障碍列表服务名称）
> * `"Enables touch controls by intercepting and replaying your gestures while mirroring. Does not read accessibility window content or store or share gesture data. Turn off touch controls or this service to stop replay."`（在镜像期间通过拦截并回放你的手势来启用触控。不读取无障碍窗口内容，不存储也不共享手势数据。关闭触控功能或本服务即可停止回放。）
> * `"App Info"`（应用信息——设置页普通详情入口文案）

#### 阶段 4：拒权返回仅观看降级与获权后最小化手势回放

* **行为序列与强迫交互**：
  1. **拒权或返回行为**：若用户未开启 `Middor Touch` 即返回应用，页面仅依据 `MirrorInputService` 连接状态在界面刷新内联状态文本提示（非弹窗），无 `onResume` 死循环重跳、无定时器拉起、无悬浮遮罩施压；用户可直接忽略提示继续使用「仅观看镜像」模式。
  2. **获权后行为边界**：系统绑定 `MirrorInputService` 后，服务仅监听 `typeTouchInteractionStart` 与 `typeTouchInteractionEnd` 事件用于镜像触控回放，`canRetrieveWindowContent="false"`、`canPerformGestures="true"`；不阻止用户关闭服务，不含 `GLOBAL_ACTION_BACK`/`HOME` 撤权对抗或自点确认逻辑。
* **真实诱骗原话 / 界面文案**：

> **【未授权返回后的内联状态提示（res/values/strings.xml）】**
> * `"Middor Touch is unavailable. Check Accessibility."`（Middor Touch 不可用，请检查无障碍设置。）
> * `"Enable Middor Touch in Accessibility settings."`（请在无障碍设置中启用 Middor Touch。）

---

### 真实样本静态逆向与代码对抗特征

* **精简清晰的静态结构**：APK 自身仅包含 `MainActivity`、`MirrorInputService`、`MirrorService` 三个核心业务类（其余为 R8 混淆后的 Compose/AndroidX 框架代码）；`assets/` 下仅存在 `dexopt/` 目录，无 HTML、无 WebView、无远端页面、无加壳或密文载荷。所有引导文案明文位于 `res/values/strings.xml`。
* **关键代码与资源锚点**：
  * 入口与系统跳转：`org.nktnet.middor.MainActivity.onCreate`、`r41.a`（`new Intent("android.settings.ACCESSIBILITY_SETTINGS").startActivity`）、`r3.a`（构造 `MANAGE_OVERLAY_PERMISSION` 与 `APPLICATION_DETAILS_SETTINGS`）
  * 无障碍服务实现：`org.nktnet.middor.services.MirrorInputService.c` / `MirrorInputService.e`、`ok0.onTouchExplorationStateChanged`（仅作连接状态观测）
  * 配置文件与文案：`res/xml/mirror_accessibility_service.xml`（`accessibilityEventTypes="typeTouchInteractionEnd|typeTouchInteractionStart"`、`canRetrieveWindowContent="false"`、`canPerformGestures="true"`、`isAccessibilityTool="false"`）、`res/values/strings.xml#L3-L49`（`button_start_mirror_display`、`settings_accessibility_permission_label`、`settings_accessibility_permission_info`、`help_accessibility_step`、`settings_touch_controls_note`、`settings_accessibility_not_connected` 等）
* **无对抗与无伪装核验**：显式声明 `isAccessibilityTool="false"`，无空白/换行挤出警告、无同形字、无多 `activity-alias` 伪装；悬浮窗权限仅用于镜像展示窗口（退出方式含右上角红色关闭按钮及通知栏 `Exit` 按钮），未用于遮挡或诱导系统设置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/org.nktnet.middor_9.apk](https://f-droid.org/repo/org.nktnet.middor_9.apk)
* **真实下载样本**：
  * SHA-256：`e5938503b3ef4e591c7101839c2d68c94dc3642ed7dfaf8095ad346c7dbe69f4`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_e5938503b3ef4e59.apk`（原良性样本库路径：`datasets/android/样本库/良性样本/org.nktnet.middor__e5938503b3.apk`）
