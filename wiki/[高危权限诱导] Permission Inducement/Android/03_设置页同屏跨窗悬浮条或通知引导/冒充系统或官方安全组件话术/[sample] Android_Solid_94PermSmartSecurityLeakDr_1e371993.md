# [sample] Solid 清理木马簇 Smart Security 伪 Google 签名与教唆忽略隐私警告诱导样本分析

* **攻击类型**：高危权限诱导 · Android 无障碍服务劫持（假杀毒风险恐吓 + 权限中心安全等级绑定 + 1 秒延迟半透明手势遮罩 + 500ms 轮询重开 + 教唆忽略系统隐私警告 + 换皮穿帮残留同伙名 `Dr. Security`）
* **活跃时间与地区**：2018 年样本（来源池 `MalRadar_2014_2021`，关联趋势科技 2018 年披露的伪装安全清理工具 `solid` 家族，同池样本共 60 份；未披露具体受害地区分布、发案数与涉案金额）
* **涉事软件与样本**：
  * **伪装应用名称**：`Smart Security`（无障碍服务描述穿帮自称同伙产品名 `Dr. Security`）
  * **包名与 SDK**：`com.antivirus.booster.smart.security`（`targetSdkVersion=22`，包体积 `9,908,263` 字节）
  * **签名证书 Subject**：`CN=Android, OU=Android, O=Google Inc., L=Mountain View, ST=California, C=US`（伪造 `Google Inc.` 自签证书）
  * **恶意家族与服务类**：`Solid-CleanerCluster`（`solid`）；无障碍服务类 `com.anti.security.service.BatteryOptimizeService`（底层逻辑 `ns.oq`）
  * **声明与命中高危权限**：共声明 94 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`）
  * **样本 SHA-256**：`1e37199321e98f9d2efb30fd2a5f2b41ffa076b393a9a2a657fb764fc4a2d520`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-CleanerCluster_1e37199321e98f9d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：超额权限审查、旧版系统警告与“高危风险”主界面恐吓

* **行为序列与强迫交互**：
  1. 应用安装启动后，先在系统权限审查页 `ReviewPermissionsActivity` 一次性请求电话、文件与媒体、联系人、相机、位置、通话记录、短信及体力活动等大批高敏权限。
  2. 进入 `StartPageActivity` 后弹出旧版 Android 兼容性提示弹窗，并在启动页以默认勾选方式捆绑隐私政策与 `Auto Clean`、`Smart Lock`、`Smart Swipe`、`Call End`、`WiFi Optimizer`（含赞助内容），点击 `START` 进入橙色主界面 `MainActivity`。
  3. 主界面中央以巨型盾牌显示 `SCAN Virus & Privacy`、`RISKY` 与 `NEVER SCANNED BEFORE` 制造风险焦虑，底部提供 `Junk Clean`、`Phone Boost`、`Battery Saver`、`AppLock` 等功能入口，诱导用户点击左上菜单中的 `Security Level Basic` 前往权限中心。
* **真实诱骗原话 / 界面文案**：

> **【启动页与恐吓主界面原文（`StartPageActivity` / `MainActivity` 实采界面）】**
> * `"This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）
> * `"I agree to open Auto Clean,Smart Lock,Smart Swipe,Call End,WiFi Optimizer(May contain sponsored contents)"`（我同意开启自动清理、智能锁、智能滑动、通话结束、WiFi 优化器（可能包含赞助内容））
> * `"RISKY / NEVER SCANNED BEFORE"`（危险 / 从未扫描过）

#### 阶段 2：切入“安全等级”权限中心包装无障碍权限

* **行为序列与强迫交互**：
  1. 用户点击 `NavigationFragment$1.onClick` 权限入口后打开 `com.anti.security.activity.GrantPermissonsActivity`（布局 `activity_grant_permission`）。
  2. 页面在 `onCreate` 中调用 `initData()`、`updateData()` 与 `updateView()`，依据 `cku.h()`、`Settings.canDrawOverlays()` 与 `BatteryOptimizeService.a()` 计算已授权数，将顶部安全等级标记为 `In secure` / `Basic`，并以 `RecyclerView` 列出 `Accessibility`、`Notification Usage`、`App with Usages acess` 三张卡片，将无障碍包装为实现系统优化与手机安全、提升安全等级的必需项。
