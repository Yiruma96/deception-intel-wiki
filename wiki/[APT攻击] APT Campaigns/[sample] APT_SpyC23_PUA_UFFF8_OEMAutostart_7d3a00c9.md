# [sample] APT-C-23（Arid Viper）SpyC23 样本分析：7 动态变脸图标、私用区字符 U+FFF8、国产 OEM 自启与 Privacy Center 无障碍案（7d3a00c9）

* **攻击类型**：国家级 APT 移动端定向间谍攻击（`Google Play services for Edge` / `Telegram` 双重伪装 + 7 组可随机切换系统级图标 `activity-alias` + 私用区字符 `U+FFF8` 隐名 + 5 个不可取消恐吓弹窗连环索权 + 小米/华为/荣耀自启页深链与 `Dev Tools` 标签伪装 + 无障碍 `Privacy Center` 自动代点确认及设备管理器防卸载）
* **活跃时间与地区**：2020 年捕获活跃（2020 年 9 月由 ESET WeLiveSecurity 披露 `APT-C-23` 演进活动） · 中东地区定向目标 · 具体受害人数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族与威胁组织**：`SpyC23` / Arid Viper（APT-C-23）
  * **包名、版本与体量**：`com.telegram.safe` · APK 体积 `27,244,668` 字节（未加壳标准 APK，含 2 个 DEX 共 `3,569,596` 字节；`assets/Files/asset.apk` 另含二阶段载荷）
  * **双重伪装身份与动态别名**：
    * 主应用名：冒充系统组件 `Google Play services for Edge`
    * 启用中的桌面 `Launcher` 别名：冒充通讯应用 `Telegram`（使用 Telegram 图标）
    * 其余 6 个 `enabled="false"` 别名：共用主入口 `Main`，根据 `RANDOM_ICON` / `ICON_CHANGED` 配置动态切换为 `Wi-Fi`、`Chrome`、`Play Services`、`Bixby`、系统 `设置`、透明空白（`sys_name` = 私用区不可见字符 `U+FFF8`）等图标与名称
    * 小米详情页跳转伪装标签（`package_label`）：`Dev Tools`
    * 无障碍服务类与列表显示名：`net.axel.app.serses.SERS_037` / `Privacy Center`（`res/xml/serviceconfig.xml` 未配置 `android:description`）
  * **C2 接口线索**：`protect/`（上报 `Accessibility_check` 状态）、`new_full/`、`new_domains`
  * **高危权限（Manifest 声明 35 项 / 核心敏感能力）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa`
  * **本地归档路径**：
    * 样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23_7d3a00c93cbf15df.apk`
    * 原始恶意样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__7d3a00c93c.apk`
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：双重品牌伪装、7 组系统图标变脸与冷启动校验

* **行为序列与强迫交互**：
  1. 应用外层同时盗用系统组件名称 `Google Play services for Edge` 与社交软件 `Telegram`（默认激活的 `net.axel.app.Launcher` 别名显示为 `Telegram` 图标与名称），同时在 `AndroidManifest.xml` 中预置 7 个共用 `net.axel.app.activities.Main` 的 `activity-alias`，运行期依据 `RANDOM_ICON` / `ICON_CHANGED` 标志动态切换为 Wi-Fi、Chrome、Play Services、Bixby、设置或引用 `sys_name`（私用区字符 `U+FFF8`）的空白图标名称。
  2. 用户冷启动进入 `Main.onCreate()`：若检测到 `SDK >= 29` 且 `INSTA_APP_AUTOMATIC` 开启，则按 `RANDOM_ICON` 值直接跳转 `WIFI_SETTINGS`、`SETTINGS` 或应用市场后退出；否则转入 `net.axel.app.activities.Telegram` / `Real_App` 引导链。
  3. 当 `Main.n` 或 `Main$a.a` 检测到网络或代理环境校验未通过时，弹出 `"No_Internet"` Toast 提示并 `finish()` 拒绝进入，随后由后台定时任务与接收器（`RES_033 TurnOnServices`、`RES_024 SMS_RECEIVED`、`FirebaseMessService`）重新调度 `SERS_006` / `SERS_004` 并调用 `k.E` 定时拉起。
* **真实诱骗原话 / 界面文案**：

> **【身份伪装名称与环境校验提示】**
> * 主应用名：`"Google Play services for Edge"` / 默认启动别名：`"Telegram"`
> * 隐名别名字符（`sys_name`）：`"\ufff8"`（私用区字符 `U+FFF8`，造成系统界面空白挤出式显示）
> * 环境拒绝提示（Toast）：`"No_Internet"`
> * 预置安全恐吓文案（`res/values/strings.xml`）：`"Android system detected some potential threats that might hack your phone.Click on the app to remove it"`（安卓系统检测到可能入侵你手机的潜在威胁。点击该应用将其移除。）

#### 阶段 2：5 联不可取消原生恐吓弹窗与返回续弹循环

* **行为序列与强迫交互**：
  1. 冷启动进入 `net.axel.app.activities.Telegram` 后，`onCreate()` 立即调用 `q()` 弹出第 1 个原生 `AlertDialog`（调用 `setCancelable(false)` 禁用返回键与外部点击取消，仅提供单一正向按钮 `PositiveButton`，并借助 `setOnShowListener` 做展示后处理）。
  2. 该弹窗以“聊天应用必须启用该属性才能接收聊天通知”为借口，迫使用户点击确定按钮（`Telegram$e` / `$a` / `$i` 等回调），通过 `k.n(Context, String)` 构造 `android.settings.APPLICATION_DETAILS_SETTINGS`（指向 `package:com.telegram.safe`）跳转系统应用详情页。
  3. 无论用户是否在系统页面授予权限，只要返回 `Telegram` Activity 并触发 `onActivityResult()`（`requestCode = 41` 等），`Telegram` 立即依次调用 `s()`、`r()`、`t()` 续弹第 2、3、4 个同样 `setCancelable(false)` 且无跳过按钮的恐吓弹窗，分别以“无法加密聊天消息”“无法发送私密消息”“无法使用私密视频通话”威胁用户，构成“返回即续弹”的压栈死循环。
* **真实诱骗原话 / 界面文案**：

> **【`Telegram` 活动 5 联不可取消恐吓弹窗逐字原文（`res/values/strings.xml` `Error_Message1`–`Error_Message4`）】**
> * 第 1 弹（`Telegram#q` / `Error_Message1`）：`"It is a Chat App, If you don't Enable this property you won't receive chat notifications."`（这是一款聊天应用，如果你不启用该属性，你将收不到聊天通知。）
> * 第 2 弹（`Telegram#s` / `Error_Message2`）：`"It is a Chat App, If you don't Enable this property system won't encrypt chat messages."`（这是一款聊天应用，如果你不启用该属性，系统将不会加密聊天消息。）
> * 第 3 弹（`Telegram#r` / `Error_Message3`）：`"It is a Chat App, If you don't Enable this property system won't allow to you to send private messages."`（这是一款聊天应用，如果你不启用该属性，系统将不允许你发送私密消息。）
> * 第 4 弹（`Telegram#t` / `Error_Message4`）：`"It is a Chat App, If you don't Enable this property you won't use private video chat property."`（这是一款聊天应用，如果你不启用该属性，你将无法使用私密视频通话功能。）

