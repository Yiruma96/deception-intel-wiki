# [事件] MonitorMinor与CallerSpy及LeifAccess伪系统安全服务：红绿清单索权、OPPO深链与CSS伪装二阶段DEX

* **攻击类型**：Android 高危权限诱导 / 伪系统安全服务型商业跟踪软件（Stalkerware）、定向网络间谍（Cyberespionage）与静默刷评/广告欺诈木马
* **活跃时间与地区**：2019 年（`CallerSpy`，Trend Micro 披露）至 2020 年（`MonitorMinor`，Kaspersky Securelist 披露；`LeifAccess`，McAfee Labs 披露）；面向全球 Android 终端用户（`MonitorMinor` 设备管理组件内含土耳其语标签 `Sistem Yöneticisi` 并内置多语言 Google Play 服务报错字符串，`CallerSpy` 针对国产 OPPO/ColorOS 机型定向适配悬浮窗权限深链）。（原始公开报告未披露具体发案数与涉案金额）
* **涉事软件与样本**：
  * **MonitorMinor（商业跟踪软件伪装 Google Service）**：桌面名与无障碍服务名均伪装为 `Google Service`，宣称身份涵盖 `SpyKontrol`（家庭监控）及 `Settings`、`Permission Request` 等系统组件；包名 `com.udxlbuno.plwnnhop`（2020 年，1,448,219 字节），无障碍服务类名 `com.udxlbuno.plwnnhop.core.listener.YwdgjvZpkx`（描述仅为 `"Receiver"`），隐藏别名 `activity-alias` `"WiFi"`（指向透明 Activity `QaOUNIFQMU`），设备管理器别名 `Sistem Yöneticisi`（`core.uKKtwYdAnp`）；关联网页域名：`http://spykontrol.com`、`https://pc.spykontrol.com/mul15/legal-info.jsp`；高危权限（共 35 项，含 9 项核心危险权限清单）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`MediaProjection`；SHA-256：`57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19` · 本地总库路径：[MonitorMinor_57881f388f12f7f0.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MonitorMinor_57881f388f12f7f0.apk)
  * **CallerSpy（定向间谍软件伪装 GSERVICES）**：桌面名与无障碍列表回退名均为 `GSERVICES`（冒用 `Google Play services`），包名 `com.sas.gservices.accesibility`（2019 年，3,751,505 字节），无障碍服务类名 `com.sas.gservices.accesibility.ACCESSIBILITY.notifications`（无 `android:label` 与 `android:description`，配置中残留模板包名 `com.example.abdullah.accesibility_service`）；高危权限（共 24 项）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`；SHA-256：`38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd` · 本地总库路径：[CallerSpy_38acf26161a2c642.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CallerSpy_38acf26161a2c642.apk)
  * **LeifAccess（静默刷评/自动点击木马伪装 SystemSecurityServices）**：桌面名与无障碍服务名均为 `SystemSecurityServices`（伪造系统防病毒服务），包名 `com.services.ibgpe.hflbsqqjrmlfej`（2020 年，307,935 字节），入口 Activity `com.axl.mngp.dibd`，无障碍服务类名 `com.services.AccService`，二阶段 DEX 伪装为 `assets/fields.css` 并通过 `DexClassLoader` 装载 `com.inter.interfaces.InterInterfaceImpl`；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`；SHA-256：`6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969` · 本地总库路径：[LeifAccess_6032c1a8b54f3daf.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LeifAccess_6032c1a8b54f3daf.apk)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统组件/Google 服务身份与隐蔽初始化

