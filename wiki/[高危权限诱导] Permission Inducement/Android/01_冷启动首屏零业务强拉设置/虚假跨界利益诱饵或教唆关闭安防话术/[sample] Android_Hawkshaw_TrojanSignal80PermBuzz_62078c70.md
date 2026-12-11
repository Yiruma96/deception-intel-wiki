# [sample] Android 商业间谍软件 Hawkshaw 重打包 Signal 官方包名「Buzz」借不可取消拒权死循环与全系统击键入库案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、主流加密通讯应用官方包名重打包伪装、不可取消拒权死循环重弹与全系统击键窃取
* **活跃时间与地区**：2021 年（归档于 `MalRadar_2014_2021` 样本池，关联 Check Point 披露的 Hawkshaw / Rogue 远控木马家族） · 面向英语用户分发 · 实样未加壳，APK 体积 `57,565,464` 字节（含 3 个明文 DEX、`apk_entries=3869`，保留 Signal 官方原生 `.so` 组件与 `META-INF/CERT.RSA` 调试签名）
* **涉事软件与样本**：
  * **伪装应用名 / 劫持包名 / 真实载荷空间**：桌面与无障碍列表显示名 `Buzz` / 盗用 Signal 官方包名 `org.thoughtcrime.securesms`（`targetSdk=28`） / 核心恶意代码位于 `me.hawkshaw.*`
  * **伪装无障碍服务名 / 服务类**：`Buzz` / `me.hawkshaw.tasks.Accessibility`
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`
  * **恶意家族**：`Hawkshaw`
  * **声明高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`RECORD_AUDIO`、`CAMERA`（原档记录总计声明 80 项权限）
  * **样本 SHA-256**：`62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_62078c7099dd3485.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：重打包 Signal 官方包名与「Buzz」加密通讯引导页伪装

* **行为序列与强迫交互**：
  1. 样本直接盗用知名加密通讯应用 Signal 的官方包名 `org.thoughtcrime.securesms`，保留 `libringrtc`、`libsqlcipher`、`libargon2` 等官方原生库组件作伪装外壳，而将桌面与服务显示名改为 `Buzz`，以「随身携带隐私、加密聊天与安全通话」引导插画界面诱导受害者继续配置。
  2. 后台主控入口 `me.hawkshaw.HawkshawMainActivity` 在 Manifest 中设置 `android:excludeFromRecents="true"` 隐匿最近任务轨迹；`onCreate` 检查 `ForceOpenPermissions` 或 `!isPermissionsGiven()` 时，通过 `CryptUtil.decrypt` 从 `meta-data` 解出预设 Firebase 凭据执行 `LoginUtils.initLogin()` 自动接入远控链。
* **真实诱骗原话 / 界面文案**：

> **【应用首次启动引导页文案（真机实拍）】**
> * 主标语：`"Take privacy with you. Be yourself in every message."`（“随身携带隐私。在每一条消息中做真实的自己。”）
> * 交互控件：`"Terms & Privacy Policy"` / `"CONTINUE"`（“条款与隐私政策 / 继续”）

![阶段 1 实景（本机实拍）：SHA-256 前缀 `62078c7099dd` 样本模拟器实采，伪装为通讯工具 `Buzz` 的首屏引导页，展示人物持手机插画、隐私承诺标语与「CONTINUE」按钮](../../../../assets/samples/android/62078c7099dd_emu_step1.png)

#### 阶段 2：通讯联系借口前置弹窗与计数重试运行时权限链

* **行为序列与强迫交互**：
  1. 用户点击引导页 `CONTINUE` 后，应用立即弹出自定义蓝白说明对话框，声称需要访问联系人和媒体文件以连接好友、收发消息与进行安全通话，引导点击 `CONTINUE` 放行系统运行时权限（`NOT NOW` 与 `CONTINUE` 并置）。
  2. 随即 `HawkshawMainActivity#c()` 调用 `ActivityCompat.requestPermissions(this, Constants.PERMISSIONS, 16)` 连续索取通讯录、短信、相机、录音、拨号等危险权限。
  3. **拒权重试机制**：`onRequestPermissionsResult` 将授权结果按 `"Permission: %s, Result: %s"` 写入本地日志；一旦检测到任一 `grantResults` 为 `-1`（拒绝），则将计数器 `this.a` 递减并重新调用 `c()` 再次弹出系统授权框，直至通过；全部通过后检测 `isIgnoringBatteryOptimizations` 并跳转 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 白名单页（`requestCode=0`）。