#### 阶段 3：国产 OEM（小米/华为/荣耀）自启深链跳转与无障碍伪装开启

* **行为序列与强迫交互**：
  1. 弹窗链推进至 `Telegram#p()`（第 5 弹，`Error_Message5`），以“系统会因电池优化屏蔽功能”为由要求用户放行后台限制。
  2. 点击确定按钮触发 `Telegram$k.onClick()`，按 `Build.MANUFACTURER` 与 `AppController.h` 分支精准跳转主流国产手机厂商后台管理页面：
     * **小米设备**：跳转 `com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`，并刻意传入 `package_label = "Dev Tools"` 掩盖真实应用名 `com.telegram.safe`；
     * **华为设备**：跳转 `com.huawei.systemmanager.StartupNormalAppListActivity`；
     * **荣耀设备**：跳转 `com.huawei.systemmanager.appcontrol.StartupAppControlActivity`。
  3. 样本的本地 DEX 中未包含 `ACTION_ACCESSIBILITY_SETTINGS` 跳转代码或自绘无障碍开关教学页（具体无障碍开启指引由 `protect/`、`new_full/`、`new_domains` 等 C2 接口或推送通道驱动）；而在系统“设置 → 无障碍 → 已下载的服务”中，恶意服务 `net.axel.app.serses.SERS_037` 以 `"Privacy Center"`（隐私中心）为名注册且不提供任何 `android:description` 说明。
  4. 用户一旦开启无障碍，本地函数 `k.y(Context)` 读取 `enabled_accessibility_services` 校验结果，并调用 `k.l(Context, String)` 将 `Accessibility_check` 状态上报至 C2 `protect/` 接口。
* **真实诱骗原话 / 界面文案**：

> **【电池优化恐吓弹窗（`Telegram#p` / `Error_Message5`）与系统列表伪装名】**
> * 第 5 弹正文（`Error_Message5`）：`"It is a Chat App, If you don't Enable this property system will block some properties due to battery optimization."`（这是一款聊天应用，如果你不启用该属性，系统会因电池优化而屏蔽部分功能。）
> * 小米管理页伪造显示标签：`Dev Tools`
> * 系统无障碍列表服务名：`Privacy Center`（无 `android:description`）

