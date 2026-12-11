# [sample] Solid 清理木马簇 Power Cleaner 多语言身份漂移与 1 秒延迟手势遮罩诱导样本分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持（10 语种身份动态漂移 + 安全等级权限中心诱导 + 1 秒延迟高仿列表手势遮罩 + 500ms 轮询闭环 + 获权自动点击“强行停止”防卸载）
* **活跃时间与地区**：2018 年样本（来源池 `MalRadar_2014_2021`，关联趋势科技 2018 年披露的伪装安全清理工具流氓广告/追踪家族 `solid`，同池样本共 60 份；多语言适配覆盖英语及西班牙语、法语、葡萄牙语、俄语、印地语、越南语、日语、韩语、泰语等 9 种语言区；未披露具体受害者感染总量与涉案金额）
* **涉事软件与样本**：
  * **伪装应用名称**：默认显示 `Power Cleaner`；在 9 种非英语系统语言下桌面与服务名漂移为“屏幕锁”类名称（`ScreenLock` / `Bloqueo de pantalla` / `Écran de verrouillage` / `Блокировка экрана` / `Khóa Màn hình` / `स्क्रीन लॉक` 等）
  * **包名与 SDK**：`com.antivirus.power.cleaner`（`targetSdkVersion=22`，包体积 `10,602,577` 字节）
  * **签名证书 Subject**：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（与同批次 `ewind`、`hiddad` 清理样本共享同一伪造 `Google Inc.` 证书与模板）
  * **恶意家族与服务类**：`Solid-CleanerCluster`（`solid`）；无障碍服务类 `com.antivirus.power.cleaner.svc.BatteryOptimizeService`
  * **声明与命中高危权限**：共声明 91 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）
  * **样本 SHA-256**：`2f31732396340b430c65f4f7296d42f2057e28eb90002cb71874b44774cd1ade`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-CleanerCluster_2f31732396340b43.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多语言身份漂移、系统兼容告警与捆绑协议启动

* **行为序列与强迫交互**：
  1. 应用安装后依系统语言动态切换身份标签：默认英文显示为 `Power Cleaner`，而在 `es/fr/pt/ru/hi/vi/ja/ko/th` 等语言环境下 `app_name` 自动漂移为“屏幕锁”类名称，掩盖其清理工具伪装身份。
  2. 冷启动首先经过系统权限审查页 `ReviewPermissionsActivity` 一次性索要电话、文件与媒体、联系人、相机、位置、通话记录、体力活动等批量权限；随后进入 `StartPageActivity`，因 `targetSdk=22` 弹出系统旧版兼容提示框，并在启动页预勾选两条协议复选框，将隐私政策与 `Realtime Protect`、`Auto Clean`、`Smart Lock`、`Smart Swipe`、`Call End`、`WiFi Optimizer`（含赞助内容）捆绑开启，点击 `START` 进入主清理界面 `CleanMainActivity`（冷启动不直接强制弹无障碍）。
* **真实诱骗原话 / 界面文案**：

> **【启动页旧版警告与捆绑同意文案（`StartPageActivity` 实采界面）】**
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）
> * `"I agree to Privacy Policy by starting the app"`（启动应用即表示我同意隐私政策）
> * `"I agree to open Realtime Protect,Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（我同意开启实时保护、自动清理、智能锁、智能滑动、通话结束、WiFi 优化器（可能包含赞助内容））

#### 阶段 2：导航入口切入“安全等级/权限中心”施压

* **行为序列与强迫交互**：
  1. 用户进入清理主界面（实采界面显示 `5% STORAGE`、`48% RAM`）并展开侧边导航抽屉 `Menu` 后，点击导航中的安全等级/权限入口（`NavigationFragment$1.onClick`），应用即启动权限中心页面 `GrantPermissonsActivity`（布局 `activity_grant_permission`）。
  2. `GrantPermissonsActivity#initData()` 与 `updateData()`、`updateView()` 根据 `BatteryOptimizeService.a()` 和 `Settings.canDrawOverlays()` 统计已解决权限数（`mSolvedNum`），在顶部展示安全等级状态（`In secure` / `Basic` / `Full Protection`）与催促文案，下方 `RecyclerView` 并列三张不可跳过的待授权卡片：`Accessibility`、`Notification Usage`、`App with Usages acess`（另内置 `res/layout/dialog_battery_accessibility_layout.xml` 用于电池权限二次弹窗，含 `not_now` 与 `enable2` 按钮）。
