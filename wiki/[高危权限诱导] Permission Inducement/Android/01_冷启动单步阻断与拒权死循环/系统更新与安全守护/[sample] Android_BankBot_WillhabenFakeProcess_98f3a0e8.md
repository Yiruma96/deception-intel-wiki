# [sample] Android BankBot 冒充奥地利分类广告平台 Willhaben 伪造 Google Play 服务崩溃框与进程名窃密实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 仿冒当地分类广告平台、Manifest 组件进程名伪造（`com.googleplay`）、假“Google Play Services 已停止”不可取消恐吓弹窗诱授无障碍与设备管理员权限及 WebView 覆盖窃密
* **活跃时间与地区**：2019 年捕获归档（360 威胁情报中心披露针对奥地利分类广告平台的钓鱼木马活动；`MalRadar_2014_2021` 样本池）；原文未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用 `Willhaben`（奥地利最大分类广告/二手交易平台品牌；无障碍服务列表伪装名 `Google Services`；设备管理员标签伪装为 `Play Market`；`targetSdk=19`）；包名 `com.resterent`（组件 `AdRequestDialog` 伪造进程名 `android:process="com.googleplay.activities.AdminRequestDialog"`）；恶意家族 `BankBot`；签名证书 `Common Name: jkljfds fsd`；真机实采内置钓鱼 URL `http://www-willhaben.com/willhaben/login_web.php?id=ca51e8139ee2b95b783`；AndroidManifest 声明 27 项权限（核心运行态声明含 19 项关键能力：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`CALL_PHONE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`；无障碍服务类 `com.resterent.srs.GPSzs`；JNI 库 `libobladaet-jni.so`）；SHA-256 `98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_98f3a0e89f6d73dd.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Willhaben 安装与假登录 WebView 启动试探

* **行为序列与强迫交互**：
  1. 样本冒充奥地利分类广告平台 `Willhaben`（`app_name`）诱导安装。
  2. 真机 UTG 实测启动后先进入系统权限复核页申请 `Phone` 与 `SMS` 权限，随后跳转 `ZbActivity` 尝试加载内置仿冒登录页面 `http://www-willhaben.com/willhaben/login_web.php?id=ca51e8139ee2b95b783`（离线断网环境下显示 `Webpage not available` / `net::ERR_INTERNET_DISCONNECTED`），并进一步过渡至 `BomposeSActivity` 与推送接收组件推进后续流程。
* **真实诱骗原话 / 界面文案**：

> **【权限复核与内置 WebView 钓鱼地址】**
> * 权限复核页提示：`"Choose what to allow Willhaben to access: Phone, SMS"`（中文直译：选择允许 Willhaben 访问的权限：电话、短信）
> * 内置钓鱼 URL：`http://www-willhaben.com/willhaben/login_web.php?id=ca51e8139ee2b95b783`

![阶段 1 实景（本样本实拍 UTG 序列）：应用以 Willhaben 名义申请电话与短信权限后，ZbActivity 尝试加载仿冒登录页面（断网环境下提示 Webpage not available）并切换推进至 BomposeSActivity](../../../../assets/samples/android/98f3a0e89f6d_utg_storyboard.png)

#### 阶段 2：假“Google Play Services 已停止”恐吓弹窗与返回键失效重拉

* **行为序列与强迫交互**：
  1. 引导页 `com.resterent.ds.StartDialog`（在 `onCreate` 中调用 `ScrTls.scrOn` 后执行 `showDialog()`）弹出原生故障警告框：以 `"Attention"` 为标题，将 `start_dialog_description` 与 `accessibilityservice_label` 拼接为正文，声称 `Google Play Services` 已停止运行，要求用户在菜单中手动启用 `Google Services`。
  2. 该对话框设置了 `setCancelable(false)` 与 `setCanceledOnTouchOutside(false)`，且 `StartDialog.onBackPressed()` 为空实现直接吞掉返回键，全弹窗仅提供一个 `"OK"` 按钮，无任何取消、跳过或降级选项。
  3. 用户点击 `"OK"` 后，`StartDialog$1.onClick` 直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表（其中服务名显示为无任何用途说明的 `Google Services`）。
  4. 若用户未启用即从设置页返回，后台服务 `com.resterent.srs.StDlgSrs`（`onStartCommand` -> `mainTask` 启动 `StDlgSrs$1` 线程调用 `IntTls.startDialogAccess`）以 `FLAG_ACTIVITY_NEW_TASK` 再次拉起 `StartDialog` 抢占前台，构成拒权后的周期性重拉闭环。
* **真实诱骗原话 / 界面文案**：

> **【假系统故障恐吓弹窗原文（`com.resterent.ds.StartDialog#showDialog`）】**
> * 标题：`"Attention"`（中文直译：注意）
> * 正文：`"Unfortunately Google Play Services has stopped. For the correct operation of the device select a line in the menu and self-enable: Google Services"`（中文直译：很遗憾 Google Play 服务已停止。为使设备正常运行，请在菜单中选择一行并自行启用：Google Services）
> * 唯一按钮：`"OK"`（中文直译：确定）
>
> **【系统无障碍列表伪装服务名（`AndroidManifest.xml` / `res/values/strings.xml`）】**
> * `"Google Services"`（未声明 `android:description`，设置页无任何用途描述）

