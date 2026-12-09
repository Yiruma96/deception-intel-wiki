# [sample] Android GhostClicker 免无障碍实样 Assistive Touch：悬浮窗逼权循环与伪 GMS 设备管理器寄生案

* **攻击类型**：高危权限诱导 · 免无障碍（Zero-A11y）冷启动悬浮窗无限重跳循环、伪装 Google Mobile Services 设备管理器抗卸载持久化及广告点击欺诈（GhostClicker）
* **活跃时间与地区**：2017 年样本（MalRadar 2014–2021 样本池，对应 Trend Micro 2017 年 8 月披露的 GhostClicker 家族）；具体地理受害地区原文未披露；单包实测体积 1,774,896 字节（单 DEX）
* **涉事软件与样本**：伪装应用 `Assistive Touch`（iOS 风格悬浮球辅助工具）；外层包名 `dto.assistivetouch.touch`，业务命名空间 `zxc.studio.assistivetouch`，`targetSdk=23`；伪装 Google Mobile Services 寄生组件 `com.google.android.gms.logs.b`（`DeviceAdminReceiver`，标签 `Plus Service`，复用 `abc_scrubber_control_to_pressed_mtrl_005` 图标，策略文件 `res/xml/admin.xml`）、`com.google.android.gms.logs.c`、`com.google.android.gms.logs.Logger`、`com.google.android.gms.b.w#l`；签名证书主体 `Common Name: which, Organizational Unit: do, Organization: device., Country: MS`；恶意家族 `GhostClicker`；包内包含三方 Google Ads SDK MRAID 资源 URL（`hxxps://googleads[.]g[.]doubleclick[.]net/mads/static/mad/sdk/native/mraid/v2/...`）；Manifest 声明 21–22 项权限，含 `SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`WRITE_SETTINGS`、`DISABLE_KEYGUARD`、`CALL_PHONE`、`CAMERA`（未声明 `BIND_ACCESSIBILITY_SERVICE` 或任何 `AccessibilityService`）；APK 实体 SHA-256 `4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_4dd7e249e5202c8f.apk`（另归档于 `无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__4dd7e249e5.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动相机授权与裸跳悬浮窗设置页

* **行为序列与强迫交互**：
  1. 用户安装并打开 `Assistive Touch` 后，入口 `zxc.studio.assistivetouch.ui.activity.MainActivity#onCreate()` 初始化主界面与 `AdView`，无任何权限说明文案。
  2. 当 `Build.VERSION.SDK_INT >= 23` 且应用未取得 `CAMERA` 权限时，调用 `MainActivity#a(Activity)` 弹出系统标准相机权限弹窗（未调用 `shouldShowRequestPermissionRationale`，无自定义解释文字）。
  3. 紧接着当 `Settings.canDrawOverlays(this) == false` 时，应用不经任何前置引导弹窗，直接调用 `MainActivity#k()` 跳转至系统「显示在其他应用上层」（`android.settings.action.MANAGE_OVERLAY_PERMISSION`，目标 `package:dto.assistivetouch.touch`）授权页。
* **真实诱骗原话 / 界面文案**：应用冷启动及跳往系统悬浮窗授权页阶段未插入自定义诱骗弹窗，仅展示系统原生权限对话框（另包内 Google Ads SDK 自带资源串 `"%1$s is having trouble with Google Play services. If the problem persists, please contact the developer for assistance."`）。

#### 阶段 2：悬浮窗拒绝重跳死循环与悬浮球主界面引导

* **行为序列与强迫交互**：
  1. 若用户在系统「显示在其他应用上层」详情页未开启 `Allow display over other apps` 开关并按返回键取消，`MainActivity#onActivityResult()` 在检测到 `resultCode != RESULT_OK` 时，无条件再次调用 `k()` 把用户立刻拽回同一授权页，不提供跳过或稍后选项，也无 Toast 解释，形成无退出循环（仅能按 Home 键脱离）。
  2. 用户开启悬浮窗权限并返回后（`resultCode == RESULT_OK` 且 `canDrawOverlays()` 为真），`MainActivity#p()` 启动 `ChatHeadVirtualService` / `ChatHeadService` / `BubblesService` 悬浮球服务，主菜单显示圆形 `Start`（运行后变为 `Stop`）按钮及 `Settings`、`Rate`、`More App`、`Uninstall` 四宫格功能入口。
  3. 虽然 `SettingsActivity#k` 提供了 40 余项可自定义的系统设置快捷入口（包含名为 `Accessibility` 的项，点击可打开 `ACTION_ACCESSIBILITY_SETTINGS`），但本样本自身并未在系统无障碍列表注册任何服务，该入口仅属工具类快捷开关。
* **真实诱骗原话 / 界面文案**：

> **【主界面与功能提示文案（`MainActivity` / `SettingsActivity` / `res/values/strings.xml`）】**
> * `"Start"` / `"Stop"`（直译：「开始」/「停止」——主界面核心开关按钮）
> * `"Accessibility"`（直译：「无障碍」——`SettingsActivity` 快捷网格项，key `accessibility_settings`）
> * `"App has no permission to access call phone."`（直译：「应用没有拨打电话的权限。」——功能失败 Toast）
> * `"Your phone does not have this setting."`（直译：「您的手机没有此设置项。」——功能失败 Toast）

