# [sample] Android Click 宗教工具「Qibla」100ms 箭头遮罩诱导与获权后全事件读屏扩张案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、100ms 延迟箭头遮罩指引、拒绝重跳循环与获权后全事件读屏扩权
* **活跃时间与地区**：2019 年（归档于 `MalRadar_2014_2021` 样本池） · 全球 · 实样体积 `16,234,102` 字节（未加壳，含 2 个 DEX 共 `18,116,840` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`Qibla` / `Floating Qibla Compass` / `com.qiblafinder.prayertime.hijricalendar`（`targetSdkVersion=28`）
  * **签名证书**：`Common Name: qiblacompass`
  * **恶意家族**：`Click-OverlayTrojan`（`Click`）
  * **核心组件与混淆保护**：主入口 `com.qiblacompass.MainActivity`、指南针开关页 `com.qiblacompass.ActivityQibla`、透明遮罩 `com.qiblacompass.ActivityOverlay`（`res/layout/activity_overlay.xml`）、无障碍服务 `com.qiblacompass.service.MyAccessibilityService`（`res/xml/accessibility_service_config.xml`）；包内包含 `com.ticlock` 混淆包与 `guardsquare.dexguard` 运行时保护（`AntiHooking` / `RootDetector` / `EncryptedWebViewClient`）
  * **Manifest 声明权限（实测清单声明 18 项权限，含衍生能力共 21 项）**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW` 等
  * **样本 SHA-256**：`1358c8a718d293b241c16d4367f85f30a8eb9ca988952968604da075a4bd1409`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Click-OverlayTrojan_1358c8a718d293b2.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以宗教礼拜工具「Qibla」伪装入口并请求定位权限

* **行为序列与强迫交互**：
  1. 样本以穆斯林朝拜方向指南针及礼拜时间工具 `Qibla`（包名 `com.qiblafinder.prayertime.hijricalendar`）作为诱饵外壳，在真机首次启动时先请求系统定位权限（`"Allow Qibla to access this device's location?"`），用户放行后进入绿色主选城市页面（`"Please, choose the method of detection of your city"`，提供 `AUTOMATIC` 与 `MANUAL` 按钮）。
  2. 当持久化标志 `IS_SERVICE` 已被置为 `true` 且 `MyAccessibilityService.isAccessibilitySettingsOn(this)` 返回 `false` 时，样本不展示任何前置说明弹窗或 HTML 教学页，而是在 `com.qiblacompass.MainActivity#onResume()` 中直接跳转到系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【真机实采系统权限与主功能引导文案】**
> * `"Allow Qibla to access this device's location?"`（“允许 Qibla 访问此设备的位置信息吗？”）
> * `"Please, choose the method of detection of your city"`（“请选择您的城市检测方式”）