#### 阶段 4：设备管理器防卸载恐吓、无障碍自动代点确认与窃密控制

* **行为序列与强迫交互**：
  1. 为防止受害者卸载恶意程序，应用同时引导激活 `DeviceAdmin` 设备管理器，在激活页宣称必须激活 `Google Play services for Edge` 才能接收聊天通知，并在停用警告中谎称其为系统应用、卸载将导致设备损坏（响应 `DEVICE_ADMIN_DISABLE_REQUESTED`）。
  2. 无障碍服务 `SERS_037` 获权后，配置全局监听（`typeAllMask`、`packageNames="@null"`、`canRetrieveWindowContent=true`）。在 `onAccessibilityEvent()` 收到事件类型 `32`（`TYPE_WINDOW_STATE_CHANGED`）时，通过 `findAccessibilityNodeInfosByViewId` 查找 `com.android.settings:id/left_button` 与 `android:id/button1` 并自动执行 `performAction(16)`（点击确认/拦截撤权）。
  3. 服务同时监控 `android.app.AlertDialog` 文本截取 USSD 弹窗号码并识别 WhatsApp 通话，结合短信、通讯录、录音及 `assets/Files/asset.apk` 二阶段载荷持续窃密。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器激活说明与防卸载恐吓文案（`res/values/strings.xml`）】**
> * 激活说明（`device_description`）：`"You Need To Active Google Play services for Edge To Receive Chat Notifications"`（你需要激活 Google Play services for Edge 才能接收聊天通知）
> * 停用防卸载警告（`admin_receiver_status_disable_warning`）：`"Google Play services for Edge is a system app, you cannot Uninstall it for your device not to be damaged."`（Google Play services for Edge 是系统应用，为免设备损坏你无法卸载它。）

---

### 真实样本静态逆向与代码对抗特征

* **7 组 `activity-alias` 与 `U+FFF8` 隐名机制**：
  * `AndroidManifest.xml` 声明 7 个共用主入口 `net.axel.app.activities.Main` 的 `activity-alias`（`net.axel.app.Launcher` 显示为 `Telegram`，其余 `enabled="false"` 别名涵盖 Wi-Fi、Chrome、Play Services、Bixby、设置及引用 `@string/sys_name` = `\ufff8` 的透明入口），通过 `RANDOM_ICON` / `ICON_CHANGED` 标志在运行期切换。
* **无障碍配置（`res/xml/serviceconfig.xml`）**：
  * 服务类：`net.axel.app.serses.SERS_037`，`android:label="Privacy Center"`，`exported="true"`；配置 `typeAllMask`、`packageNames="@null"`、`canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，且未配置 `android:description`。
* **关键类与代码锚点**：
  * `net.axel.app.activities.Main#onCreate / #l / #n` 与 `net.axel.app.utils.k#x`：冷启动检测 `INSTA_APP_AUTOMATIC` 与网络/代理校验（`No_Internet` Toast）。
  * `net.axel.app.activities.Telegram#onCreate / #onActivityResult / #q / #s / #r / #t / #p`：5 个 `setCancelable(false)` 弹窗链及 `setOnShowListener`（`Telegram$l/$f/$b/$h/$j`）控制逻辑。
  * `net.axel.app.activities.Telegram$k#onClick`：按 `Build.MANUFACTURER` 分流跳转小米 `com.miui.securitycenter/com.miui.appmanager.ApplicationsDetailsActivity`（注入 `package_label="Dev Tools"`）、华为 `StartupNormalAppListActivity` 与荣耀 `StartupAppControlActivity`。
  * `net.axel.app.utils.k#n(Context,String)`、`k#y(Context)` 与 `k#l(Context,String)`：分别负责 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转、读取 `enabled_accessibility_services` 状态及向 `protect/` 上报 `Accessibility_check`。
  * `net.axel.app.serses.SERS_037#onServiceConnected / #onAccessibilityEvent`：当 `eventType == 32` 时，自动对 `com.android.settings:id/left_button` 与 `android:id/button1` 执行 `performAction(16)`；拦截 `android.app.AlertDialog` 中的 USSD 号码与 WhatsApp 通话信息。
  * `assets/Files/asset.apk`：随包内嵌二阶段载荷；未加壳的 2 个 DEX 共 `3,569,596` 字节，Manifest 声明 35 项权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: APT-C-23 group evolves its Android spyware](https://www.welivesecurity.com/2020/09/30/aptc23-group-evolves-its-android-spyware/)
* **真实下载样本**：
  * **SpyC23 `com.telegram.safe` 实样**：SHA-256 `7d3a00c93cbf15df1afab245f9be47feb27c862d51581dadaec50378bee7d5fa` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23_7d3a00c93cbf15df.apk`（原样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__7d3a00c93c.apk`）