* **行为序列与强迫交互**：
  1. **MonitorMinor（`57881f38`）**：应用桌面名设为 `Google Service`，冷启动 `xAnOvZoepF` 展示经 `Html.fromHtml` 渲染的 `SpyKontrol` 家长控制/数字监控简介，声称可提供 1 天免费全功能网页控制台试用，点击唯一的 `Continue` 按钮后进入 `License Agreement` 许可协议页（尝试加载 `https://pc.spykontrol.com/mul15/legal-info.jsp`），随后跳转 `I'm new User / I'm already a Registered User` 分流并自动进入 `wcBSKjPZDV`（伪装标题为 `Settings`）。
  2. **CallerSpy（`38acf261`）**：应用名设 `GSERVICES`，在 `strings.xml` 内植入大量 `Google Play services` 故障与更新文案，冷启动 `MainActivity.onCreate` 界面仅显示单行文本 `"Please wait setting up application!"`，同步拉起前台服务 `AirddService` 并立即调用 `ActivityCompat.requestPermissions` 一次性申请 13 项运行时危险权限。
  3. **LeifAccess（`6032c1a8`）**：一阶段 APK 入口 `com.axl.mngp.dibd` 无任何业务界面与布局，用户点击桌面 `SystemSecurityServices` 图标后仅一闪而过，后台立刻通过 `com.axl.mngp.g#b`（Base64 + 16 轮循环 XOR）解密类名，从 `assets/fields.css` 提取二阶段 DEX 并经 `DexClassLoader` 反射调用 `InterInterfaceImpl#startA`。
* **真实诱骗原话 / 界面文案**：

> **【MonitorMinor 首屏试用与协议引导（`57881f38`）】**
> * `"SpyKontrol is a Parental Monitoring and control (digital surveillance) software application. using which you can access current phone's text message, call history, call recording, location , audio recording, camera and more from any web browser. After you register you will be able to do it using Dashboard, accessible at http://spykontrol.com SpyKontrol provide full access to it's functionality for free during 1 day."`（SpyKontrol 是一款家长监控（数字监管）软件，注册后可在任何网页浏览器中访问当前手机的短信、通话记录、通话录音、定位、环境录音、相机等功能，并提供 1 天全功能免费试用。）
> * `"I'm new User"` / `"I'm already a Registered User"`（我是新用户 / 我已是注册用户）
>
> **【CallerSpy 伪装 Google Play services 界面与资源话术（`38acf261`）】**
> * `"Please wait setting up application!"`（请稍候，正在设置应用！ — `activity_main.xml` 唯一前景文本）
> * `"%1$s won't work unless you enable Google Play services."` / `"Update Google Play services"` / `"%1$s is having trouble with Google Play services. Please try again."`（%1$s 需要启用 Google Play 服务才能运行 / 更新 Google Play 服务 / %1$s 与 Google Play 服务通信出现问题，请重试。 — 资源内混入的假故障/假更新文案）

![阶段 1 实景（本机实拍）：CallerSpy（38acf261）以 GSERVICES 冒用系统身份在启动阶段直接通过系统权限页批量索取联系人、通话记录、短信、文件、电话、麦克风、相机与定位权限](../../../../assets/samples/android/38acf26161a2_utg_storyboard.png)

![阶段 1 实景（本机实拍）：LeifAccess（6032c1a8）冒充 SystemSecurityServices 批量请求媒体、电话与联系人权限后停留在无 UI 空白等待页加载二阶段载荷](../../../../assets/samples/android/6032c1a8b54f_utg_storyboard.png)

#### 阶段 2：红绿清单批量索权、OPPO 定向深链与 `guide.gif` 教学引导

