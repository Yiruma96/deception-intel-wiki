# [sample] 南亚 DoNot（APT-C-35）伪造印度 Haldiram 证书签发 Google Play Service 弹窗索权窃密木马实样（5e8f9569）

* **攻击类型**：APT 定向间谍攻击 · Android 系统品牌冒充（`Google Play Service`）、冷启动不可取消单按钮强弹窗诱导开启无障碍及自隐身
* **活跃时间与地区**：2018 年 · 南亚地区（DoNot Team / APT-C-35；签名证书携带印度知名零食厂商 `Haldiram's` / `Namkeen` 字段；由 360 威胁情报中心在《Analysis of DoNot Android Sample》中披露）
* **涉事软件与样本**：
  * **伪装应用名 / 桌面显示名 / 无障碍服务展示名**：`Google Play Service`（快捷方式卸载广播硬编码名称 `ServiceUpdate`）
  * **包名与组件**：`sops.system.android.gservicejm`（冷启动入口 `sops.system.android.gservicejm.MainActivity`、无障碍服务 `sops.system.android.gservicejm.nine.ninere`；`targetSdkVersion: 22`，体积 `1,201,902` 字节）
  * **伪造签名证书**：`Common Name: Haldiram, Organizational Unit: Namkeen, Organization: Haldiram's, Locality: no, State/Province: Spain, Country: null`
  * **恶意家族**：`DoNot Team`（`APT-C-35`）
  * **高危权限（共 22 项）**：含 `BIND_ACCESSIBILITY_SERVICE`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`SEND_SMS`、`WRITE_SETTINGS`
  * **APK SHA-256**：`5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84`
  * **样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_5e8f956911ea2980.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统组件打包与外部投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK（`sops.system.android.gservicejm`）的桌面名称、无障碍服务 `android:label` 与说明 `android:description` 三处统一冒充为 `Google Play Service`，并使用带有南亚运营痕迹的 `Haldiram / Namkeen` 主题自签证书签发。
  2. 样本通过鱼叉钓鱼或社会工程渠道投递并诱导安装至目标设备（与 Google 官方包名 `com.google.android.gms` 完全无关）。
* **真实诱骗原话 / 界面文案**：原文与本地实样均未披露本阶段应用外投递话术。

#### 阶段 2：冷启动故障/卸载掩护界面与不可取消单按钮强弹窗

* **行为序列与强迫交互**：
  1. 受害者打开应用后，冷启动入口 `sops.system.android.gservicejm.MainActivity`（声明为 `Theme.AppCompat.Dialog` 对话框样式）在 `onCreate` 中加载布局 `res/layout/activity_main.xml`，显示“当前设备不受支持”与“应用正在卸载中”的掩护文字和单个 `"Ok"` 按钮。
  2. 紧接着，`MainActivity.onCreate` 立即调用 `isAccessibilitySettingsOn(getApplicationContext())` 读取 `Settings.Secure.enabled_accessibility_services`，检查是否包含 `sops.system.android.gservicejm/sops.system.android.gservicejm.nine.ninere`。
  3. 检测到未开启时，程序在主界面上方直接弹出原生 `AlertDialog`（`builder1.create()`），并调用 `setCancelable(false)` 禁用返回键与点击弹窗外部关闭功能；弹窗内不设任何“取消”或“跳过”选项，仅保留唯一的 `"Ok"` 确认按钮。
* **真实诱骗原话 / 界面文案**：

> **【冷启动不可取消 `AlertDialog` 强索权文案（`MainActivity.onCreate` 硬编码）】**
> * `"Please enable 'Accessibility' for 'Google Play Service' to get this working. Tap on 'Ok' to go to Accessibility Settings."`（请为“Google Play Service”开启“无障碍”功能以使其正常工作。点击“Ok”前往无障碍设置。）
>
> **【主界面背景掩护文案（`res/layout/activity_main.xml`）】**
> * `"Your Device is not Supported as of now."`（您的设备目前不受支持。）
> * `"Application is now Uninstalling."`（应用正在卸载中。）

#### 阶段 3：一键直跳系统无障碍设置与列表冒充引导

