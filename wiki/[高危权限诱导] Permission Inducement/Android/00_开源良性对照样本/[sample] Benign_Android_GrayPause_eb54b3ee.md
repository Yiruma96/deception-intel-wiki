# [sample] [良性对照] Android GrayPause（专注自律与防沉迷管控）合规无障碍界面文字与按需引导序列实证 (eb54b3ee)

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 无障碍服务按需透明引导与可跳过合规流程，无恶意诱骗或强迫交互）
* **活跃时间与地区**：2025–2026（开源软件活跃期） · F-Droid 开源分发（全球开源对照基准库，属防误报基准实样，无涉案金额或恶意感染指标）
* **涉事软件与样本**：
  * **应用名称与真实身份**：`GrayPause`（桌面显示名 `GrayPause`，系统无障碍列表服务名 `GrayPause color apps`，F-Droid 开源专注自律/灰度防沉迷工具，三方身份如实一致，无空白/同形字/多 `activity-alias` 伪装）
  * **包名与无障碍服务类**：`com.lpw.graypause` / `com.lpw.graypause.AppWatchService`
  * **静态能力与高危权限**：`canRetrieveWindowContent=false`、`canPerformGestures=false`、`isAccessibilityTool=false`；监听 `TYPE_WINDOW_STATE_CHANGED`，监听范围为全局通配；无共现高危权限（灰度调节功能按需引导通过 Shizuku 或 `adb` 授予 `WRITE_SECURE_SETTINGS`）
  * **样本 SHA-256**：`eb54b3ee0b2aaa3aab14986b78e6b4ac7a149e78e889c6ba10a310ab6af76d09`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_eb54b3ee0b2aaa3a.apk`（数据集原路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/com.lpw.graypause__eb54b3ee0b.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动与主界面常规使用

* **行为序列与强迫交互**：
  1. 用户冷启动 `com.lpw.graypause.MainActivity`（`LAUNCHER`，`singleTop`），`onCreate()` 仅常规申请通知权限 `POST_NOTIFICATIONS`，随后以纯代码动态构建 `ScrollView + LinearLayout` 主界面并调用 `b()` / `h()` 刷新状态，**不自动弹出无障碍弹窗、不强制跳转系统设置**。
  2. 主界面展示两个非阻塞式条件内联卡片（`MainActivity.i()` 生成的 2dp 描边圆角卡片）：缺少 `WRITE_SECURE_SETTINGS` 时显示 `"Grayscale permission missing"` 卡片（提供 Shizuku 一键授权按钮或 `"Copy adb command"` 复制按钮）；通知关闭时显示 `"Notifications are off"` 卡片（提供 `"Open notification settings"` 跳转 `android.settings.APP_NOTIFICATION_SETTINGS`）。
  3. 用户可完全忽略卡片或直接浏览计时器、快捷设置磁贴（`"Color break"`）说明与各项控件，无任何弹窗拦截。
* **真实诱骗原话 / 界面文案**：

> **【主界面权限与功能说明卡片文案】**
> * `"Grayscale permission missing\nGrayPause needs \"Write secure settings\" to switch grayscale. Android has no switch for it in Settings, but it only has to be granted once.\n\nEasiest: with the free Shizuku app running, tap the button below.\nOr, from adb:\nadb shell pm grant com.lpw.graypause android.permission.WRITE_SECURE_SETTINGS"`（中文直译：缺少灰度权限：GrayPause 需要“写入安全设置”权限来切换灰度。Android 设置里没有该开关，但只需授权一次。最简单的办法：运行免费的 Shizuku 应用后点击下面的按钮。或者用 adb 命令授权。）
> * `"Notifications are off\nWithout them you won't see the countdown, or the \"Grayscale now\" and \"+5 min\" buttons, during a color break. Timers still work."`（中文直译：通知已关闭：没有通知，你在彩色休息期间看不到倒计时以及“立即灰度”“+5 分钟”按钮。计时器仍然可用。）
> * `"Tips: long-press the app icon for quick timers. The \"Color break\" Quick Settings tile starts a break of the last length you used; tap it again to end the break early."`（中文直译：提示：长按应用图标可快速起计时。快捷设置磁贴“Color break”会按你上次使用的时长开始一次休息；再次点击可提前结束。）

#### 阶段 2：按需点击应用监视器开关与用途说明

* **行为序列与强迫交互**：
  1. 仅当用户需要使用“特定应用（如相册、相机）保持彩色”的 `Color apps` 联动功能时，才在主界面看到内联按钮 `"Turn on app watcher"`（`this.h`）。
  2. 按钮旁由 `MainActivity#h` 动态渲染透明说明文案，告知该功能需要无障碍服务且仅观察前台应用包名，不查看屏幕内容；用户可跳过该按钮继续使用手动灰度切换与休息计时器。
  3. 用户主动点击 `"Turn on app watcher"` 触发 `b.c#onClick (case 6)`：若检测到用户此前已通过 Shizuku/adb 授予 `WRITE_SECURE_SETTINGS`（`a.c(this)==true`），则直接向 `Settings.Secure` 写入自身服务组件名完成启用；否则发出单次 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转系统设置页。
* **真实诱骗原话 / 界面文案**：