* **行为序列与强迫交互**：
  1. **MonitorMinor 红绿清单强制闸门**：`wcBSKjPZDV.onCreate()` 只要检测到权限未集齐，便拒绝渲染设置页并强制跳入 `AllowPermissionActivity`（标题 `Permission Request`）。页面以 9 个红/绿状态图标逐项列举通话状态、存储、通讯录、通话记录、短信、相机、定位、日历与录音权限，冷启动末尾即自动弹出系统权限请求框；全部授权后立即检测 `!Settings.canDrawOverlays(this)` 并跳转 `ACTION_MANAGE_OVERLAY_PERMISSION`（悬浮窗授权），副按钮则直接跳转 `ACTION_APPLICATION_DETAILS_SETTINGS` 指示用户在应用详情页手动开启全部权限。
  2. **CallerSpy 定向跳转 OPPO 悬浮窗深链**：`MainActivity.onCreate` 内调用 `initOPPO()` 逐级 `try/catch` 直接拉起国产 OPPO/ColorOS 厂商专属悬浮窗授权组件 `com.oppo.safe.permission.floatwindow.FloatWindowListActivity` 及 `com.coloros.safecenter...FloatWindowListActivity`，将受害者推向厂商受限权限页。当用户拒绝任一运行时权限时，`onRequestPermissionsResult` 立刻弹出 `AlertDialog` 威胁功能禁用，按钮 `OK` 调用 `openSettingToGetPermission()` 跳转系统应用详情页（`Cancel` 按钮文案被错拼为 `Canel`）。
  3. **LeifAccess 寄生系统页的 `guide.gif` 教学**：二阶段对象 `com.inter.obfuscated.an#b(Context)` 直接构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 送入系统无障碍列表，同时配合 `assets/guide.gif` 动图教学与无障碍详情说明，以“保护手机免受病毒侵害”为由指示用户点击右上角开启 `SystemSecurityServices` 开关。
* **真实诱骗原话 / 界面文案**：

> **【MonitorMinor 红绿清单页与详情引导文案（`57881f38`）】**
> * `"Please provide permission for the app to best use of this application."`（请提供权限，以便最佳使用本应用。 — `wTBjSvYaOk`）
> * `"Click on Settings, Go to Permissions and make sure you have enabled all the permissions for this application."`（点击设置，进入权限，确保你已为本应用开启所有权限。 — `yUyTSMQitY`）
> * `"Make sure you choose all the features enabled."`（请确保把所有功能都选择开启。 — `etGGbVVbqX`）
>
> **【CallerSpy 拒权恐吓重授权弹窗（`38acf261`）】**
> * `"You need to grant read contacts permission to use read contacts feature. Retry and grant it !"`（你需要授予读取通讯录权限才能使用读取通讯录功能。请重试并授予！）
> * `"You denied read contacts permission. So, the feature will be disabled. To enable it, go on settings and grant read phone state permission for the application"`（你拒绝了读取通讯录权限，功能将被禁用。要启用它，请到设置中为应用授予读取电话状态权限 — 按钮：`OK` / `Canel`）
>
> **【LeifAccess 防病毒教学与系统说明文案（`6032c1a8`）】**
> * `"Please click the button in the top right corner.\n\nTurn on accessibility to better protect your phone from viruses.\n\nPlease feel free to open."`（请点击右上角的按钮。开启无障碍，以更好地保护您的手机免受病毒侵害。请放心开启。 — `res/values/strings.xml#access_desc`）

![阶段 2 实景（本机实拍）：MonitorMinor（57881f38）冷启动展示 SpyKontrol 协议后进入红绿状态图标 Permission Request 清单页，强制逐一索取相机、定位、录音与联系人等 9 项高危权限](../../../../assets/samples/android/57881f388f12_utg_storyboard.png)

#### 阶段 3：伪装 Settings 开关回弹、裸项无障碍与拒权轮询重跳

* **行为序列与强迫交互**：
  1. **MonitorMinor**：回到 `wcBSKjPZDV`（伪 `Settings` 偏好页）后，点击无障碍 `CheckBoxPreference`（key=`c` 或 `p`）跳入系统无障碍设置列表开启名为 `Google Service`、描述仅为一词 `"Receiver"` 的服务。更隐蔽的是，点击瞬间应用故意执行 `setChecked(false)` 将开关立刻置回未勾选状态制造“尚未开启”错觉；若用户在 `AllowPermissionActivity` 离开或按返回键拒绝授权，`onStop()` 会立刻启动 `AllowPermissionActivity$1` 后台线程不断以 `FLAG_ACTIVITY_NEW_TASK` 重新拉回 `wcBSKjPZDV` 与 `AllowPermissionActivity` 形成死循环。
  2. **CallerSpy**：在系统无障碍列表中以不设 `android:label`、不设 `android:description` 的极简裸项 `GSERVICES` 出现；`MainActivity$1.run` 每 **500ms** 持续轮询 `hasPermissions()` 状态。
  3. **LeifAccess**：`com.inter.obfuscated.an#a(Context)` 持续读取 `Settings$Secure` 的 `accessibility_enabled` 与 `enabled_accessibility_services`（小写匹配包名），只要返回 `false` 便立即再次调用 `an#b(Context)` 重跳系统无障碍列表页，不提供任何取消或降级路径。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与服务描述文案】**