![阶段 1 实景（本机实拍）：8 帧真机 UTG 实采流转——首帧为“Allow Qibla to access this device's location?”系统定位授权窗，第 2 至 8 帧停留于绿色“Please, choose the method of detection of your city”城市检测页（含 AUTOMATIC / MANUAL 按钮及“No Internet Connection”提示），离线静态探针命中 SplashActivity、PackageInstallReceiver 与 BatteryOkayReceiver](../../../../assets/samples/android/1358c8a718d2_utg_storyboard.png)

#### 阶段 2：借「Floating Qibla Compass」开关触发设置页跳转并 100ms 叠压箭头遮罩

* **行为序列与强迫交互**：
  1. 在功能入口页 `com.qiblacompass.ActivityQibla` 中，用户打开“悬浮指南针”`Switch` 开关时，`ActivityQibla$1#onCheckedChanged()` 立即将持久化标记 `IS_SERVICE=true`、`IS_WIDGET=true` 写入本地，无任何二次说明确认对话框；若无障碍未开启，随即以 `requestCode=10` 调用 `startActivityForResult` 跳转至 `Settings.ACTION_ACCESSIBILITY_SETTINGS`。
  2. 无论是 `MainActivity#onResume()` 的冷启动直跳还是 `ActivityQibla$1#onCheckedChanged()` 的开关跳转，代码均在跳转瞬间紧接着调用 `Handler.postDelayed(..., 100L)`，于 **100 毫秒**后由 `MainActivity$5#run()` 或 `ActivityQibla$1$1#run()` 拉起 `@style/Transparent` 主题的透明遮罩 `com.qiblacompass.ActivityOverlay`，并传入 `TAG_OVERLAY=isAccessibilitySettingsOn()`。
  3. `ActivityOverlay` 布局 `res/layout/activity_overlay.xml` 以 `#703e3e3e` 全屏半透明背景压在系统无障碍设置页上方，叠加 `drawable/click_here_on` / `click_here_off` 箭头指示图与以换行符拆分的 `"Floating Qibla Compass \nOff"` / `"Floating Qibla Compass \nOn"` 提示文本，直指系统列表开关位置诱使点击（点击遮罩任意位置则调用 `finish()` 关闭）。
* **真实诱骗原话 / 界面文案**：

> **【设置页上方 100ms 箭头遮罩文本（`res/values/strings.xml` `overlay_off` / `overlay_on`）】**
> * `"Floating Qibla Compass \nOff"`（“悬浮 Qibla 指南针 \n关”）
> * `"Floating Qibla Compass \nOn"`（“悬浮 Qibla 指南针 \n开”）

#### 阶段 3：系统列表「隐私政策」背书诱导与拒权返回死循环重跳

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表中，该服务条目显示为 `"Floating Qibla Compass"`，其 `android:description` 引用 `accessibility_service_description`，以“启用悬浮指南针功能”“为全体用户提供服务”及“已阅读并同意服务条款和隐私政策”作合规背书。
  2. 若受害者未开启无障碍即按返回键回到应用，`ActivityQibla#onActivityResult(requestCode=10)` 重新调用 `isAccessibilitySettingsOn()` 并将 `Switch` 弹回未选中状态；但由于 `IS_SERVICE` 持久化标记仍保持为 `true`，且应用未提供降级为手动指南针的替代路径，`MainActivity#onResume()` 每次回到前台都会再次自动跳转系统无障碍设置并压入遮罩，形成持续施压的拒绝重跳循环（仅当用户彻底退出应用才停止）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表条目及详情说明（`res/values/strings.xml` `accessibility_service_label` / `accessibility_service_description`）】**
> * `"Floating Qibla Compass"`
> * `"Enable Accessibility to allow Qibla floating compass feature. The Accessibility feature allows Qibla to provide its services to all users. By enabling Accessbility, you Acknowledge that you have read and agree to our Terms of service and Privacy Policy."`（“开启无障碍以使用 Qibla 悬浮指南针功能。该无障碍功能让 Qibla 向所有用户提供服务。开启无障碍即表示你确认已阅读并同意我们的服务条款与隐私政策。”）

#### 阶段 4：获权后动态扩张为全事件窗口读屏并继发索取悬浮窗权限

* **行为序列与强迫交互**：
  1. 受害者一旦开启 `Floating Qibla Compass` 无障碍服务，系统回调 `BaseAccessibility.onServiceConnected` → `com.qiblacompass.service.MyAccessibilityService#onConnectedService()`，立刻拉起 `MainActivity`，并在运行期将 `eventTypes` 改写为 `-1`（全事件监听）、`feedbackType=16`、`notificationTimeout=100`。
  2. 配合静态声明的 `canRetrieveWindowContent="true"` 与全局通配范围（未限定 `packageNames`），原本仅以“悬浮指南针”名义索权的无障碍服务在获权后扩张为对全机应用窗口内容的全局读取与包名/文本记录；随后 `MainActivity#onResume()` 进一步转向请求 `MANAGE_OVERLAY_PERMISSION`（`package:` 形式）完成“无障碍 → 显示在其他应用上层”两级权限收割，实际自动化与点击注入逻辑由 `com.ticlock` 混淆包与 `guardsquare.dexguard` 运行时承载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双入口跳转 + 100ms 延迟透明遮罩代码锚点**：
  * `com.qiblacompass.MainActivity#onResume`：检测 `IS_SERVICE` 为真且无障碍未开启时直跳 `android.settings.ACCESSIBILITY_SETTINGS`，并立即 `postDelayed(MainActivity$5, 100L)` 启动 `ActivityOverlay`。
  * `com.qiblacompass.ActivityQibla$1#onCheckedChanged`：写入 `IS_SERVICE=true`、`IS_WIDGET=true`，若未获权则 `startActivityForResult(..., 10)` 跳转系统设置并 `postDelayed(ActivityQibla$1$1, 100L)` 叠压遮罩。
  * `com.qiblacompass.ActivityOverlay#onCreate`：基于 `@style/Transparent` 与 `res/layout/activity_overlay.xml` 渲染 `#703e3e3e` 半透明底、`click_here_on`/`click_here_off` 箭头图与换行文本 `overlay_off`/`overlay_on`。
* **获权后动态扩权与强混淆保护**：
  * `com.qiblacompass.service.MyAccessibilityService#onConnectedService`：将 `AccessibilityServiceInfo.eventTypes` 动态置为 `-1`、`feedbackType=16`、`notificationTimeout=100`，结合 `res/xml/accessibility_service_config.xml` 中 `canRetrieveWindowContent="true"` 读取全窗口内容。
  * 混淆运行时：内置 `com.ticlock` 混淆模块与 `guardsquare.dexguard`（包含 `AntiHooking`、`RootDetector`、`EncryptedWebViewClient`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalRadar_2014_2021` 样本池在野实样静态逆向与真机 UTG 实采分析）
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`1358c8a718d293b241c16d4367f85f30a8eb9ca988952968604da075a4bd1409`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Click-OverlayTrojan_1358c8a718d293b2.apk`
