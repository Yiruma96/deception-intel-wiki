# [sample] Solid 清理木马簇 Easy Cleaner 91 项权限与 500ms 轮询遮罩诱导样本分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持（省电/清理与安全等级伪装 + 1 秒延迟全屏手势遮罩 + 500ms 轮询重拉 + 明文教唆忽略系统隐私警告 + 获权自动点击“强行停止”及双广播保活）
* **活跃时间与地区**：2018 年样本（来源池 `MalRadar_2014_2021`，关联趋势科技 2018 年披露的伪装安全清理工具 `solid` 家族，同池样本共 60 份，并与同期 `ewind`、`hiddad` 等 5 份同证书样本构成规模化清理矩阵；未披露具体受害地区分布、发案数与涉案金额）
* **涉事软件与样本**：
  * **伪装应用名称**：`Easy Cleaner`（`strings.xml` 中残留 `AppLock` 权限框架文案）
  * **包名与 SDK**：`com.antivirus.easy.cleaner`（`targetSdkVersion=22`）
  * **签名证书 Subject**：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（伪造 `Google Inc.` 自签证书）
  * **恶意家族与服务类**：`Solid-Cleaner`（`solid`）；无障碍服务类 `com.antivirus.easy.cleaner.svc.BatteryOptimizeService`（实际实现类 `ns.oy`）
  * **声明与命中高危权限/原语**：共声明 91 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）；DEX 命中 `a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`keyguard_pin_check`、`notif_listener_jump`、`package_installer_session`、`screen_brightness_zero`、`type_accessibility_overlay`、`webview_js_interface`
  * **样本 SHA-256**：`1125a27a28b2c912a61d708d6b6a484746cc6d5304ec7616818776829cf8a2d9`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-Cleaner_1125a27a28b2c912.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：超额权限审查、省电结果页恐吓与权限中心切入

* **行为序列与强迫交互**：
  1. 应用冷启动先通过系统权限审查页 `ReviewPermissionsActivity` 一次性索要电话、文件与媒体、联系人、相机、位置、通话记录与体力活动等权限，经 `StartPageActivity` 旧版 Android 兼容警示框与预勾选协议复选框进入绿色清理主页 `CleanMainActivity`（实采显示 `53% RAM`、`STORAGE 3%`）。
  2. 用户点击省电入口后进入 `BatterySaverActivity`（显示 `100% Analyzing power usage`），随后在 `ResultSafetyActivity`（`BATTERY SAVED`）呈现“抓拍隐私入侵者（锁应用防窥探）”和“可能存在安全风险（立即扫描防隐私泄露）”两张告警卡并附 `PROTECT` / `SCAN` 按钮；同时用户也可通过主界面导航 `NavigationFragment$1.onClick` 或 `BatterySaverSelectActivity.showAccessibilityToast` 两条路径进入权限中心 `GrantPermissonsActivity`（布局 `activity_grant_permission`）。
* **真实诱骗原话 / 界面文案**：

> **【启动页、结果告警页与权限中心原文（`StartPageActivity` / `ResultSafetyActivity` / `GrantPermissonsActivity`）】**
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）
> * `"Catch your privacy invaders / Lock apps to prevent snooping"`（抓拍隐私入侵者 / 锁定应用以防窥探）
> * `"Possible security risks / Scan now to avoid privacy leaking"`（可能存在安全风险 / 立即扫描以避免隐私泄露）
> * `"Accessibility / System optimization and phone security"`（无障碍 / 系统优化与手机安全）
> * `"Please grant all permissions to enhance security level"`（请授予全部权限以提升安全等级——`security_level_tip_basic`）

#### 阶段 2：多权限并发诱导与同类半透明遮罩预演

* **行为序列与强迫交互**：
  1. 在 `GrantPermissonsActivity` 中，顶部 `iv_level` 与 `tv_level_status` 展示当前处于低安全等级（`Basic` / `Secure`），下方 `rv_permiss` 列表将无障碍、通知使用权、应用使用情况三项权限并列呈现，页面仅含 Toolbar 返回按钮（`GrantPermissonsActivity$1.onClick` → `finish`），无任何“跳过”或“不再提示”出口。
  2. 针对应用使用情况权限，`GrantPermissonsActivity.jumpToUsageSetting` 亦调用 `ns.pz.a` 弹出提示并复用 `PermissionToastView` 同类遮罩引导，将系统权限包装为“保护个人信息”（`strings.xml` 中甚至残留 `dialog_usage_content`：`"Turn on the usage to ensure proper operation of AppLock."`，暴露其从 AppLock 复用权限框架的痕迹）。
* **真实诱骗原话 / 界面文案**：

> **【使用情况权限诱导与复用残留原文（`res/values/strings.xml`）】**
> * `"Please find and enalbe Easy Cleaner for personal information protection."`（请找到并启用 Easy Cleaner 以保护个人信息——`dialog_usage_guide_content`，原文含拼写变异 `enalbe`）
> * `"Turn on the usage to ensure proper operation of AppLock."`（开启使用情况权限以确保 AppLock 正常运行——`dialog_usage_content` 残留文案）

#### 阶段 3：跳转系统设置页、1 秒全屏手势遮罩与 500ms 轮询循环重拉

* **行为序列与强迫交互**：
  1. 点击无障碍卡片（第 3 项，图标 ID `2130837588`，`BatteryOptimizeService.a()` 判定未开启）后，`GrantPermissonsActivity$4.onClick` 调用 `ns.oy.a(activity, ACCESS_REQUEST_CODE)`，以 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), i2)` 跳转系统无障碍列表。
  2. 跳转后 `mHandler.postDelayed(new GrantPermissonsActivity$4$1(this), 1000L)` 在 **1 秒后**触发 `showAccessibilityToast()`，启动 `AccessibilityDialogActivity` 并通过 Intent extra 传入 `accessibility_desc`；其布局 `res/layout/accessibility_toast_view.xml` 为全屏 `fill_parent` + `@color/translucent_dark` 半透明深色遮罩，中央蓝色卡片附应用图标 `ic_launcher`、`dp_200` 的 `RecyclerView` 动画区、`hand` 手势图标与底部唯一按钮 `gotItBtn`（`GOT IT`，无取消/跳过）。
  3. 从系统设置页返回触发 `onActivityResult` / `onResume` 后，`GrantPermissonsActivity$2.run` 与 `$3.run` 在 `bgm.e()` 为真而 `bgm.g()` 为假时调用 `mHandler.postDelayed(checkUsage, 500L)` 每 **500ms** 轮询，条件满足即通过 `jumpBackFrombackgroundSetting()` 以 `new Intent(this, GrantPermissonsActivity.class).addFlags(32)` 重新启动引导页，形成“回到前台→再次拉起引导页”的施压闭环。
  4. 系统无障碍服务条目引用 `res/xml/top_accessbility.xml` 的 `boost_tag_acc_kill_service_description`，以电池省电与隐私安全担保为由，直接在系统列表项内明文教唆用户忽略系统隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【设置页上方叠加全屏手势遮罩文案（`AccessibilityDialogActivity` / `accessibility_toast_view.xml`）】**