> * `"Google Service"` / `"Receiver"`（谷歌服务 / 接收器 — `MonitorMinor` 系统无障碍列表服务名与 `android:description`）
> * `"GSERVICES"`（无 `android:description` — `CallerSpy` 系统无障碍列表裸项）
> * `"SystemSecurityServices"`（系统安全服务 — `LeifAccess` 系统无障碍列表服务名）

#### 阶段 4：教唆关闭 Play Protect、设备管理器防卸载与获权后窃密/自动操作

* **行为序列与强迫交互**：
  1. **MonitorMinor 反安全扫描教唆与防卸载**：其 `strings.xml` 中硬编码了分步指导文本 `ljEsEGAHhG`，公然教唆用户进入手机 `Google Settings` 关闭 Play Protect 的设备威胁扫描与有害应用检测；同时注册伪装为土耳其语 `"Sistem Yöneticisi"`（系统管理员）的设备管理器组件（`core.uKKtwYdAnp`），监控停用与卸载尝试，并埋设名为 `"WiFi"` 的透明 `activity-alias` 隐藏入口，获权后借无障碍服务与 `MediaProjection` 持续窃取屏幕、短信、通话与录音。
  2. **CallerSpy 激活设备管理员与全量外泄**：待权限轮询通过后，`AsyncTask.onPostExecute` 立即调用 `makeDeviceAdministator()` 拉起 `ACTION_ADD_DEVICE_ADMIN` 激活设备管理器防止卸载，同时在后台读取短信、通讯录、通话记录与外置存储图片并依托 `StoreDataToRemoteServer` 上传，配合 `BOOT_COMPLETED`、`TimerCheckReceiver` 与 `AirddService` 实现长期驻留。
  3. **LeifAccess 静默自动点击与刷评/填充**：无障碍服务 `AccService#onAccessibilityEvent` 将全部界面事件经 `com.axl.mngp.a#a` 反射转发给二阶段 `setAccessEvent`，由 `com.inter.obfuscated.an` 调用 `findAccessibilityNodeInfosByViewId`、`performAction(16)` 自动点击、`dispatchGesture` 坐标手势以及剪贴板写入加 `performAction(1)/(32768)` 自动粘贴文本，用于后台自动化交互与静默刷评欺诈。
* **真实诱骗原话 / 界面文案**：

> **【MonitorMinor 反安全扫描教唆与设备管理器文案（`57881f38`）】**
> * `"★ Open \"Google Settings\" application on your phone ★ Go to Security ★ Disable \"Scan device for security threats\" ★ Disable \"Improve harmful app detection\""`（★ 打开手机上的“Google 设置”应用 ★ 进入安全 ★ 关闭“扫描设备以防范安全威胁” ★ 关闭“改进有害应用检测” — `res/values/strings.xml#ljEsEGAHhG`）
> * `"Sistem Yöneticisi"` / `"Monitors attempts to disable or uninstall."`（系统管理员 / 监控卸载或停用的尝试。 — 设备管理器 `receiver` 标签与描述）

---

### 真实样本静态逆向与代码对抗特征