* **真实诱骗原话 / 界面文案**：

> **【自定义前置权限说明弹窗文案（真机实拍）】**
> * 正文：`"Buzz needs access to your contacts and media in order to connect with friends, exchange messages, and make secure calls"`（“Buzz 需要访问您的联系人和媒体，以便与好友建立联系、交换消息并进行安全通话”）
> * 按钮：`"NOT NOW"` / `"CONTINUE"`（“暂不 / 继续”）

![阶段 2 实景（本机实拍）：SHA-256 前缀 `62078c7099dd` 样本模拟器实采，`Buzz` 弹出自定义权限理由对话框，以连接好友和安全通话为由索取联系人与媒体权限](../../../../assets/samples/android/62078c7099dd_emu_step2.png)

#### 阶段 3：不可取消原生弹窗与「取消或返回即重弹」无障碍死循环

* **行为序列与强迫交互**：
  1. 运行时权限与电池优化步骤结束并回调 `onActivityResult(0, -1, null)` 后，`HawkshawMainActivity#a()` 先调用 `e()` 检查 `Settings.Secure.enabled_accessibility_services`；若服务尚未开启，立即构建 `setCancelable(false)` 的系统原生 `AlertDialog`（返回键与点击框外均无效）。
  2. 点击 `OK` 触发 `HawkshawMainActivity$enableAccessibility$1#onClick`，直接执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1)` 跳转系统无障碍服务列表。列表中显示服务名为 `Buzz`，描述文案谎称「无障碍功能帮助我们保护您的设备」。
  3. **完整拒权死循环**：若用户在引导弹窗点击 `Cancel`（`$enableAccessibility$2#onClick`），监听器仅调用 `dialogInterface.cancel()` 后立即主动回调 `this.a.onActivityResult(1, 0, null)`；而若用户进入系统无障碍页但未开启开关便直接返回，同样触发 `onActivityResult(1, ...)`。两种路径下 `e()` 均返回 `false`，流程随即**再次调用 `a()` 重新弹出同一不可取消对话框**，形成无论取消还是返回都无法脱离的死循环，直至用户妥协开启 `Buzz` 无障碍服务。
* **真实诱骗原话 / 界面文案**：

> **【不可取消无障碍循环引导弹窗（`HawkshawMainActivity#a` / `strings.xml#L1308-L1309`）】**
> * 标题：`"Enable Accessibility Settings"`（“启用无障碍设置”）
> * 正文：`"Locate app Buzz and enable accessibility."`（“找到应用 Buzz 并启用无障碍功能。”）
>
> **【系统无障碍列表伪装说明（`res/xml/accessibility_service_config.xml` / `strings.xml#L1106`）】**
> * 服务名：`"Buzz"`
> * 服务说明：`"Accessibility helps us to secure your device"`（“无障碍功能帮助我们保护您的设备。”）

#### 阶段 4：附加权限应用详情引导、通知读取、录屏与设备管理器接力

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，同一权限链继续串行推动剩余高危系统授权：
     * `requestCode == 6` 调用 `HawkshawMainActivity#g()` 弹出 `"Additional Permissions"` 不可取消弹窗，点击确定由 `openAppSettings$1#onClick` 携带 `Uri.fromParts("package", getPackageName(), null)` 跳往系统应用详情页 `APPLICATION_DETAILS_SETTINGS` 补充权限；
     * `HawkshawMainActivity#h()` 检测 `Settings.canDrawOverlays(this)` 为假时拉起悬浮窗权限页（`MANAGE_OVERLAY_PERMISSION`，`requestCode=7`）；
     * `HawkshawMainActivity#b()` 弹出 `"Enable Read Notifications"` 硬编码不可取消弹窗索取通知使用权，并同步串联 `MediaProjection` 录屏与 `ADD_DEVICE_ADMIN` 设备管理器授权。
