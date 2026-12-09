# [sample] APT-C-23（Arid Viper）SpyC23 样本分析：PureTalk/Google Play for Atom 7 别名变脸与 Privacy Center 窃取 USSD 案（54f2aa69）

* **攻击类型**：国家级 APT 移动端定向间谍攻击（`Google Play services for Atom` / `PureTalk` 身份伪装 + 7 组可动态切换桌面图标 `activity-alias` 及 `U+FFF8` 不可见字符标签 + 伪装功能清单配不可取消恐吓弹窗连环逼授通知监听/设备管理员/录屏/自启动 + 无障碍 `Privacy Center` 静默点掉撤权框与窃取 USSD 弹窗号码）
* **活跃时间与地区**：2020 年捕获活跃（2020 年 9 月由 ESET WeLiveSecurity 披露 `APT-C-23` 演进活动） · 中东地区（针对 `056` / `059` 号段移动用户） · 具体受害人数与涉案金额原始材料未披露
* **涉事软件与样本**：
  * **恶意家族与威胁组织**：`SpyC23`（`SpyC23-APT-C-23`） / Arid Viper（APT-C-23）
  * **包名、版本与体量**：`com.puretalk` · `targetSdk=22` · APK 体积 `6,572,852` 字节（未加壳标准 APK，含 2 个 DEX 共 `3,589,416` 字节）
  * **伪装身份与 7 重图标别名**：
    * 主应用名：冒充系统组件 `Google Play services for Atom`
    * 默认启动别名（`net.axel.app.Launcher`）：`PureTalk`（图标 `@drawable/logo`）
    * 其余预埋 `activity-alias`：`Wifi`、`Chrome`、`Play Services`、`Maps`、`Extra`（标签引用 `@string/sys_name` = `\ufff8` 不可见字符）、`Extra_Non_Trans`
    * 无障碍服务类与列表显示名：`net.axel.app.serses.SERS_037` / `Privacy Center`（`res/xml/serviceconfig.xml` 未配置 `android:description`）
  * **签名证书主题**：`Email Address: lorenz@londatiga.net, Common Name: Lorensius W. L. T, Organizational Unit: AndroidDev, Organization: Londatiga, Locality: Bandung, State/Province`
  * **高危权限（Manifest 声明 35 项 / 核心敏感能力）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`
  * **样本 SHA-256**：`54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e`
  * **本地归档路径**：
    * 样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_54f2aa690954ddfc.apk`
    * 原始恶意样本库：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__54f2aa6909.apk`
    * 关联主事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Arid Viper（APT-C-23）中东定向安卓间谍行动：SpyC23多图标变脸与GnatSpy无引导页USSD窃号.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多重品牌外衣、7 别名变脸与伪装功能清单入口

* **行为序列与强迫交互**：
  1. 样本外层同时使用 `Google Play services for Atom` 与默认桌面别名 `PureTalk` 伪装身份，并在 Manifest 中预埋 `Launcher`、`Wifi`、`Chrome`、`Play Services`、`Maps`、`Extra`（标签为不可见字符 `\ufff8`）、`Extra_Non_Trans` 共 7 个 `activity-alias`，通过 `PackageManager.setComponentEnabledSetting()` 动态切换图标和显示名。
  2. 用户点击桌面 `PureTalk` 图标进入 `net.axel.app.activities.Main`。`Main.onCreate()` 调用 `Main.a(Main.t)` 按 Android 版本与设备厂商动态拼装一张 `ListView` 权限/功能清单（`layout 0x7f0b001c`）：Android `< 29` 显示 `Virtual Notifications`，`>= 29` 显示 `Device Admin`，并列出 `Google Listener`、`Notifications Service`，对小米/华为且 `SDK >= 26` 设备追加 `Auto Start`——将敏感系统能力全部改写为普通功能项，刻意回避“无障碍”字样，且不提供任何「跳过」或「稍后」入口。
  3. 用户点击列表项后，`Main.MainOnClick()`（命中 ID `2131230961` / `2131230962`）跳转至引导承载界面 `net.axel.app.activities.PureTalk` 或 `Sign_Up`。
* **真实诱骗原话 / 界面文案**：

> **【主界面伪装清单与多别名名称】**
> * 桌面与主身份名：`"PureTalk"` / `"Google Play services for Atom"`
> * 隐身别名字符（`sys_name`）：`"\ufff8"`（不可见字符 `U+FFF8`）
> * 伪装功能清单列表项：`"Virtual Notifications"` / `"Device Admin"` / `"Google Listener"` / `"Notifications Service"` / `"Auto Start"`
> * 付费副本恐吓文案（`res/values/strings.xml` `Error_Message`）：`"Google Play services for Atom paid copy is installed in another device , It Will Be Uninstalled!"`（Google Play services for Atom 付费副本已在另一台设备上安装，它将被卸载！）

#### 阶段 2：不可取消「聊天功能失效」恐吓弹窗与拒权续弹循环

* **行为序列与强迫交互**：
  1. 进入 `PureTalk.onCreate()` 后，程序依据 `Main.t` 中包含的条目及授权标志位（如 `k.A()` 未满足、`PRO_STATE != "X"`、`VS_BTN` 未设置），使用 `androidx.appcompat.app.c$a` 连续弹出设置为 `setCancelable(false)` 的 `AlertDialog`（仅有一个 `OK` 按钮 `2131558418`，无取消或跳过选项；同时 `Main.onUserLeaveHint` / `onPause` 参与维持前台）。
  2. 弹窗标题被伪装成 `Messages Encryption`、`Private Messages`、`Enable Notifications`、`Private Video Chat`、`Power Optimization` 等常见隐私或聊天选项，正文则全部采用“如果不启用该属性，聊天应用功能将失效”的恐吓话术（`Error_Message1`–`Error_Message5`）。
  3. 点击 `PureTalk#t()` 弹窗（`Messages Encryption`）的 `OK` 按钮后，`PureTalk$k` / `PureTalk$a`（及 `Sign_Up$k`）通过 `startActivityForResult(..., 11)` 将用户直接推向系统通知使用权列表 `android.settings.ACTION_NOTIFICATION_LISTENER_SETTINGS`。
  4. 当用户从系统设置返回后，`PureTalk.onActivityResult()` 检查 `Settings.Secure.getString("enabled_notification_listeners").contains(packageName)`；若仍未授权，则立即循环重弹 `t()` / `r()` / `u()` / `p()` 弹窗，直至全部项完成授权，无任何降级路径。