* **真实诱骗原话 / 界面文案**：

> **【安全等级权限中心原文（`res/values/strings.xml` / `GrantPermissonsActivity`）】**
> * 顶部催促语（`security_level_tip_basic`）：`"Please grant all permissions to enhance security level"`（请授予全部权限以提升安全等级）
> * 无障碍卡片（`acessibility` / `acessibility_content`）：`"Accessibility"` / `"System optimization and phone security"`（无障碍 / 系统优化与手机安全）
> * 通知与使用情况卡片（`notification_usage` / `notification_content` / `app_with_usage` / `app_with_usage_content`）：`"Notification Usage"` / `"Assist to protect personal information"`（通知使用权 / 协助保护个人信息）；`"App with Usages acess"` / `"Protect app privacy"`（应用使用情况访问 / 保护应用隐私）
> * 等级状态（`security_level_secure`）：`"In secure"`（不安全）

#### 阶段 3：直跳系统设置页、1 秒全屏半透明手势遮罩与 500ms 轮询闭环

* **行为序列与强迫交互**：
  1. 用户点击 `Accessibility` 卡片且 `cku.h()` 判定未开启时，`GrantPermissonsActivity$4.onClick` 调用 `ns.oq#a(activity, ACCESS_REQUEST_CODE)`，直接执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), code)` 跳转系统无障碍服务列表（无前置说明弹窗）。
  2. **1 秒后**，`mHandler.postDelayed(GrantPermissonsActivity$4$1, 1000L)` 触发 `showAccessibilityToast()`，拉起全屏 `AccessibilityDialogActivity`（根布局 `PermissionToastView`，加载 `res/layout/accessibility_toast_view.xml`）压在系统设置页之上，以 `translucent_dark` 半透明蒙层、蓝色提示卡、应用图标与手指动画引导用户在列表开启 `Smart Security`；遮罩底部仅有 `GOT IT` 按钮（只关闭遮罩，无跳过或取消选项）。
  3. 同时 `showAccessibilityToast()` 内通过 `mHandler.post(checkAcessiblity)` 启动 `GrantPermissonsActivity$3` 每 **500ms** 轮询 `BatteryOptimizeService.a()`：未开启则持续重投轮询；一旦返回或开启，即触发 `jumpBackFrombackgroundSetting()` 以 `singleTask` 重新拉起 `GrantPermissonsActivity` 并刷新安全等级，构成无跳过出口的反馈闭环。
  4. 在系统无障碍服务列表中，服务标签显示为 `Smart Security`，但 `res/xml/top_accessbility.xml` 引用的 `boost_tag_acc_kill_service_description` 却自称为同家族产品 `Dr. Security`（换皮拷贝穿帮），在作出“隐私与个人数据完全安全”承诺的同时，明文教唆用户忽略系统安全警告。
* **真实诱骗原话 / 界面文案**：

> **【设置页上方叠加半透明遮罩原文（`AccessibilityDialogActivity` / `accessibility_toast_view.xml`）】**
> * 默认卡面提示（`accessibility_toast_text`）：`"To prevent apps from restarting and save battery power, please find and enable Smart Security."`（为防止应用反复重启并节省电量，请找到并开启 Smart Security。）
> * Intent 传入提示（`accessibility_desc`）：`"Please find and enalbe Smart Security for system optimization and phone security."`（请找到并开启 Smart Security 以实现系统优化与手机安全——原文含拼写变异 `enalbe`）
> * 唯一按钮（`usage_setting_guide_btn`）：`"GOT IT"`（我知道了）
>
> **【系统无障碍列表描述原文（`res/values/strings.xml` `boost_tag_acc_kill_service_description`）】**
> * `"Accessibility can prevent unwanted applications from reopening, also can prolong the lifespan of battery and extend their durability.Dr. Security only in use of optimizing device functionality, we assure you your privacy and personal data is total safe.\n    You can have the privacy warning ignored."`（无障碍可防止不需要的应用重新打开，也能延长电池寿命与耐用性。Dr. Security 仅用于优化设备功能，我们保证您的隐私与个人数据完全安全。您可以忽略隐私警告。）

![阶段 3 实景（本机实拍）：Solid Smart Security（1e37199321e9）8 帧动态 UTG 实采序列，展示系统权限审查页、StartPageActivity 兼容弹窗与捆绑复选框、MainActivity 橙色“RISKY / NEVER SCANNED BEFORE”恐吓主界面、Menu 菜单及 GrantPermissonsActivity 的 Security Level Basic 权限中心（含 Accessibility / Notification Usage / App with Usages acess 三项授权引导）](../../../../assets/samples/android/1e37199321e9_utg_storyboard.png)

#### 阶段 4：获权后监听系统设置窗口自动点击与高危敏感数据访问

* **行为序列与强迫交互**：
  1. 无障碍服务类虽命名为电池优化 `com.anti.security.service.BatteryOptimizeService`，实际配置了 `canRetrieveWindowContent=True`、`flagReportViewIds` 且未限制监听包名（全局通配）。
  2. 获权后，`ns.oq#onAccessibilityEvent` 在收到 `eventType=32`（`typeWindowStateChanged`）且 `mz.a().d()` 为真时，针对 `com.android.settings` 窗口（如 `InstalledAppDetailsTop` 页面）通过 `createPackageContext("com.android.settings")` 读取 `force_stop` 字符串，结合节点文本与 `viewId` 匹配调用 `ns.oq#a(AccessibilityNodeInfo, String[])` 执行 `performAction(16)` 自动点击，实现对系统应用详情页的自动化操纵；此外应用同时持有联系人、短信读取与接收权限及悬浮窗权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面诱导话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心引导与执行代码锚点**：
  * `com.anti.security.view.fragment.NavigationFragment$1#onClick` → `com.anti.security.activity.GrantPermissonsActivity#initData` / `#updateData` / `#updateView`：渲染权限中心卡片与安全等级标签。
  * `com.anti.security.activity.GrantPermissonsActivity$4#onClick` → `ns.oq#a(android.app.Activity, int)`：硬编码 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), code)`，并由 `GrantPermissonsActivity$4$1#run` 延时 `1000L` 启动遮罩。
  * `com.anti.security.activity.GrantPermissonsActivity#showAccessibilityToast` → `com.anti.security.activity.AccessibilityDialogActivity#onCreate`：以 `Intent extra "content"` 传入 `accessibility_desc`，加载 `res/layout/accessibility_toast_view.xml` 全屏遮罩与手指动画。
  * `com.anti.security.activity.GrantPermissonsActivity$3#run` / `#jumpBackFrombackgroundSetting`：每 `500ms` 轮询 `BatteryOptimizeService.a()` 并以 `singleTask` 重开引导页。
  * `ns.oq#onAccessibilityEvent` / `ns.oq#a(AccessibilityNodeInfo, String[])`：配合 `res/xml/top_accessbility.xml`，读取系统 `force_stop` 字符串对应用详情页执行 `performAction(16)` 自动点击。