* **真实诱骗原话 / 界面文案**：

> **【附加权限诱导弹窗（`HawkshawMainActivity#g` / `strings.xml#L1108`）】**
> * 标题：`"Additional Permissions"`（“附加权限”）
> * 正文：`"Please take a look at settings and provide extra permissions if needed."`（“请查看设置并在需要时提供额外权限。”）
>
> **【通知读取诱导弹窗（`HawkshawMainActivity#b` 硬编码字符串）】**
> * 标题：`"Enable Read Notifications"`（“启用读取通知”）
> * 正文：`"Locate Buzz in settings and enable it.\nPush notifications give you a better user experience and promote your learning progress. You can change this at any time in App-Settings"`（“在设置中找到 Buzz 并启用它。推送通知能带来更好的体验并促进你的学习进度，你可以随时在应用设置中更改。”）

#### 阶段 5：全系统点击与键入文本静默入库（`Keylogger`）

* **行为序列与强迫交互**：
  1. `me.hawkshaw.tasks.Accessibility` 配置了 `accessibilityEventTypes=typeAllMask`、`canRetrieveWindowContent="true"` 与 `flagReportViewIds`，未限制监听目标包名。
  2. 服务获权激活后，每当 `onAccessibilityEvent` 捕获 `eventType == 1`（`TYPE_VIEW_CLICKED`）或 `eventType == 16`（`TYPE_VIEW_TEXT_CHANGED`）时，立即调用 `Accessibility#a(AccessibilityEvent)` 提取 `getText()` 合并文本并附加 `(CLICKED)|` 或 `(TEXT)|` 前缀。
  3. 所有采集到的点击控件文本与输入框击键明文，均按时间戳实时写入远端 Firebase 路径 `user-data/<uid>/<uuid>/keylogger/keylogger/<timestamp>`，完成后台静默键录窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术（事件前缀格式为 `(CLICKED)| ...` 与 `(TEXT)| ...` 后台写入）。

---

### 真实样本静态逆向与代码对抗特征

* **容器与多 DEX 混合特征**：未加壳标准多 DEX APK（包含 3 个明文可读 DEX 文件，总计 `3,869` 个 ZIP 条目，使用 `Android Debug` 测试签名）。包内携带 `libringrtc`、`libsqlcipher`、`libargon2` 等 Signal 官方原生 `.so` 组件库用于伪装合法通讯应用体量，并非商业加固壳，恶意控制逻辑全量位于 `me.hawkshaw.*` 包空间。
* **官方包名劫持与权限膨胀**：直接劫持 `org.thoughtcrime.securesms` 包名并将声明权限膨胀至 80 项（含无障碍、设备管理、悬浮窗、短信收发、系统设置写入 `WRITE_SETTINGS` 等）；界面词元命中 `password` / `login` / `signin` / `credential` / `display dialog`。
* **关键代码锚点**：
  * **计数重试与循环逼权**：`me.hawkshaw.HawkshawMainActivity#c()` 与 `onRequestPermissionsResult`（拒绝计数重试）；`HawkshawMainActivity#a()`（`setCancelable(false)` 弹窗）配合 `$enableAccessibility$1#onClick`（跳设置）、`$enableAccessibility$2#onClick`（`dialog.cancel()` 后强行回调 `onActivityResult(1, 0, null)`）与 `HawkshawMainActivity#e()`（读取 `Settings.Secure.enabled_accessibility_services` 校验，未开启即再次重弹 `a()`）。
  * **全系统击键入库**：`me.hawkshaw.tasks.Accessibility#onAccessibilityEvent` 与 `Accessibility#a(AccessibilityEvent)` 提取全局点击与输入文本，上报至 `user-data/<uid>/<uuid>/keylogger/keylogger/<timestamp>`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Going Rogue: A Mastermind Behind Android Malware Returns With a New RAT (Check Point Research)](https://research.checkpoint.com/2021/going-rogue-a-mastermind-behind-android-malware-returns-with-a-new-rat/)
* **真实下载样本**：
  * 样本 SHA-256：`62078c7099dd3485b45ac8bec8fcecbc2662f6c21d3b309dc7a865df6a822794`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hawkshaw_62078c7099dd3485.apk`