* **真实诱骗原话 / 界面文案**：

> **【权限中心安全等级与卡片引导文案（`res/values/strings.xml` / `GrantPermissonsActivity`）】**
> * 安全等级状态（`security_level_secure` / `security_level_basic` / `security_level_best`）：`"In secure"` / `"Basic"` / `"Full Protection"`（不安全 / 基础 / 全面保护）
> * 顶部催促语（`security_level_tip_basic`）：`"Please grant all permissions to enhance security level"`（请授予全部权限以提升安全等级）
> * 无障碍卡片（`acessibility` / `acessibility_content`）：`"Accessibility"` / `"System optimization and phone security"`（无障碍 / 系统优化与手机安全）
> * 通知与使用情况卡片（`notification_usage` / `notification_content` / `app_with_usage` / `app_with_usage_content`）：`"Notification Usage"` / `"Assist to protect personal information"`（通知使用权 / 协助保护个人信息）；`"App with Usages acess"` / `"Protect app privacy"`（应用使用情况访问 / 保护应用隐私）

#### 阶段 3：跳转系统设置页 1 秒后压栈高仿列表手势遮罩与 500ms 轮询闭环

* **行为序列与强迫交互**：
  1. 用户点击 `Accessibility` 行后，`GrantPermissonsActivity$4.onClick` 调用 `ns.oy.a(activity, ACCESS_REQUEST_CODE)`，直接以 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), i2)` 跳转系统无障碍服务列表页，同时通过 `mHandler.postDelayed(new GrantPermissonsActivity$4$1(this), 1000L)` 埋下定时压栈任务。
  2. **延迟 1 秒后**，`GrantPermissonsActivity$4$1.run()` 调用 `showAccessibilityToast()` 启动全屏半透明遮罩 `AccessibilityDialogActivity`（根布局 `PermissionToastView`，加载 `res/layout/accessibility_toast_view.xml` 与 `@color/translucent_dark` 蒙层），压在系统设置页之上。遮罩顶部蓝色卡片展示提示语及唯一按钮 `GOT IT`（无取消/跳过控件），下方 `RecyclerView` 加载 `accessibility_toast_item.xml` 自绘 5 条高仿系统无障碍列表项（包含 `@mipmap/ic_launcher`、`Power Cleaner`、硬编码 `Off`、`@drawable/toggle_close` 假开关与 `@drawable/hand` 手指滑动/点击动画）。
  3. 与此同时，`mHandler.post(checkAcessiblity)` 驱动 `GrantPermissonsActivity$3.run` 每 **500ms** 轮询检查 `BatteryOptimizeService.a()`；只要未开启便持续投递轮询，而用户一旦从设置页返回或开启服务，`GrantPermissonsActivity$2.run` → `jumpBackFrombackgroundSetting()` 即重新拉起 `GrantPermissonsActivity`，未完成项保持可点击状态形成“返回即重来”的闭环。
  4. 系统无障碍列表条目 `res/xml/top_accessbility.xml` 引用 `boost_tag_acc_kill_service_description`，以“阻止不需要的应用重新打开、延长电池寿命、完全保障隐私安全”为由，公然教唆用户忽略 Android 系统弹出的隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【1 秒延迟高仿设置遮罩卡片与假列表文案（`AccessibilityDialogActivity` / `accessibility_toast_view.xml`）】**
> * 默认提示（`accessibility_toast_text`）：`"To prevent apps from restarting and save battery power, please find and enable Power Cleaner."`（为防止应用被重新启动并节省电量，请找到并开启 Power Cleaner。）
> * Intent 覆盖提示（`accessibility_desc`）：`"Please find and enalbe Power Cleaner for system optimization and phone security."`（请找到并开启 Power Cleaner，以实现系统优化与手机安全——原文含拼写变异 `enalbe`）
> * 唯一关闭按钮（`usage_setting_guide_btn`）：`"GOT IT"`（知道了）
> * 仿列表假条目（`accessibility_toast_item.xml`）：`"Power Cleaner  Off"`
>
> **【系统无障碍服务列表描述原文（`res/values/strings.xml` `boost_tag_acc_kill_service_description`）】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Power Cleaner only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n        You can have the privacy warning ignored."`（无障碍功能可防止不需要的应用重新打开，也能延长电池寿命并提升其耐用度。Power Cleaner 仅用于优化设备功能，我们保证您的隐私和个人数据完全安全。您可以忽略隐私警告。）