#### 阶段 3：伪造 Google 进程名诱导激活设备管理员防卸载

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Google Services`，`com.resterent.srs.GPSzs.onServiceConnected()` 立即注册全量监听（`typeAllMask`、`feedbackAllMask`、`flagReportViewIds`、`canRetrieveWindowContent="true"`）。
  2. `GPSzs.handleAccessibilityEvent()` 在检测到尚未拥有设备管理员权限（`!hasAd()`）时，通过 `adReq()` -> `IntTls.startOdminRequest()` 拉起 `com.resterent.ui.AdRequestDialog`——该组件在 Manifest 中刻意将独立进程名伪造为 `com.googleplay.activities.AdminRequestDialog`，并以 `Play Market` 为设备管理员接收器标签诱导点击激活，加固持久化防卸载能力。
  3. 随后弹出 `com.resterent.ds.AcsOfDialog` 提示服务已启用，用户点击 `"OK"` 后触发 `IntTls.minimizeApp` 将应用最小化隐藏。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员与收尾弹窗原文（`AdRequestDialog` / `AcsOfDialog` / `strings.xml`）】**
> * 设备管理员诱导说明：`"Click on Activate button to secure your application."`（中文直译：点击“激活”按钮以保护您的应用。）
> * 设备管理员显示标签：`"Play Market"`（中文直译：Play 商店）
> * 获权后收尾弹窗：`"Willhaben / Google Service was successfully enabled"`（中文直译：Willhaben / Google 服务已成功启用）

#### 阶段 4：短信拦截与网银 WebView 覆盖层窃密

* **行为序列与强迫交互**：
  1. 在无障碍全量事件监听、设备管理员防卸载及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`MediaProjection` 等高危权限配合下，木马持续追踪目标网银与金融应用启动时机。
  2. 检测到目标金融应用切入前台后，立即压栈高仿 WebView 登录页与银行卡信息核验页窃取账密与卡密，并结合短信权限截获 OTP 动态验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层话术。

![阶段 4 实景（同行为序列真机实拍参照）：侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与 JNI 原生库职责**：经本地二进制取证校验，该 APK 未检测到商用加壳器，含 1 个明文 `classes.dex`（`1,524,672` 字节），引导弹窗文案、跳转 Intent 与无障碍配置均明文静态可见；伴生动态库 `libobladaet-jni.so` 仅负责 `hasEnabledGp`、`setEnabledGp`、`getAddDevicePackageFromJNI` 等状态标记与包名读写。
* **Manifest 进程名与组件标识伪造**：
  * 桌面应用名 `Willhaben` 与无障碍服务标签 `Google Services`、设备管理员标签 `Play Market` 之间存在多重品牌错配。
  * `com.resterent.ui.AdRequestDialog` 在 `AndroidManifest.xml` 中显式配置 `android:process="com.googleplay.activities.AdminRequestDialog"` 伪造谷歌进程名；后台服务 `StDlgSrs` 声明 `intent-filter` action `com.googleplay.srs.StDlgSrs`。
  * 无障碍配置 `res/xml/service_conf.xml` 完全省略 `android:description`，且大量类名与方法名采用短缩写混淆（如 `GPSzs`、`AcsOfDialog`、`GScclaf`、`ScrTls`、`IntTls`）。
* **核心代码锚点**：
  * `com.resterent.ds.StartDialog#showDialog` / `#onBackPressed` / `StartDialog$1#onClick`：不可取消假崩溃弹窗、空实现吞掉返回键及直连 `android.settings.ACCESSIBILITY_SETTINGS`。
  * `com.resterent.srs.StDlgSrs#onStartCommand` / `#mainTask` 与 `com.resterent.tls.IntTls#startDialogAccess`：后台线程周期性重拉引导弹窗。
  * `com.resterent.srs.GPSzs#onServiceConnected` / `#handleAccessibilityEvent` / `#adReq` 与 `com.resterent.tls.IntTls#startoAdminAction`：无障碍全量扩容并联动拉起伪装进程的设备管理员激活页。
  * `com.resterent.ds.AcsOfDialog#showDialog` / `AcsOfDialog$1#onClick`：获权收尾提示后调用 `IntTls.minimizeApp` 隐身。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tracking Austrian Fishing Trojans (360 Netlab / TI Blog)](https://ti.360.net/blog/articles/tracking-austrian-fishing-trojans/)
* **真实下载样本**：
  * 完整 SHA-256：`98f3a0e89f6d73ddc51b090d27c221f91875d027e399e7dd90dac3d39a85154b`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BankBot_98f3a0e89f6d73dd.apk`（另一持久化实样路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/BankBot__98f3a0e89f.apk`）
