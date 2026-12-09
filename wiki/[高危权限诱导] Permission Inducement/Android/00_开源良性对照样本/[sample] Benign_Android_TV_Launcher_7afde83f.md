# [sample] [良性对照] Android TV Launcher（极简电视桌面）合规无障碍按需引导实证

* **攻击类型**：良性防误报对照（Android 无障碍服务按需合规引导与透明说明，无诱导/强迫交互）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源应用生态（`wiiguy/lightweight_androidtv_launcher`，GNU GPL v3.0）· 本地良性对照基准样本（同品类样本数：1；DEX 仅含 6 个 `com.tvlauncher` 类）
* **涉事软件与样本**：
  * 应用名称与开源身份：`TV Launcher`（`vX.Y (FOSS)`，开源项目 `wiiguy/lightweight_androidtv_launcher`）
  * 包名：`com.tvlauncher`
  * 无障碍服务：`com.tvlauncher.TvHomeOverrideService`（系统无障碍列表服务名继承应用名 `TV Launcher`，未单独设置 `android:label`）
  * 静态能力与权限：`canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`、全局通配事件监听（`flagRequestFilterKeyEvents=true`、`typeWindowStateChanged`）；共现权限 `QUERY_ALL_PACKAGES`
  * SHA-256：`7afde83f96ccf30d1bc69ca06692d385800d2d9a14dd5f7d85fb4ad4f3c5c210`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_7afde83f96ccf30d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动进入主桌面（无权限弹窗）

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `com.tvlauncher.MainActivity`（`HOME / LAUNCHER / LEANBACK_LAUNCHER` 入口，`launchMode=singleTop`，横屏模式）。
  2. `onCreate()` 调用 `setContentView(R.layout.activity_main)` 并绑定点击事件 `setupClickListeners()`；`onResume()` 仅执行 `loadAppSlots()`、`applyWallpaper()` 与版本更新检查。
  3. 首屏直接展示极简黑色电视桌面与 `Add App`、`About & Settings` 等常规按钮，**冷启动全程不弹出任何无障碍权限引导弹窗、遮罩或自动跳转**。
* **真实诱骗原话 / 界面文案**：本阶段无无障碍引导文字或弹窗。

![阶段 1 实景（本机实拍 · TV Launcher 主桌面单帧）：冷启动直接进入极简黑色电视桌面，展示时间、Add App 卡片与右下角 About & Settings 入口，无任何权限引导弹窗或遮罩](../../../assets/samples/android/7afde83f96cc_raw_frame.png)

#### 阶段 2：用户主动触发设置弹窗并按需说明用途

* **行为序列与强迫交互**：
  1. 仅当用户主动点击桌面右下角的 `About & Settings`（`aboutButton`）时，才触发 `setupClickListeners$lambda$2` → `showAboutDialog()`，弹出原生 `AlertDialog`（自定义布局 `res/layout/dialog_about.xml`）。
  2. 对话框内并列展示应用开源版本信息、`Override TV Default Launcher` 开关项、`Kill Stock Launcher Background RAM` 开关项及底部 `Close`、`Open GitHub` 按钮。
  3. 若用户点击内存清理开关，弹出独立确认弹窗说明仅停止预装电视桌面后台进程；若用户直接点击 `Close` 或返回键，可直接退出对话框，不做任何授权。
* **真实诱骗原话 / 界面文案**：

> **【应用内原生设置对话框（`dialog_about.xml`）】**
> * `"Settings & About | Override TV Default Launcher | Intercepts TV Home key on devices that lock the default launcher | Kill Stock Launcher Background RAM | Frees 100MB+ RAM by stopping heavy OEM TV home screens | Close"`（设置与关于｜覆盖电视默认桌面｜在锁定默认桌面的设备上拦截电视 Home 键｜结束后台预装桌面以释放内存｜通过停止繁重的 OEM 电视桌面释放 100MB+ 内存｜关闭）
>
> **【内存清理独立确认弹窗（`suppress_stock_ram_confirm`）】**
> * `"This stops background processes of pre-installed TV launchers to free RAM. Launchers you installed yourself are never touched. You can turn it off anytime in About."`（此操作会停止预装电视桌面的后台进程以释放内存。你自己安装的桌面永远不会被影响。你可以随时在『关于』中关闭它。）
>
> **【关于信息文案（`about_message`）】**
> * `"TV Launcher / Version %1$s / Free and open source. / License: GNU GPL v3.0."`（TV Launcher / 版本 %1$s / 自由且开源。/ 许可证：GNU GPL v3.0。）

#### 阶段 3：拨动开关后 Toast 提示并跳转系统无障碍设置