![阶段 3 实景（本机实拍）：Solid Power Cleaner（2f3173239634）8 帧动态 UTG 实采序列，展示系统权限审查页（Phone/Files/Contacts/Camera/Location/Call logs）、StartPageActivity 旧版系统兼容提示与默认勾选捆绑协议、CleanMainActivity 主界面（5% 存储/48% 内存）以及侧边菜单中的 Security Level Basic 与权限入口](../../../../assets/samples/android/2f3173239634_utg_storyboard.png)

#### 阶段 4：获权后监控应用详情页自动点击“强行停止”对抗卸载

* **行为序列与强迫交互**：
  1. 桌面显示与服务名伪装为电池/清理工具的 `BatteryOptimizeService` 实际声明 `canRetrieveWindowContent=True` 并全局监听系统事件。
  2. 一旦用户开启无障碍服务，`BatteryOptimizeService#onAccessibilityEvent` 在收到 `typeWindowStateChanged` 事件且前台包名为 `com.android.settings`、窗口类名包含 `InstalledAppDetailsTop` 或 `InstalledAppDetailsActivity` 时，通过 `createPackageContext("com.android.settings")` 动态读取系统资源字符串 `force_stop`，随后调用 `ns.oy#a(AccessibilityNodeInfo, String[])`（内部使用 `findAccessibilityNodeInfosByText`）定位按钮并执行 `performAction(16)` 自动点击，阻断用户在应用详情页停止或卸载该恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心引导与对抗代码锚点**：
  * `com.anti.security.view.fragment.NavigationFragment$1#onClick` → `com.antivirus.power.cleaner.act.GrantPermissonsActivity`（`#initData` / `#updateData` / `#updateView` / `#showAccessibilityToast` / `#jumpBackFrombackgroundSetting`）：构建“安全等级”权限中心并在返回时重建引导页。
  * `com.antivirus.power.cleaner.act.GrantPermissonsActivity$4#onClick` → `ns.oy#a(Activity, int)`：硬编码 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), i2)`，并由 `GrantPermissonsActivity$4$1#run` 延迟 `1000L` 拉起遮罩、`GrantPermissonsActivity$3#run` 每 `500L` 轮询 `BatteryOptimizeService.a()`。
  * `com.antivirus.power.cleaner.act.AccessibilityDialogActivity#onCreate` & `com.antivirus.power.cleaner.v.PermissionToastView#onFinishInflate` / `#onClick`：渲染 `accessibility_toast_view.xml` 与 `accessibility_toast_item.xml` 高仿系统设置列表及手指动画遮罩。
  * `com.antivirus.power.cleaner.svc.BatteryOptimizeService#onAccessibilityEvent` & `ns.oy#a(AccessibilityNodeInfo, String[])`：利用 `res/xml/top_accessbility.xml` 获取全窗口读取能力，针对 `com.android.settings` 的 `InstalledAppDetailsTop` / `InstalledAppDetailsActivity` 自动点击 `force_stop`。
* **多样本工业化换皮与反检测特征**：
  * **多语种身份漂移**：`values-es/fr/pt/ru/hi/vi/ja/ko/th` 等多套 `strings.xml` 将 `app_name` 替换为“屏幕锁”名称，而英文原名保持 `Power Cleaner`。
  * **同源团伙共享指纹**：与同批次 `ewind`、`hiddad` 样本共享完全相同的伪造 `CN=Android, O=Google Inc.` 签名证书、`targetSdk=22` 与 89–91 项超额权限模板；全包为 2 个未加壳 DEX（总计 `12,667,684` 字节）及 2 份内嵌 HTML/JS 静态资产，引导链全部以明文 Java/XML 实现。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users with Ads, Track Users' Location (Trend Micro Research, 2018)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * **样本 SHA-256**：`2f31732396340b430c65f4f7296d42f2057e28eb90002cb71874b44774cd1ade`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-CleanerCluster_2f31732396340b43.apk`
  * **关联主事件档案**：`[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md`