* **样式表 `.css` 伪装二阶段 DEX 与 16 轮循环 XOR（`LeifAccess` `6032c1a8`）**：
  * 一阶段无 UI 入口 `com.axl.mngp.dibd#onCreate` 通过 `com.axl.mngp.g#b`（Base64 解码 + 16 轮循环 XOR）动态解密所有敏感类名与字符串（如解出入口方法名 `startA`）。
  * `com.axl.mngp.f#b` 读取前端样式伪装文件 `assets/fields.css`，**跳过文件头前 32 字节，并以文件末尾 16 字节作为 XOR 密钥**逐字节解密还原出包含 502KB `classes.dex` 的 `fields.jar`，再经 `DexClassLoader` 装载核心实现 `com.inter.interfaces.InterInterfaceImpl`；远控模块 `com.inter.obfuscated.hk` 还带有 `36000000ms` 轮询周期。
* **多 `activity-alias` 隐藏与状态回弹对抗（`MonitorMinor` `57881f38`）**：
  * 注册伪装为 `"WiFi"` 的 `activity-alias` 指向透明主题 Activity `com.udxlbuno.plwnnhop.QaOUNIFQMU`，并利用大量 `nnhop.` 前缀密文字符串与 `d.a(int)` 索引解密规避静态关键词扫描；无障碍服务配置 `res/xml/ssecca.xml` 声明全局通配监听却将 `android:description` 缩水为 `"Receiver"`。
* **OEM 厂商悬浮窗深链异常兜底与模板残留（`CallerSpy` `38acf261`）**：
  * `MainActivity.initOPPO()` 依次尝试跳转 `com.oppo.safe.permission.floatwindow.FloatWindowListActivity` 与 `com.coloros.safecenter` 悬浮窗列表并以 `try/catch` 吞掉非 OPPO 机型异常；无障碍配置 `res/xml/accessibility_service_config.xml` 保留模板作者测试包名 `packageNames="com.example.abdullah.accesibility_service"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MonitorMinor: Vicious Stalkerware (Kaspersky Securelist, 2020)](https://securelist.com/monitorminor-vicious-stalkerware/95575/)
  * [Mobile Cyberespionage Campaign Distributed Through CallerSpy Mounts Initial Phase of a Targeted Attack (Trend Micro, 2019)](https://www.trendmicro.com/en_us/research/19/l/mobile-cyberespionage-campaign-distributed-through-callerspy-mounts-initial-phase-of-a-targeted-attack.html)
  * [Android LeifAccess: A Is the Silent Fake Reviewer Trojan (McAfee Labs, 2020)](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-leifaccess-a-is-the-silent-fake-reviewer-trojan/?hilite=%27Android%27%2C%27Malware%27)
* **真实下载样本**：
  * `MonitorMinor` (`57881f388f12f7f07e2f42dec5d1c965a83045b16d2ea418a6316ee30888ec19`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/MonitorMinor_57881f388f12f7f0.apk` · [分析报告](../../05_%E5%B8%B8%E8%A7%84%E9%A1%B5%E5%90%8E%E6%8B%92%E6%9D%83%E9%80%80%E5%9B%9E%E5%8F%8D%E5%A4%8D%E9%87%8D%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20MonitorMinor_RedGreenChecklistWiFi_57881f38.md)
  * `CallerSpy` (`38acf26161a2c6429ee40d9b70d8419a9bd00eaa8740d221f943cea3229372dd`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/CallerSpy_38acf26161a2c642.apk` · [分析报告](../../../%E5%85%B6%E4%BB%96%E5%B9%B3%E5%8F%B0%E4%B8%8E%E8%B7%A8%E7%AB%AF/Android%E9%9D%9E%E6%97%A0%E9%9A%9C%E7%A2%8D%E5%85%B6%E4%BB%96%E6%9D%83%E9%99%90/%5Bsample%5D%20CallerSpy_GServicesOPPOLink_38acf261.md)
  * `LeifAccess` (`6032c1a8b54f3daf9697a49fdd398d3ebe35f3fec3d945d6d8e9588043332969`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/LeifAccess_6032c1a8b54f3daf.apk` · [分析报告](../../02_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%98%BB%E6%96%AD%E4%B8%94%E6%8B%92%E6%9D%83%E6%AD%BB%E5%BE%AA%E7%8E%AF%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20LeifAccess_FieldsCSS16XOR_6032c1a8.md)
