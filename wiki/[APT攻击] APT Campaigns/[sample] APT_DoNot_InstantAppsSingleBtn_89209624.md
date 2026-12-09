# [sample] 南亚 DoNot（APT-C-35）冒用 Google Play Services Instant Apps 单按钮强弹窗诱开跨应用键录无障碍实样（89209624）

* **攻击类型**：APT 定向间谍攻击 · Android 系统组件冒充（`Google Play Services Instant Apps`）、冷启动不可取消单按钮强弹窗诱导及跨应用键盘记录
* **活跃时间与地区**：2018 年 · 南亚地区（DoNot Team / APT-C-35 面向南亚政军目标的连续样本谱系成员；由 360 威胁情报中心在《Analysis of DoNot Android Sample》中披露）
* **涉事软件与样本**：
  * **伪装应用名 / 桌面显示名 / 无障碍服务展示名**：`Google Play Services Instant Apps`
  * **包名与组件**：`com.system.android.gservicechat`（冷启动入口 `com.system.android.gservicechat.MainActivity`、后台服务 `ten`、无障碍服务 `com.system.android.gservicechat.nine.ninere`；`targetSdkVersion: 22`，体积 `1,418,168` 字节）
  * **签名证书**：`Common Name: Android Debug, Organization: Android, Country: US`（调试证书签名，`debuggable`）
  * **恶意家族**：`DoNot Team`（`APT-C-35`）
  * **高危权限（共 22 项）**：含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **APK SHA-256**：`89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc`
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_89209624cd354749.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统组件冒充打包与外部投递

* **行为序列与强迫交互**：
  1. 攻击者以 `Google Play Services Instant Apps` 作为桌面显示名、无障碍服务标签和系统说明，封装成包名为 `com.system.android.gservicechat` 的 22 权限 APK，并以通用 `Android Debug` 调试证书签发。
  2. 样本通过鱼叉钓鱼或定向社交工程渠道分发至南亚目标设备并完成安装。
* **真实诱骗原话 / 界面文案**：原文与本地实样均未披露本阶段应用外投递话术。

#### 阶段 2：冷启动拉起后台服务与单按钮不可取消弹窗阻断

* **行为序列与强迫交互**：
  1. 受害者点击启动应用后，入口 `com.system.android.gservicechat.MainActivity`（无任何可见业务界面布局）在 `onCreate()` 中先启动后台服务 `ten`。
  2. 随后立即调用 `isAccessibilitySettingsOn(getApplicationContext())` 读取 `Settings.Secure` 中的 `accessibility_enabled` 与 `enabled_accessibility_services`，比对 `"com.system.android.gservicechat/com.system.android.gservicechat.nine.ninere"`。
  3. 检测到未授权时，代码直接通过 `AlertDialog.Builder` 构建对话框，调用 `builder1.setCancelable(false)` 屏蔽系统返回键与点击空白区域取消操作，并仅设置唯一正向按钮 `"Ok"`（无任何取消、跳过或降级使用入口）。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消 `AlertDialog` 强索权文案（`MainActivity.onCreate` 硬编码）】**
> * `"Please enable 'Accessibility' for 'Google Play Services Instant Apps' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（请为“Google Play Services Instant Apps”开启“无障碍”功能以使其正常工作。点击“Ok”前往无障碍设置。）

#### 阶段 3：一步直跳系统无障碍设置与列表项身份冒用

* **行为序列与强迫交互**：
  1. 受害者被迫点击唯一的 `"Ok"` 按钮后，`MainActivity$1.onClick` 直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳转至系统无障碍设置页。
  2. 应用未实现 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转（其 `targetSdkVersion=22` 不受 Android 13+ 受限设置拦截），亦无悬浮窗遮罩或高仿设置页；完全利用系统无障碍列表中该服务项的名称与说明均显示为 `Google Play Services Instant Apps`，诱导受害者手动打开服务开关。
  3. 若受害者未开启开关即返回，应用停留在没有任何业务控件的空白 `MainActivity`，并在下次冷启动时重复弹出同一索权框。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称与说明（`AndroidManifest.xml` / `res/xml/accessibility.xml`）】**
> * `"Google Play Services Instant Apps"`（桌面图标名、无障碍服务 `android:label` 与 `android:description` 三处完全同源）

#### 阶段 4：跨应用输入监听落盘与后台信息窃取

* **行为序列与强迫交互**：
  1. 无障碍服务 `com.system.android.gservicechat.nine.ninere` 获权启用后，在 `onServiceConnected()` 初始化 `MD5` 与 `ninelo` 列表，且主界面保持空白，不向用户提供任何与“Instant Apps”对应的可见功能。
  2. 当控制开关 `ten.fg.klog.wm` 为真时，`ninere.onAccessibilityEvent()` 监听全局所有应用的 `TYPE_WINDOW_STATE_CHANGED`（`32`）、`TYPE_VIEW_TEXT_CHANGED`（`16`）与 `TYPE_WINDOW_CONTENT_CHANGED`（`2048`）事件（`canRetrieveWindowContent=true`，未限定 `packageNames`），将目标应用包名与输入文本聚合，并由 `ninere$keyclass.run()` 线程持续追加写入本地 `files/keys.txt`（`Logcat` 标签 `Keyslogs`），同时配合短信、通讯录、通话记录与录音权限开展后台窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增用户可见文案（服务长期后台静默运行）。

---

### 真实样本静态逆向与代码对抗特征

* **完全明文无加固的标准化索权结构**：
  * APK 内含 1 个未加壳 `classes.dex`（`2,196,344` 字节），无加密载荷、无 `WebView` 或远端 HTML 引导页面，全部检测与弹窗逻辑明文实现。
  * 无自点确认或 `GLOBAL_ACTION_BACK`/`HOME` 防撤权逻辑，核心依赖系统品牌名复用与冷启动单按钮强弹窗完成授权转化。
* **三方身份复用配置**：
  * `res/values/strings.xml` 第 19 行将 `app_name` 定义为 `"Google Play Services Instant Apps"`，被桌面应用名称、无障碍 `service` 的 `android:label` 以及 `res/xml/accessibility.xml` 中的 `android:description` 统一引用，而包名为无关的 `com.system.android.gservicechat`。
  * 无障碍能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局通配监听。
* **核心代码锚点**：
  * `com.system.android.gservicechat.MainActivity#onCreate` & `#isAccessibilitySettingsOn`：启动 `ten` 服务并比对无障碍服务启用状态，未开启则弹出 `setCancelable(false)` 的单按钮 `AlertDialog`。
  * `com.system.android.gservicechat.MainActivity$1#onClick`：点击 `"Ok"` 后触发 `Settings.ACTION_ACCESSIBILITY_SETTINGS`。
  * `com.system.android.gservicechat.nine.ninere#onAccessibilityEvent` & `ninere$keyclass#run`：跨应用输入文本捕获与写入 `files/keys.txt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 威胁情报中心：Analysis of DoNot Android Sample](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)
* **真实下载样本**：
  * 样本 SHA-256：`89209624cd354749a520bff574eb1d1f73ef6f17727ccf530c6c3ab71e9408dc`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_89209624cd354749.apk`
  * 本地样本库与静态审计目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__89209624cd.apk`（关联静态审计：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__89209624cd/静态审计报告.md)）