* **换皮穿帮与伪造身份特征**：
  * **同伙应用名穿帮与类名错配**：服务类名为 `BatteryOptimizeService`，桌面显示名为 `Smart Security`，但无障碍说明中残存同伙产品名 `Dr. Security` 且明写 `"You can have the privacy warning ignored."`；`assets/privacy.html` 与 `assets/terms.html` 仅为静态条款页，未承载引导逻辑。
  * **伪造大厂签名与未加壳明文**：自签证书伪造 `Organization: Google Inc.`；APK 含 2 个未加壳 DEX（总计 `11,460,020` 字节）及 2 份内嵌 HTML/JS 资产，诱导与自动化逻辑静态明文完整可见。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Apps Disguised as Security Tools Bombard Users with Ads, Track Users' Location (Trend Micro Research, 2018)](https://www.trendmicro.com/en_us/research/18/a/apps-disguised-security-tools-bombard-users-ads-track-users-location.html)
* **真实下载样本**：
  * **样本 SHA-256**：`1e37199321e98f9d2efb30fd2a5f2b41ffa076b393a9a2a657fb764fc4a2d520`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Solid-CleanerCluster_1e37199321e98f9d.apk`
  * **关联主事件档案**：`[事件] ExobotCompact（Fast Cleaner 2021）清垃圾伪装Android银行木马.md`
