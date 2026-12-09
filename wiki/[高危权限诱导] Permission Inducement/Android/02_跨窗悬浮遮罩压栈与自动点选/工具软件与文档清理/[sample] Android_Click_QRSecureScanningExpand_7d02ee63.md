# [sample] Android Click 扫码木马「QR Scanner」以 URL 安全扫描开关按需诱开无障碍与 100ms 箭头遮罩案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、业务情境按需诱权、100ms 延迟透明箭头遮罩与运行期全事件窗口监听
* **活跃时间与地区**：2019 年（归档于 `MalRadar_2014_2021` 样本池） · 全球 · 实样体积 `8,267,743` 字节（未加壳，含 `classes.dex` 与 `classes2.dex` 共 2 个 DEX，1,022 个条目）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`QR Scanner` / `QR Scanner Secure Scanning` / `qrcode.scanner.qrmaker`（`targetSdkVersion=28`；包内 `about_` 字符串另自称 `About WiFiBarcode`，存在品牌错配）
  * **签名证书**：`Common Name: appsource, Organizational Unit: hub`
  * **恶意家族**：`Click-OverlayTrojan`（`Click`）
  * **核心组件与配置**：启动入口 `com.qrcode.ActivitySplash`、扫码页 `com.google.zxing.client.android.CaptureActivity`、透明遮罩 `com.qrcode.ActivityOverlay`（`res/layout/activity_overlay.xml`）、设置第二入口 `com.qrcode.ActivitySettings$SettingsFragment`、无障碍服务 `com.qrcode.service.MyAccessibilityService`（`res/xml/accessibility_service_config.xml`）
  * **Manifest 声明权限（共 29 项，核心高危权限）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CAMERA`、`READ_CONTACTS`、`WRITE_SETTINGS`、`INSTALL_PACKAGES`
  * **样本 SHA-256**：`7d02ee63a742a300d0fa2736aa512c12f578199333da17e2af0c7cd2d8174d54`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Click-OverlayTrojan_7d02ee63a742a300.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装开源 ZXing 条码扫描器冷启动静默潜伏

* **行为序列与强迫交互**：
  1. 样本以常见实用工具 `QR Scanner`（包名 `qrcode.scanner.qrmaker`）名义分发，集成开源 `ZXing` 扫码界面与本地帮助网页（`assets/html-*`，由 `HelpActivity` WebView 展示），应用冷启动由 `com.qrcode.ActivitySplash.onCreate()` 调用 `Open_Activity()` 进入 `com.qrcode.MainActivity` / `com.google.zxing.client.android.CaptureActivity`。
  2. 冷启动及常规条码扫描期间，应用完全不弹出任何无障碍引导弹窗，且 `CaptureActivity` 布局 `layout/capture` 中的「安全扫描」`Switch toggle` 默认处于隐藏状态，以正常工具外观规避静态预审与冷启动动态巡检。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面显示名称（`AndroidManifest.xml`）】**
> * `"QR Scanner"`

#### 阶段 2：识别 URL 二维码后按需显露「Secure Scanning」开关触发跳转

* **行为序列与强迫交互**：
  1. 当受害者使用该工具扫描包含网址的二维码时，`CaptureActivity#handleDecode()` 检测到解码结果为 `ParsedResultType.URI`，且调用 `MyAccessibilityService.isAccessibilitySettingsOn(this)` 确认无障碍服务尚未开启，随即将原本隐藏的 `toggle` 开关设为可见（`setVisibility(0)`），在扫码结果页推出 `"Secure Scanning"` 开关。
  2. 受害者一旦拨动该开关，`CaptureActivity$4#onCheckedChanged()` 检查 `toggle.isChecked()` 为 `true` 后，直接执行 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1)` 跳转至系统无障碍设置页。
  3. 此外，样本还在 `com.qrcode.ActivitySettings$SettingsFragment` 中埋设第二入口 `pref_access` `SwitchPreference`（显示 `"Enable Secure Scanning"` / `"Disable Secure Scanning"`），其 `onPreferenceChange()` 无论用户勾选或取消均返回 `false` 并调用 `call_act()` 触发同样的跳转与遮罩流程。
* **真实诱骗原话 / 界面文案**：

> **【扫码结果页与设置页功能开关文案（`res/values/strings.xml` `lbl_secure_scan` / `access_enable`）】**
> * `"Secure Scanning"`（“安全扫描”）
> * `"Enable Secure Scanning"`（“开启安全扫描”）

#### 阶段 3：跳转设置页 100ms 后叠压半透明「点这里」遮罩并屏蔽返回键

* **行为序列与强迫交互**：
  1. 在拉起系统无障碍设置页后，样本通过 `new Handler().postDelayed(new CaptureActivity$4$1(this), 100L)` 仅延迟 **100 毫秒**，即启动透明主题全屏 Activity `com.qrcode.ActivityOverlay` 压栈覆盖在系统无障碍设置页之上。
  2. `ActivityOverlay` 加载 `res/layout/activity_overlay.xml`，在全屏半透明灰黑底色（`#703e3e3e`）上渲染指向系统开关位置的箭头图片 `img_enable`（`drawable/click_here_on` / `click_here_off`），配合使用换行符排布的文本 `"QR Scanner Secure Scanning \nOff"` / `"QR Scanner Secure Scanning \nOn"`，诱导用户在遮罩箭头指示处点击确认开启系统开关。
  3. 该遮罩重写了 `onBackPressed()` 为空实现，使受害者按系统返回键无法退出遮罩，只能点击遮罩或箭头区域后触发 `ActivityOverlay$1#onClick()` 调用 `finish()` 关闭。
  4. 系统无障碍列表内对应条目名称为 `"QR Scanner Secure Scanning"`，并在 `android:description` 中以“告警可疑网站以保护设备安全”及“同意服务条款与隐私政策”作为开启理由；若用户未授权即从系统设置返回，`CaptureActivity#onActivityResult(1)` 仅执行 `toggle.setChecked(false)` 复位开关（无定时死循环强拉），但用户再次拨动开关即重复上述流程。