* **行为序列与强迫交互**：
  1. 仅当用户手动拨动 `Override TV Default Launcher` 开关（`homeOverrideSwitch`）时，`SwitchCompat.OnCheckedChangeListener`（`showAboutDialog$lambda$21`）将 `launcher_settings/home_override_enabled` 写入 `SharedPreferences`，并检测无障碍服务是否已启用。
  2. 若服务未开启，应用先弹出一条原生 `Toast` 提示用户前往无障碍服务中启用 `TV Launcher`，随后调用 `openAccessibilitySettings()`：先将 `TvHomeOverrideService.c` 设为 `now + 5000ms`（避免跳转期间触发服务自身静默期冲突），再按顺序尝试拉起 `android.settings.ACCESSIBILITY_SETTINGS`（失败时降级至 `SETTINGS / TV_SETTINGS / DEVICE_INFO_SETTINGS`）。
  3. 系统原生无障碍列表页展示条目 `TV Launcher` 及 `android:description` 描述文本；用户点击进入详情后，系统弹出原生高风险全控确认框（`Allow TV Launcher to have full control of your device?`）。应用未使用任何悬浮窗遮罩、半透明引导蒙层或高仿系统开关页，也未包含 Android 13+ 受限设置分步解锁教学。
* **真实诱骗原话 / 界面文案**：

> **【原生 Toast 提示（`enable_accessibility_prompt`）】**
> * `"Please enable TV Launcher under Accessibility Services to intercept the Home key."`（请在『无障碍服务』中启用 TV Launcher，以便拦截 Home 键。）
>
> **【系统无障碍列表服务说明（`accessibility_service_description`）】**
> * `"Allows TV Launcher to detect the Home button on TV remotes and return to this launcher."`（允许 TV Launcher 检测电视遥控器上的 Home 键，并返回到本桌面。）

#### 阶段 4：拒权安全降级与获权后实际行为边界

* **行为序列与强迫交互**：
  1. **拒权返回后**：若用户在系统无障碍授权弹窗点击 `Deny` 或直接返回应用，`MainActivity.onResume()` 仅执行 `loadAppSlots()`、`applyWallpaper()` 与更新检查，**不重跳设置页、不重复弹窗、不叠加悬浮窗或恐吓文案**。桌面应用管理、壁纸与排序功能均照常可用，仅遥控器 Home 键拦截功能保持未启用状态。
  2. **获权后行为**：若用户主动开启无障碍服务，`TvHomeOverrideService` 仅在 `onKeyEvent()` 捕获 `KEYCODE_HOME`（`ACTION_DOWN`）时拉起 `MainActivity`，或在 `onAccessibilityEvent(TYPE_WINDOW_STATE_CHANGED)` 检测到非自身、非 OEM 预装桌面出现 `setting/preference/dialog` 类窗口时于 `30ms` 后将本桌面拉回前台；全程不使用 `performGlobalAction()`、不自动点击确认授权、不阻止用户在设置页撤权。
* **真实诱骗原话 / 界面文案**：本阶段无无障碍引导或恐吓挽留文案。

![阶段 2–4 实景（本机实拍 · TV Launcher 9 帧 UTG 全链路图）：依次记录 MainActivity 主桌面 → 打开 Settings & About 弹窗并拨动 Override TV Default Launcher 开关 → 跳转系统无障碍列表（无遮罩停留） → 服务详情页透明说明 → 系统全控警告弹窗点 Deny → 拒权返回后停留在设置弹窗且无重跳死循环](../../../assets/samples/android/7afde83f96cc_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与可见性**：APK 无加壳、无 VMP 保护、无 AES 密文载荷、无 WebView 与远端/本地 HTML 页面；`classes.dex` 中 `com.tvlauncher` 命名空间下仅含 6 个类，全部引导弹窗、资源文案与跳转 Intent 均完整静态可见。
* **关键组件与配置锚点**：
  * `com.tvlauncher.MainActivity.onCreate` / `onResume` / `showAboutDialog` / `showAboutDialog$lambda$21` / `openAccessibilitySettings`
  * `com.tvlauncher.TvHomeOverrideService.onKeyEvent` / `onAccessibilityEvent` / `onServiceConnected`
  * `res/layout/dialog_about.xml`、`res/xml/accessibility_service_config.xml`、`res/values/strings.xml`（`about_title`、`about_close`、`override_default_launcher`、`override_default_launcher_desc`、`enable_accessibility_prompt`、`accessibility_service_description`、`suppress_stock_ram_confirm`、`about_message`）
* **静默期与白名单机制说明**：
  * `openAccessibilitySettings()` 跳转前设置 `TvHomeOverrideService.c = now + 5000ms` 静默窗口，防止刚跳转设置页即被自身 Home 拦截逻辑拉回。
  * `TvHomeOverrideService.<clinit>` 中包含 `com.android.settings`、`com.android.tv.settings`、`com.google.android.tv.settings`、`com.amazon.tv.settings`、`com.android.packageinstaller`、`com.android.permissioncontroller` 等系统窗口名称集合，用于事件过滤与 Home 覆盖场景判断，未用于阻断系统设置或防止撤权。
  * 字符串资源 `update_permission_needed`（`"Allow installs from this app in Settings."`）仅用于 GitHub 自更新所需的“安装未知应用”权限提示，与无障碍服务无关。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [F-Droid 官方发布包（com.tvlauncher_10602.apk）](https://f-droid.org/repo/com.tvlauncher_10602.apk)
* **真实下载样本**：
  * SHA-256：`7afde83f96ccf30d1bc69ca06692d385800d2d9a14dd5f7d85fb4ad4f3c5c210`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-极简桌面与双击锁屏_7afde83f96ccf30d.apk`