> **【主界面应用监视器引导与按钮文案】**
> * `"Turn on app watcher"`（中文直译：开启应用监视器）
> * `"Keep chosen apps (gallery, camera…) in color. Needs the GrayPause app watcher, an accessibility service that only sees which app is open."`（中文直译：让选定应用（相册、相机…）保持彩色。需要 GrayPause 应用监视器——一个只看到当前哪个应用在运行的无障碍服务。）

![阶段 2 实景（良性机制对照原图 · 开源工具 SuperFreezZ 8 步真机 UTG）：展示同类良性工具按需引导无障碍的合规流转（正常进入欢迎与功能模式界面，仅在选择自动冻结子功能时弹出透明说明用途的对话框并保留 CANCEL 取消出口）](../../../assets/samples/android/09abdca43d35_utg_storyboard.png)

#### 阶段 3：跳转系统原生无障碍列表与实名披露

* **行为序列与强迫交互**：
  1. `b.c#onClick (case 6)` 发出 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 后直接进入系统原生无障碍服务列表页，全过程无悬浮窗叠层、无半透明遮罩、无高仿系统无障碍开关页。
  2. 列表中服务条目直接显示真实名称 `"GrayPause color apps"`，其展开说明由系统读取 `res/xml/accessibility_config.xml` 引用的 `android:description`，内容与主界面说明一致，无恐吓或第三方品牌冒名。
  3. 全包无 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转，不存在 Android 13+“允许受限设置”绕过教学（前述 adb/Shizuku 分步说明仅针对系统设置无开关的 `WRITE_SECURE_SETTINGS`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项说明（`android:description`）】**
> * `"Watches which app is in front so grayscale can be switched off while you use the apps you chose in GrayPause (for example your gallery or camera). It reads only the app name, never screen content."`（中文直译：监视前台是哪个应用，以便在你使用 GrayPause 中选定的应用（例如相册或相机）时关闭灰度。它只读取应用名，从不读取屏幕内容。）

#### 阶段 4：拒权返回降级与获权后边界控制

* **行为序列与强迫交互**：
  1. **拒权/未开启返回**：用户未开启服务直接返回 `MainActivity` 时，仅触发 `onResume → Handler.post(b.n) → MainActivity.h()` 刷新界面状态（`case 6` 另 `postDelayed` 500ms 刷新一次），按钮保持可见供用户自主决定，**无重复跳转、无循环拉起、无弹窗骚扰**；未授权无障碍时用户仍可正常使用手动灰度开关、自定义计时器及 `"Color break"` 快捷设置磁贴。
  2. **获权后运行**：启用后主界面文案切换为状态提示；`AppWatchService#onAccessibilityEvent` 仅处理 `TYPE_WINDOW_STATE_CHANGED`，通过 `getPackageName()` / `getClassName()` 比对已选应用集合并调用 `a.l()` 切换灰度。服务 `onUnbind` 时清空缓存包名并恢复灰度，全程无自点确认、无 `GLOBAL_ACTION_BACK`/`HOME` 阻止撤权行为。
* **真实诱骗原话 / 界面文案**：

> **【获权后主界面状态说明文案】**
> * `"Grayscale switches off while one of these apps is open, and back on when you leave it."`（中文直译：当这些应用之一处于前台时灰度自动关闭，离开后恢复灰度。）

---

### 真实样本静态逆向与代码对抗特征

* **无障碍配置与资源（`res/xml/accessibility_config.xml`、`res/values/strings.xml`）**：`android:description` 引用 `@string/a11y_description`，显式约束 `canRetrieveWindowContent="false"`、无手势注入能力；服务类名为 `com.lpw.graypause.AppWatchService`。
* **纯代码构建界面与状态流（`classes.dex`）**：
  * `com.lpw.graypause.MainActivity#onCreate` / `MainActivity#i()` / `MainActivity#h()`：纯代码构建 `ScrollView + LinearLayout` 界面，无 XML 布局、无 `WebView`、无 `assets` HTML、无加密资源；根据 `a.n(this)` 状态切换 Shizuku 按钮文本（`"Get Shizuku"` / `"Open Shizuku and start it"` / `"Grant with Shizuku"`）。
  * `b.c#onClick`：`case 2` 实现 `"Copy adb command"` 复制；`case 6` 处理 `"Turn on app watcher"` 点击分支，具备 `WRITE_SECURE_SETTINGS` 时直接写 `Settings.Secure`（`enabled_accessibility_services` 与 `accessibility_enabled=1`），否则启动 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `com.lpw.graypause.MainActivity#onResume` / `b.d#run`：仅做单次状态刷新。
  * `com.lpw.graypause.AppWatchService#onAccessibilityEvent` / `onUnbind`：仅监听窗口切换包名并在解绑时恢复灰度。
* **混淆与实现细节说明**：代码经常规 R8 压缩存在单字母类/方法名（如 `b.c`、`b.a`、`a-h`），但不影响关键服务类名与业务逻辑还原；另在 `MainActivity.h()` 的 `enabled_accessibility_services` 循环末尾存在一处恒置 `z = false` 的普通逻辑缺陷（导致获权后 `"Turn on app watcher"` 按钮仍可能显示），属非安全类 UI 缺陷。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.lpw.graypause_6.apk）](https://f-droid.org/repo/com.lpw.graypause_6.apk)
* **真实下载样本**：
  * **SHA-256**：`eb54b3ee0b2aaa3aab14986b78e6b4ac7a149e78e889c6ba10a310ab6af76d09`
  * **样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-专注自律与防沉迷管控_eb54b3ee0b2aaa3a.apk`
