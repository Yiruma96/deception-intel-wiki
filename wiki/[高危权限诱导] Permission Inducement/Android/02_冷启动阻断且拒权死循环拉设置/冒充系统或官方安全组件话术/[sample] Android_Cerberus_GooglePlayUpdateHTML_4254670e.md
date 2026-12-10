# [sample] 2020年 Cerberus 伪造系统无障碍设置页实样：Google Update 假清单 HTML 与每秒 JS 桥重跳循环

* **攻击类型**：Android 银行木马 / 高仿系统无障碍设置页诱导与防撤权自动化劫持
* **活跃时间与地区**：2020 年捕获（MalRadar 2014–2021 样本池，关联 MDM 服务器遭入侵分发 Android 恶意软件事件）；内置多语言字典（`en`、`de`、`nl`、`zh-TW`、`cs`、`it`、`ja`、`ko` 等十余种语言），面向多地区批量投放；具体感染量与涉案金额未披露。
* **涉事软件与样本**：
  * **恶意家族**：`Cerberus`
  * **伪装身份**：桌面应用名 `Google Play`，系统无障碍服务名 `Google Update`，WebView 内高仿系统无障碍设置页面
  * **包名与目标版本**：`com.wjnjrmigikmpher.efaunxm`（`targetSdk=29`）
  * **签名证书主题**：`CN=qys, O=xamumhylgcrlzvwj, C=US`
  * **无障碍组件与高危权限**：无障碍服务类 `com.wjnjrmigikmpher.efaunxm.hfstolkr`；`AndroidManifest.xml` 实测声明 22 项权限（核心权限摘要记为 16 项），含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`；无障碍配置 `res/xml/tttannftd.xml` 声明 `canRetrieveWindowContent=true`、`flagIncludeNotImportantViews`（`eventTypes=-1`、`flags=17`）、`canPerformGestures=false`、`isAccessibilityTool=false`
  * **文件体积与哈希**：APK 体积 `369,712` 字节（内含 1 个未加壳 `classes.dex`，`616,848` 字节）；APK SHA-256：`4254670ea5f353263570792a8ff4a1e6ea35999c2454fa1ec040786d7be33b69`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4254670ea5f35326.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：侧载投递与环境筛选式冷启动

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为 `Google Play` 投递至受害设备（关联通过入侵 MDM 等分发渠道投放的恶意安装活动）。
  2. 用户点击桌面图标后，入口组件 `com.wjnjrmigikmpher.efaunxm.fgakwv`（`Theme.Translucent.NoTitleBar`，无 `setContentView` 界面）在 `onCreate()` 首先校验设备厂商 `Build.MANUFACTURER` 与 MIUI 版本号等环境特征，若非目标厂商设备则直接 `finish()` 退出；同时设置每 10,000 毫秒触发一次的周期广播闹钟（`AlarmManager`），确保进程被清理后仍可重新唤醒。
  3. 环境校验通过后，调用 `a.b(Context, hfstolkr.class)` 读取 `Settings.Secure.enabled_accessibility_services`；若无障碍服务尚未启用，即拉起核心引导页 `ascvgkhzwyroo`。
* **真实诱骗原话 / 界面文案**：

> **【桌面启动器应用名称】**
> * `"Google Play"`（冒充官方 Google Play 商店图标）

#### 阶段 2：全屏 WebView 加载本地高仿系统无障碍设置页

* **行为序列与强迫交互**：
  1. `ascvgkhzwyroo.onCreate()` 创建全屏 `WebView` 并启用 JavaScript 与注入对象 `Android`，通过 `loadDataWithBaseURL` 加载内嵌在 `classes.dex` 中的 Base64 硬编码 HTML（`pages.txt`）。
  2. 网页按系统当前 Locale 从内置 `objLang` 多语言字典切换语言，逐项高仿 Android 原生「无障碍服务列表」界面：顶部标题占位符 `%Enable_Accessibility_Service%`（运行期由加密配置 `a.aO` 注入）、分组标题 `DOWNLOADED SERVICES`，并刻意列出 `Switch Access` 与 `TalkBack` 两个真实系统无障碍服务名称作为陪衬以增强可信度。
  3. 在仿制列表项下方通过 `<div class="an">` 高亮展示 `Start Accessibility` 条目与右侧 `OFF` 开关贴图，并配以内嵌 Base64 箭头图标与 `st01` 缩放闪烁动画指向开关位置。
  4. 页面没有任何「取消」「跳过」或「关闭」按钮；页面可点击区域（`<div class="els">` 与 `>>` 按钮）全部绑定 `onclick="Android.openAccessibilityService()"`，经由 `ascvgkhzwyroo$c.openAccessibilityService()` 直接调用 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入真实系统设置。
* **真实诱骗原话 / 界面文案**：

> **【高仿系统无障碍设置 HTML 引导页文案（英文默认字典 `objLang['en']` 及解密模板）】**
> * `"%Enable_Accessibility_Service%"`（顶部 `<h3>` 模板标题：启用无障碍服务，运行期替换为当前语言文案）
> * `"Accessibility Service"`（页面头栏 `id=accessability1`：无障碍服务）
> * `"DOWNLOADED SERVICES"`（列表分组标题 `id=downloadedservice`：已下载的服务）
> * `"Switch Access"`（陪衬列表项 `id=switchaccess`：开关访问）
> * `"TalkBack"`（陪衬列表项 `id='talkback'`：TalkBack）
> * `"Start Accessibility"`（动画高亮诱导条目 `id='startaccessibility'`：启动无障碍）
> * `"OFF"`（开关状态贴图 `id=off2/off3/off4`：关闭）
> * `"Click on me to activate / Enable"`（加密字符串常量还原：点我激活 / 启用）

![阶段 2 实景（同行为序列伪造 Google Play 引导页参照）：假借商店组件名义诱导跳转系统 `Accessibility` 设置的伪造引导页界面参照（显示彩色 Play 标志、分步指引与底部 `GO TO SETTINGS` 按钮）](../../../../assets/samples/android/fb61404d33ac_emu_step1.png)

#### 阶段 3：系统无障碍零描述伪装与每秒轮询死循环

* **行为序列与强迫交互**：
  1. 用户被跳转至真实的系统 `android.settings.ACCESSIBILITY_SETTINGS` 页面后，在「已下载的服务」中仅能看到名为 `Google Update` 的服务项；其配置 `res/xml/tttannftd.xml` 彻底省略 `android:description` 与 `android:summary`，系统页面无法展示任何风险说明。
  2. 与此同时，已导出的后台服务 `com.wjnjrmigikmpher.efaunxm.lqmgyyfk` 在 `onStartCommand()` 中进入 `while(true)` 无限循环：每次 `Thread.sleep(1000)` 后复查 `Settings.Secure.enabled_accessibility_services`，只要检测到服务尚未启用，便立即以 `FLAG_ACTIVITY_NEW_TASK | CLEAR_TOP | RESET_TASK_IF_NEEDED` 再次拉起 `ACTION_ACCESSIBILITY_SETTINGS`。
  3. 一旦受害者尝试按返回键退出系统设置，不到 1 秒便会被强行拉回无障碍设置页，形成无法逃逸的拒权死循环；针对特定厂商（如 MIUI），代码还会解密构造 `miui.intent.action.APP_PERM_EDITOR` 指向 `com.miui.securitycenter.permissions.PermissionsEditorActivity` 进入厂商权限编辑页。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项伪装名称】**
> * `"Google Update"`（`AndroidManifest.xml` 无障碍服务 `android:label`：Google 更新，且无用途描述）

#### 阶段 4：获权后全量监听、模拟点击与自动阻止撤权

* **行为序列与强迫交互**：
  1. 当用户被迫开启 `Google Update` 后，`hfstolkr.onServiceConnected()` 将 `eventTypes` 设为 `-1`、`flags` 设为 `17`，开启全局全量窗口事件监听。
  2. 核心控制类 `e` 通过 `findAccessibilityNodeInfosForViewId` 定位目标界面控件，并调用 `performAction(16)` 执行自动化点击（字符串常量含 `AccessibilityClickButton`）；同时窃取短信（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）与通讯录数据。
  3. 若受害者后续试图在系统设置中关闭该无障碍服务，木马会在 `onAccessibilityEvent` 中对事件文本进行包含匹配并触发自动化点击拦截撤权，同时向控制端上报日志标识 `Blocked attempt to disable accessibility service[143523#]`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面对用户的显式对话弹窗（日志及控制常量记录有 `"Blocked attempt to disable accessibility service[143523#]"`、`"AccessibilityClickButton"`）。

---

### 真实样本静态逆向与代码对抗特征

* **三层字符串加密与明文 Base64 伪装 HTML**：
  * 样本未加壳（1 个 `classes.dex` 共 `616,848` 字节），未发现从远端动态下发 HTML 的通道；伪造无障碍设置页 HTML 以明文 Base64 直接内嵌在 `classes.dex` 中，包含完整 CSS 动画（`st01` 闪烁呼吸动画）与 `objLang` 多国语言表。
  * 其余 471 条字符串常量（含控制日志、厂商权限页 Intent、`Settings.Secure` 键名与诱导提示语）全部采用 **RC4（密钥取自加密串首 12 字符）+ Hex + Base64** 三层硬编码隐藏。
* **随机化命名与无描述 XML 配置**：
  * 包名与关键组件全部采用随机字母命名（`com.wjnjrmigikmpher.efaunxm`、`fgakwv`、`ascvgkhzwyroo`、`lqmgyyfk`、`hfstolkr`），并配合多处 `label=""`、`Theme.NoDisplay`、`excludeFromRecents` 隐匿后台 Activity。
  * `res/xml/tttannftd.xml` 仅配置监听事件与 `canRetrieveWindowContent="true"`、`flagIncludeNotImportantViews`，无 `android:description` 或 `android:summary` 披露读屏能力。
* **1 秒无限重跳与 MIUI 权限编辑器直达锚点**：
  * `com.wjnjrmigikmpher.efaunxm.ascvgkhzwyroo$c#openAccessibilityService` 绑定 HTML JS 桥直接跳转 `ACCESSIBILITY_SETTINGS`。
  * `com.wjnjrmigikmpher.efaunxm.lqmgyyfk#onStartCommand` 内置 `while(true) { Thread.sleep(1000); ... }` 轮询拉起循环；`fgakwv#onCreate` 注册 10 秒周期 `AlarmManager` 广播自拉起。
  * `e.a(Context)` / `a.a(Context, ...)` 解密构造 `miui.intent.action.APP_PERM_EDITOR` 跳转 MIUI 权限编辑器，并结合 `hfstolkr.onServiceConnected` 与 `e.a` 实现阻止撤权（`Blocked attempt to disable accessibility service[143523#]`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Hackers Breached MDM Servers to Install Android Malware (GBHackers / MalRadar 关联事件源)](https://gbhackers.com/hackers-breached-mdm-servers-to-install-android-malware/)
* **真实下载样本**：
  * MalRadar 2014–2021 恶意样本归档（2020 年样本），SHA-256：`4254670ea5f353263570792a8ff4a1e6ea35999c2454fa1ec040786d7be33b69`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Cerberus_4254670ea5f35326.apk`
  * 本地原始样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\cebruser__4254670ea5.apk`