* **真实诱骗原话 / 界面文案**：

> **【`PureTalk` 不可取消恐吓弹窗逐字原文（`res/values/strings.xml`）】**
> * 弹窗标题：`Messages Encryption`（`noti_perm`）/ `Private Messages`（`gp_protect_perm`）/ `Enable Notifications`（`enable_noti`）/ `Private Video Chat`（`virtual_perm`）/ `Power Optimization`（`xiaomi_autostart`）
> * `Error_Message1`（`PureTalk#q()`）：`"It is a Chat App, If you don't Enable this property you won't receive chat notifications."`（这是一个聊天应用，如果你不启用此功能，你将收不到聊天通知。）
> * `Error_Message2`（`PureTalk#t()`，跳转通知使用权）：`"It is a Chat App, If you don't Enable this property system won't encrypt chat messages."`（这是一个聊天应用，如果你不启用此功能，系统将不会加密聊天消息。）
> * `Error_Message3`（`PureTalk#r()`）：`"It is a Chat App, If you don't Enable this property system won't allow to you to send private messages."`（这是一个聊天应用，如果你不启用此功能，系统将不允许你发送私密消息。）
> * `Error_Message4`（`PureTalk#u()`，触发录屏授权）：`"It is a Chat App, If you don't Enable this property you won't use private video chat property."`（这是一个聊天应用，如果你不启用此功能，你将无法使用私密视频通话功能。）
> * `Error_Message5`（`PureTalk#p()`，跳转厂商自启页）：`"It is a Chat App, If you don't Enable this property system will block some properties due to battery optimization."`（这是一个聊天应用，如果你不启用此功能，系统会因电池优化而限制部分功能。）
> * 唯一按钮：`"OK"`

#### 阶段 3：设备管理员激活、录屏/自启动授信与无障碍 Privacy Center 潜伏

* **行为序列与强迫交互**：
  1. 随弹窗链推进，应用继续分别拉起三类系统受限授权界面：
     * `PureTalk#q()` → `PureTalk$i`：调用 `DevicePolicyManager` 拉起 `DeviceAdmin` 设备管理员激活页，声称必须激活 `Google Play services for Atom` 才能接收聊天通知，并在停用警告中谎称其为不可卸载的系统应用，卸载会损坏设备；
     * `PureTalk#u()` → `PureTalk$m` → `PureTalk#o()`：调用 `MediaProjectionManager.createScreenCaptureIntent`（`requestCode = 31`）索取屏幕录制授权；
     * `PureTalk#p()` → `PureTalk$o`：跳转小米/华为等厂商后台自启动管理页；另 `c.b.e` 申请 `MANAGE_OVERLAY_PERMISSION` 悬浮窗权限。
  2. 该样本 DEX 代码中未包含 `ACTION_ACCESSIBILITY_SETTINGS` 跳转或 `enabled_accessibility_services` 读写；其无障碍服务 `net.axel.app.serses.SERS_037` 在系统“设置 → 无障碍 → 已安装服务”中注册为温和的 `"Privacy Center"`（`res/xml/serviceconfig.xml` 无 `android:description` 说明），配合主清单中的 `Virtual Notifications` 诱导用户在系统列表中手动开启。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员伪装说明与系统无障碍列表名称（`res/values/strings.xml` & `AndroidManifest.xml`）】**