![阶段 2 实景（本机实拍）：Assistive Touch 真机运行 UTG 序列，展示系统 Display over other apps 列表中为 Assistive Touch 开启允许显示在其他应用上层开关、相机权限弹窗、蓝色 Start 主界面以及静态探针记录的 com.google.android.gms.logs.b 与 AdminReceiver 跳转目标](../../../../assets/samples/android/4dd7e249e520_utg_storyboard.png)

#### 阶段 3：伪装 GMS 组件诱导激活设备管理器以实现抗卸载

* **行为序列与强迫交互**：
  1. 当用户触发锁屏功能时，应用展示 `res/values/strings.xml` 中键 `err_do_not_have_admin` 的引导提示，要求用户进入高级设置并激活设备管理员。
  2. 实际承担设备管理的 `DeviceAdminReceiver` 被刻意放置在仿冒 Google Play 服务的 `com.google.android.gms.logs.b` 包名下，在系统激活页中的组件标签写作 `Plus Service` 并复用系统控件图标 `abc_scrubber_control_to_pressed_mtrl_005`。
  3. 该设备管理器的策略声明文件 `res/xml/admin.xml` 中 `<uses-policies/>` 为空，未申请任何实质锁屏或擦除策略，证明其注册设备管理员的目的仅在于提升卸载阻力与持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员诱导与伪装组件标签（`res/values/strings.xml` / `AndroidManifest.xml`）】**
> * `"To use lock screen feature go to advanced settings and ACTIVE Device Admin"`（直译：「要使用锁屏功能，请进入高级设置并激活设备管理员」——`key=err_do_not_have_admin`）
> * `"Plus Service"`（直译：「Plus 服务」——`com.google.android.gms.logs.b` 的 `android:label`）

#### 阶段 4：定时唤醒持久化与加密 JAR 动态反射加载

* **行为序列与强迫交互**：
  1. 收到 `CONNECTIVITY_CHANGE` 或 `DEVICE_ADMIN_ENABLED` 广播时，`com.google.android.gms.logs.b#onReceive()` 以 Base64 混淆键（如 `Y3hYRHpjSjNHaFJ3Sm1EVXhzYWQ=`、`Y3hYRHpjSjNHaFJ3Sm1EVXN0YXR1cw==`）记录状态；若距上次执行超过 `21,600,000 ms`（6 小时），则通过 `AlarmManager` 定时拉起 `com.google.android.gms.logs.c` 后台服务。即使设备管理员被停用，`onDisabled` 也仅改写状态键，依靠定时闹钟维持后台调度。
  2. `com.google.android.gms.b.w#l` 调用 `I.a(...)` 解密内部或远端字节流，将其写入 `cache` 目录临时 `.jar` 文件后通过 `DexClassLoader` 动态加载 13 个类并反射调用 13 个方法；因载荷为密文动态释放，其二阶段具体交互与广告点击动作静态不可还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与字符串混杂边界**：APK 实测体积 1,774,896 字节，仅含 1 个 `classes.dex`（`dex_count=1`），外层逻辑静态可见；虽然字节特征命中 `dynamic_dex_loader` 与若干 `password` / `bank` / `cvv` 类字符串，但经磁盘交叉核验，包内同时存在 `doubleclick.net` MRAID 广告 SDK 资源，UI 层实测不存在任何密码框或覆盖层，相关字段主要源于广告 SDK 与加密 jar 加载器混杂。
* **无障碍缺席与包名寄生对抗**：Manifest 声明 21–22 项权限（含 `SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`WRITE_SETTINGS`、`DISABLE_KEYGUARD`），完全不含 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService`（DEX 中仅出现 `AccessibilityNodeInfo` 字符串引用）；通过将业务包名（`zxc.studio.assistivetouch`）与恶意组件包名（`com.google.android.gms.logs`、伪日志 Activity `com.google.android.gms.logs.Logger`）隔离，混淆静态归因。
* **关键代码与资源锚点**：
  * 冷启动与循环重跳：`zxc.studio.assistivetouch.ui.activity.MainActivity#onCreate` / `#a` / `#k` / `#onActivityResult` / `#p`
  * 快捷方式网格：`zxc.studio.assistivetouch.ui.activity.SettingsActivity#k`
  * 伪 GMS 持久化与动态加载：`com.google.android.gms.logs.b#onReceive`、`com.google.android.gms.b.w#l`
  * 资源与策略文件：`res/values/strings.xml`（`err_do_not_have_admin`）、`res/xml/admin.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GhostClicker Adware Is a Phantomlike Android Click Fraud](https://www.trendmicro.com/en_us/research/17/h/ghostclicker-adware-is-a-phantomlike-android-click-fraud.html)
* **真实下载样本**：
  * 样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GhostClicker_4dd7e249e5202c8f.apk`
  * 本地样本、UTG 与审计归档：[GhostClicker__4dd7e249e5.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GhostClicker__4dd7e249e5.apk) · [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GhostClicker__4dd7e249e5/静态审计报告.md)
  * SHA-256：`4dd7e249e5202c8fa6b53f3674547982adfaf773035d38beea45f39f9bdd4e77`