> * Intent 传入主文案（`accessibility_desc`）：`"Please find and enalbe Easy Cleaner for system optimization and phone security."`（请找到并启用 Easy Cleaner 以实现系统优化与手机安全——原文含拼写变异 `enalbe`）
> * 卡片默认文案（`accessibility_toast_text`）：`"To prevent apps from restarting and save battery power, please find and enable Easy Cleaner."`（为防止应用重新启动并节省电量，请找到并启用 Easy Cleaner。）
> * 唯一关闭按钮（`usage_setting_guide_btn`）：`"GOT IT"`（知道了）
>
> **【系统无障碍列表描述原文（`res/values/strings.xml` `boost_tag_acc_kill_service_description`）】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Easy Cleaner only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（无障碍功能可以防止不需要的应用重新启动，也能延长电池寿命并提升耐用性。Easy Cleaner 仅用于优化设备功能，我们保证您的隐私和个人数据完全安全。您可以忽略隐私警告。）

![阶段 3 实景（本机实拍）：Solid Easy Cleaner（1125a27a28b2）8 帧动态 UTG 实采序列，展示系统权限审查页、StartPageActivity 兼容弹窗与捆绑协议、CleanMainActivity 主页（53% RAM/3% 存储）、BatterySaverActivity（100% Analyzing power usage）以及 ResultSafetyActivity（BATTERY SAVED）以“Catch your privacy invaders”“Possible security risks”持续诱导进入权限中心](../../../../assets/samples/android/1125a27a28b2_utg_storyboard.png)