> * 设备管理员激活说明（`device_description`）：`"You Need To Active Google Play services for Atom To Receive Chat Notifications"`（你需要激活 Google Play services for Atom 才能接收聊天通知）
> * 设备管理员防停用恐吓（`admin_receiver_status_disable_warning`）：`"Google Play services for Atom is a system app, you cannot Uninstall it for your device not to be damaged."`（Google Play services for Atom 是系统应用，为避免设备损坏，你不能卸载它。）
> * 系统无障碍列表服务名（`android:label`）：`"Privacy Center"`（无 `android:description` 描述说明）

#### 阶段 4：无障碍自动点击阻止撤权、USSD 窃号与自动 BACK 消隐

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务 `net.axel.app.serses.SERS_037`，服务即凭借 `typeAllMask` + `canRetrieveWindowContent=true` 全局读取屏幕控件。
  2. 当 `SERS_037.onAccessibilityEvent()` 收到 `eventType == 32`（`TYPE_WINDOW_STATE_CHANGED`）时，自动调用 `findAccessibilityNodeInfosByViewId` 查找 `com.android.settings:id/left_button` 与 `android:id/button1` 并逐个执行 `performAction(16)`（自动点击），从而在用户试图停用设备管理器或撤销权限时自动点掉或阻断系统确认框（`eventType == 1` 时同时读取 `contentDescription`）。
  3. 当遇到 `android.app.AlertDialog` 且文本包含 `059` 或 `056` 号段（运营商 USSD 话费/本机号码弹窗）时，服务立即抓取号码写入 `MOBILE_NUMBER_USSD` 并调用 `k.i` 外传，紧接着执行 `performGlobalAction(1)`（`GLOBAL_ACTION_BACK`）关闭弹窗，避免受害者发现异常。
  4. 结合运行期调用 `setComponentEnabledSetting` 切换为 `Wifi`/`Chrome`/`Maps`/`Extra`（`\ufff8`）等别名，应用可长期隐身后台持续窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面文案（撤权阻断与 USSD 弹窗拦截均为无障碍服务后台静默执行）。

---

### 真实样本静态逆向与代码对抗特征

* **7 组 `activity-alias` 与 `U+FFF8` 标签混淆**：
  * `AndroidManifest.xml` 中注册 `Launcher`（`PureTalk`，`@drawable/logo`）、`Wifi`、`Chrome`、`Play Services`、`Maps`、`Extra`（标签引用 `@string/sys_name` = `\ufff8`）、`Extra_Non_Trans` 共 7 个 `activity-alias`，配合 `PackageManager.setComponentEnabledSetting` 动态替换桌面名称与图标。
* **无障碍配置（`res/xml/serviceconfig.xml`）**：
  * 服务类：`net.axel.app.serses.SERS_037`，`android:label="Privacy Center"`，`canRetrieveWindowContent="true"`，`canPerformGestures="false"`，`isAccessibilityTool="false"`，`accessibilityEventTypes="typeAllMask"`，`packageNames="@null"`（通配全部应用），未设置 `android:description`。
* **关键类与代码锚点**：
  * `net.axel.app.activities.Main#onCreate / #a / #MainOnClick`：调用 `Main.a(Main.t)` 按 SDK 版本与厂商（小米/华为）动态拼装伪装权限清单 `Main.t`，点击条目后跳转 `PureTalk` 或 `Sign_Up`。
  * `net.axel.app.activities.PureTalk#onCreate / #onActivityResult / #q / #r / #t / #u / #p / #o`：构建 `androidx.appcompat.app.c$a` `setCancelable(false)` 弹窗链；`PureTalk$k` / `PureTalk$a` 跳转 `ACTION_NOTIFICATION_LISTENER_SETTINGS`（`requestCode=11`）并在 `onActivityResult` 校验 `enabled_notification_listeners`；`PureTalk$i` 拉起 `DeviceAdmin` 激活；`PureTalk$m` 调用 `MediaProjectionManager.createScreenCaptureIntent`（`requestCode=31`）；`PureTalk$o` 跳转厂商自启管理页。
  * `net.axel.app.serses.SERS_037#onServiceConnected / #onAccessibilityEvent`：在 `eventType == 32` 时自动点击 `com.android.settings:id/left_button` 与 `android:id/button1`（`performAction(16)`）防撤权/防停用；捕获含 `059` / `056` 的 `android.app.AlertDialog` 写入 `MOBILE_NUMBER_USSD` 并通过 `k.i` 上报，随后 `performGlobalAction(1)` 关掉弹窗。
  * 样本为未加壳标准 APK（2 个 DEX 共 `3,589,416` 字节），Manifest 声明 35 项权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity: APT-C-23 group evolves its Android spyware](https://www.welivesecurity.com/2020/09/30/aptc23-group-evolves-its-android-spyware/)
* **真实下载样本**：
  * **SpyC23 `com.puretalk` 实样**：SHA-256 `54f2aa690954ddfcd72e0915147378dd9a7228954b05c54da3605611b2d5a55e` | 本地归档路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SpyC23-APT-C-23_54f2aa690954ddfc.apk`（原样本库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\SpyC23__54f2aa6909.apk`）