* **真实诱骗原话 / 界面文案**：

> **【系统设置页上方 100ms 遮罩引导文本（`res/values/strings.xml` `overlay_off` / `overlay_on`）】**
> * `"QR Scanner Secure Scanning \nOff"`（“QR Scanner 安全扫描 \n已关闭”）
> * `"QR Scanner Secure Scanning \nOn"`（“QR Scanner 安全扫描 \n已开启”）
>
> **【系统无障碍服务列表名称与说明文案（`res/values/strings.xml` `accessibility_service_label` / `accessibility_service_description`）】**
> * `"QR Scanner Secure Scanning"`
> * `"Enable Accessibility to allow QR Scanner to secure your device by showing alerts on suspicious websites. The Accessibility feature allows QR Scanner to provide its services to all users. By enabling Accessbility, you Acknowledge that you have read and agree to our Terms of service and Privacy Policy."`（“启用无障碍功能，允许 QR Scanner 通过提示可疑网站来保护你的设备安全。该无障碍功能使 QR Scanner 能够向所有用户提供服务。启用无障碍即表示你确认已阅读并同意我们的服务条款与隐私政策。”）

![阶段 3 实景（同序列机制参照）：功能强绑无障碍诱导与系统设置流转参照画面——9 步真机 UTG 流转展示应用弹出“Attention”功能解锁诱导框，跳转 Accessibility 列表定位对应服务并弹出无障碍完全控制授权框，未获权返回后重弹诱导框](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

#### 阶段 4：获权后开启全事件无障碍监听与全应用窗口内容采集

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `QR Scanner Secure Scanning` 无障碍服务，系统回调 `com.qrcode.service.MyAccessibilityService#onConnectedService()`，服务立即以 `NEW_TASK` 标志重新拉起 `com.qrcode.MainActivity`。
  2. 虽然对外宣称仅用于“提示可疑网站”，但静态 `res/xml/accessibility_service_config.xml` 配置为 `packageNames=""`、`canRetrieveWindowContent="true"`，且服务连接后在代码中将 `AccessibilityServiceInfo.eventTypes` 设为空范围通配的 `-1`（监听全部事件）、`notificationTimeout=100`，持续捕获设备上全部前台应用包名与窗口内容，并结合清单中的 `SYSTEM_ALERT_WINDOW`、`READ_CONTACTS`、`WRITE_SETTINGS` 与 `INSTALL_PACKAGES` 权限构成全设备监控与潜在恶意投递能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **按需触发与延迟遮罩核心代码锚点**：
  * `com.google.zxing.client.android.CaptureActivity#handleDecode`：仅当扫码结果为 `ParsedResultType.URI` 且无障碍未开启时将隐藏的 `toggle` 设为可见。
  * `com.google.zxing.client.android.CaptureActivity$4#onCheckedChanged` 与 `CaptureActivity$4$1#run`：先发起 `startActivityForResult(new Intent("android.settings.ACCESSIBILITY_SETTINGS"), 1)`，随后 `new Handler().postDelayed(..., 100L)` 延迟 100ms 启动 `com.qrcode.ActivityOverlay`。
  * `com.qrcode.ActivityOverlay#onCreate`：透明主题叠层，加载 `res/layout/activity_overlay.xml`（`#703e3e3e` 半透明背景、`click_here_on` / `click_here_off` 箭头图及换行文本 `tv_text`），且 `onBackPressed()` 为空实现阻止返回键关闭。
  * `com.qrcode.ActivitySettings$SettingsFragment$1#onPreferenceChange` -> `call_act()`：设置页第二入口，无论勾选或取消均返回 `false` 并重复上述“跳设置 + 100ms 叠层”流程。
* **无障碍全局监听配置与运行期扩权**：
  * `res/xml/accessibility_service_config.xml` 静态声明 `eventTypes=typeViewTextSelectionChanged|typeWindowContentChanged|typeWindowStateChanged`、`packageNames=""`、`canRetrieveWindowContent="true"`。
  * `com.qrcode.service.MyAccessibilityService#onConnectedService`：将 `AccessibilityServiceInfo.eventTypes` 进一步改写为 `-1`（全事件通配监听），并读取全部应用窗口内容。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalRadar_2014_2021` 样本池在野实样静态逆向分析）
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`7d02ee63a742a300d0fa2736aa512c12f578199333da17e2af0c7cd2d8174d54`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Click-OverlayTrojan_7d02ee63a742a300.apk`