* **行为序列与强迫交互**：
  1. 受害者无法通过返回键退出弹窗，被迫点击唯一的 `"Ok"` 按钮后，`MainActivity$2.onClick` 直接触发 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`，一步跳转至系统无障碍设置列表。
  2. 应用未使用 `SYSTEM_ALERT_WINDOW` 悬浮窗、半透明引导遮罩或高仿设置页，而是依托系统设置页面中将无障碍服务项 `sops.system.android.gservicejm.nine.ninere` 的名称与说明均伪装显示为 `Google Play Service`，诱导用户手动打开开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项名称与说明（`AndroidManifest.xml` / `res/xml/accessibility.xml`）】**
> * `"Google Play Service"`（列表服务名与授权说明均显示为该系统品牌名，引导用户误认为系统组件而授权）

#### 阶段 4：跨应用键录、窗口内容抓取与退出自隐身清痕

* **行为序列与强迫交互**：
  1. 获权后，无障碍服务 `sops.system.android.gservicejm.nine.ninere` 在 `onServiceConnected` 完成初始化，并在 `onAccessibilityEvent` 中按 `TYPE_VIEW_TEXT_CHANGED`（`16`）、`TYPE_WINDOW_STATE_CHANGED`（`32`）与 `TYPE_WINDOW_CONTENT_CHANGED`（`2048`）分派事件，记录跨应用输入的文本时间序列、启动 `ninere$keyclass` 线程并抓取窗口与 `WebView` 内容。
  2. 一旦用户从系统设置页返回或触发 `onBackPressed` / `onDestroy`，`MainActivity.removeShortcut()` 立即调用 `setComponentEnabledSetting(getComponentName(), 2, 1)` 禁用自身 Launcher 组件，同时发送 `com.android.launcher.action.UNINSTALL_SHORTCUT` 广播（`NAME="ServiceUpdate"`）移除桌面快捷方式，制造“已卸载/已消失”假象以逃避复查与撤权，配合短信、通话记录、通讯录与录音权限长期潜伏窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（离开引导页面后桌面图标即被静默抹除）。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文实现与数字谐音类名**：
  * 样本为标准未加壳 APK（1 个 `classes.dex`，`2,192,676` 字节），引导判定、弹窗文案、跳转 Intent 均以明文硬编码在 `DEX` 与本地 XML 中，无加密载荷与 `WebView`。
  * 内部包名与类名采用数字谐音命名混淆（如 `nine`、`ninere`、`ten`、`sixty`、`Nintythree`），但未采用同形字或伪造 `isAccessibilityTool`。
* **三方身份错配与无障碍配置**：
  * `res/values/strings.xml`（第 19 行）将 `app_name` 设为 `Google Play Service`，同时绑定桌面图标名、无障碍服务 `android:label` 与 `res/xml/accessibility.xml` 中的 `android:description`，掩盖真实包名 `sops.system.android.gservicejm`。
  * 无障碍能力位：`canRetrieveWindowContent=true`、`canPerformGestures=false`、`isAccessibilityTool=false`、全局无包名限定。
* **核心代码锚点**：
  * `sops.system.android.gservicejm.MainActivity#onCreate` 与 `#isAccessibilitySettingsOn`：冷启动检测 `Settings.Secure.enabled_accessibility_services` 并构建 `setCancelable(false)` 的单按钮 `AlertDialog`。
  * `sops.system.android.gservicejm.MainActivity$2#onClick`：执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))`。
  * `sops.system.android.gservicejm.MainActivity#removeShortcut`：在 `onBackPressed` / `onDestroy` 中自禁用 Launcher 组件并注销快捷方式。
  * `sops.system.android.gservicejm.nine.ninere#onAccessibilityEvent`：全局键盘记录与窗口/`WebView` 内容采集入口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [360 威胁情报中心：Analysis of DoNot Android Sample](https://ti.360.net/blog/articles/analysis-of-donot-andriod-sample/)
* **真实下载样本**：
  * 样本 SHA-256：`5e8f956911ea2980afc7d95afcedd19e7828ee861c5df8c857cf3a7141e81f84`
  * 样本总库归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/DoNot-APT-C-35_5e8f956911ea2980.apk`
  * 本地样本库与静态审计目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/donot__5e8f956911.apk`（关联静态审计：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/donot__5e8f956911/静态审计报告.md)）