#### 阶段 4：获权后自动点击“强行停止”与双广播保活对抗

* **行为序列与强迫交互**：
  1. 无障碍服务 `BatteryOptimizeService`（底层实现 `ns.oy`）声明 `canRetrieveWindowContent=True` 与 `flagReportViewIds` 并全局监听事件；获权后一旦 `ns.oy#onAccessibilityEvent` 收到 `eventType=32` 且当前窗口属于 `com.android.settings` 的 `InstalledAppDetailsTop` 页面，即通过 `createPackageContext("com.android.settings")` 读取系统 `force_stop` 字符串，结合 `viewId` 与文本查找节点后执行 `performAction(16)` 自动点击，阻断用户在应用详情页停用或卸载本应用。
  2. 此外，样本内置 `NewInstallAppReceiver`（监听 `PACKAGE_ADDED` / `PACKAGE_REMOVED`）与 `ScreenStatusReceiver`（监听 `SCREEN_OFF` / `USER_PRESENT`）等保活组件，并以仿 GMS/系统样式的 `com.google.android.gms.fc.action.GO_SETTINGS` 及 `com.antivirus.easy.cleaneropen_defender_settings` 作为广播入口；同时 DEX 静态命中 `screen_brightness_zero`、`dynamic_dex_loader`、`keyguard_pin_check`、`package_installer_session` 与 `webview_js_interface` 等高危原语。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心引导与对抗代码锚点**：
  * `com.anti.security.view.fragment.NavigationFragment$1#onClick`、`BatterySaverSelectActivity#showAccessibilityToast` → `com.antivirus.easy.cleaner.act.GrantPermissonsActivity`（`#initData` / `#initView` / `#updateData` / `#updateView` / `#jumpToUsageSetting`）。
  * `com.antivirus.easy.cleaner.act.GrantPermissonsActivity$4#onClick` → `ns.oy#a(android.app.Activity, int)`：硬编码 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), i2)`，并由 `GrantPermissonsActivity$4$1#run` 延时 `1000L` 拉起遮罩。
  * `com.antivirus.easy.cleaner.act.GrantPermissonsActivity#showAccessibilityToast` → `com.antivirus.easy.cleaner.act.AccessibilityDialogActivity#onCreate`：加载 `res/layout/accessibility_toast_view.xml`（`fill_parent` + `@color/translucent_dark` + `RecyclerView` + `hand` + `gotItBtn`）。
  * `com.antivirus.easy.cleaner.act.GrantPermissonsActivity$2#run` / `$3#run` & `ns.bgm#e` / `#g`：以 `500ms` 轮询触发 `jumpBackFrombackgroundSetting()`（`addFlags(32)`）重开引导页。
  * `ns.oy#onAccessibilityEvent` / `ns.oy#a(String)` / `ns.oy#b(AccessibilityNodeInfo, String[])`：配合 `res/xml/top_accessbility.xml`，针对 `InstalledAppDetailsTop` 自动点击 `force_stop`。
* **伪造标识与广播对抗特征**：
  * **仿 GMS/系统广播动作与类命名伪装**：无障碍服务类伪装为省电组件 `BatteryOptimizeService`，而广播入口伪造 `com.google.android.gms.fc.action.GO_SETTINGS`；证书同样伪造 `Organization: Google Inc.`。
  * **未加壳明文边界**：全包含 2 个未加壳 DEX（总计 `13,596,572` 字节）及 2 份内嵌 HTML/JS 静态资产（`assets/privacy.html` 与 `assets/terms.html` 仅为 Google Sites 导出的静态条款页），引导全链路均可在 DEX/XML 中明文还原。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users with Ads, Track Users' Location (Trend Micro Research, 2018)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * **样本 SHA-256**：`1125a27a28b2c912a61d708d6b6a484746cc6d5304ec7616818776829cf8a2d9`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-Cleaner_1125a27a28b2c912.apk`
  * **关联主事件档案**：`[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md`
