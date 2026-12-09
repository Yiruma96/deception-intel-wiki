# [sample] 俄罗斯 STC APT Monokle 木马化 Telegram UzbekChat（Manifest 零声明与 Xposed 钩子自授权全键盘记录实样）

* **攻击类型**：APT 移动间谍软件 · 地区化社交客户端重打包木马化、`AndroidManifest.xml` 零无障碍服务声明下利用 Xposed 钩子篡改系统设置返回值实现静默键盘记录
* **活跃时间与地区**：2019 年 Lookout 公开披露并收录于 MalRadar 样本集 · 归因关联俄罗斯特种技术中心（STC），通过乌兹别克语社交外壳 `UzbekChat` 定向渗透中亚及特定语种目标 · 具体发案数、受害人数与感染规模原始记录未披露
* **涉事软件与样本**：伪装客户端 `UzbekChat`（包名 `com.wUzbekChat1`，重打包自 `org.telegram.messenger` 客户端，入口 `org.telegram.ui.LaunchActivity` / `org.telegram.messenger.ApplicationLoader_`，`2019`，`targetSdk 23`，APK 体积 `24,454,974` 字节，含 `3` 个未加壳 DEX 共 `18,137,236` 字节） · 恶意内部模块包名 `com.system.security_update`（包含 `269` 个明文类，含 `keylogger`、`HideApp`、`root`、`location`、`connect` 等子包）与 `com.smartagents.system_service` · 伪装三方分析服务标签 `AnalyticsQ`（`com.cuebiq.cuebiqsdk.model.Collector`） · 占位自签证书：`Email Address: en@en.en, Common Name: en, Organizational Unit: en, Organization: en, Locality: en, State/Province: en, Country: en` · 恶意家族 `Monokle`（`Monokle-STC-APT`） · Manifest 声明 `35` 项权限（全包权限与组件归档计 `49` 项），高危权限含 `PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`PROCESS_OUTGOING_CALLS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 等（未声明 `BIND_ACCESSIBILITY_SERVICE`） · SHA-256：`6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_6eae6ac151c5366b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：重打包 Telegram 地区化客户端投递与冷启动入口分离

* **行为序列与强迫交互**：
  1. 攻击者基于官方 Telegram 客户端（`org.telegram.messenger`）进行重打包并命名为 `UzbekChat`（包名 `com.wUzbekChat1`），使用全 `en` 占位信息签发自签证书（`en@en.en`），面向乌兹别克语社交用户分发。
  2. 用户点击桌面图标启动 `org.telegram.ui.LaunchActivity` 后，应用会引导进入恶意模块界面 `com.system.security_update.MainActivity`。该界面采用的 `activity_main` 布局仅包含两个可点击按钮（第三个按钮通过 `setVisibility(8)` 隐藏），全程没有任何无障碍权限说明文案或引导控件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动一次性批量索取运行时高危权限与拉起导出后台服务

* **行为序列与强迫交互**：
  1. 在 `MainActivity.onCreate()` 中，当检测到 `Build.VERSION.SDK_INT >= 23` 且设备处于非 Root 状态时，应用直接调用 `RequestUserPermissions()`（`requestCode=101`），触发系统原生运行时权限弹窗。
  2. 样本未提供任何自定义前置解释弹窗，而是通过系统弹窗一次性批量索要 16 项高危权限（涵盖短信收发与读取、日历、相机、联系人、精确定位、录音、外部存储读写、通话状态、通话记录读写、账号列表与免打扰策略等，但不含无障碍权限）。
  3. 当用户点击 `MainActivity` 按钮触发 `MainActivity$1.onClick()` 时，应用静默调用 `startService(new Intent(this, BackgroundService.class))` 启动导出服务 `com.system.security_update.BackgroundService`（受 `com.system.security_update.permission.SERVICE` 保护），承载后续远控与窃密信道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Manifest 零无障碍注册与 Xposed 钩子篡改系统返回值自授权

* **行为序列与强迫交互**：
  1. 与常规诱导开启无障碍的木马不同，该样本在 `AndroidManifest.xml` 中完全不声明任何 `BIND_ACCESSIBILITY_SERVICE` 服务，也不包含 `ACCESSIBILITY_SETTINGS` 或 `ACTION_APPLICATION_DETAILS_SETTINGS` 跳转代码、弹窗或遮罩。因此系统「无障碍 > 已安装服务」列表中彻底找不到 `UzbekChat` 或 `com.system.security_update` 条目。
  2. 在已 Root 且部署 Xposed 框架的受害设备上，`XposedEntryPoint` 加载后调用 `KeyLogger.hookAccessibility0()` 注册钩子（`XposedHelpers.findAndHookMethod(accessibilityManager, "onAccessibilityEvent", ...)`），并由 `KeyLogger$10.afterHookedMethod()` 与 `KeyLogger$11.afterHookedMethod()` 拦截系统对 `Settings` 及 `readComponentNamesFromSettingLocked` 的读取。
  3. 当匹配到系统正在读取键名 `enabled_accessibility_services` 时，钩子直接将 `ComponentName.unflattenFromString("com.system.security_update")` 写入 `param.args[2]` 替换系统返回值，在用户从未进入设置页、未勾选任何开关的情况下，静默自授权启动 `com.system.security_update.xposed.keylogger.AccessService`。
* **真实诱骗原话 / 界面文案**：本阶段通过 Xposed 钩子在系统数据层伪造授权状态，未面向用户呈现任何界面或话术（`enabled_accessibility_services` 与 `readComponentNamesFromSettingLocked` 仅用于内部钩子匹配与 `XposedLog` 调试日志）。

#### 阶段 4：全设备击键窃听、广播外发与界面隐藏防排查

* **行为序列与强迫交互**：
  1. 自授权生效后，`com.system.security_update.xposed.keylogger.AccessService` 通过 `onServiceConnected()` 与 `onAccessibilityEvent()` 持续工作，实时追踪前台应用包名 `sForegroundPackage`，并将任意聊天、浏览器或金融应用中的 `TYPE_VIEW_TEXT_CHANGED` 输入文本与窗口状态变化按包名归类缓存在 `sAppToAccessBuffer` 与 `sAppToOntextchangeBuffer` 中。
  2. 采集到的击键与窗口内容通过自定义内部广播 `com.system.security_update.xposed.ontextchanged`（常量 `ONTEXTCHANGED_BROADCAST_FILTER`）及后台通道外传。
  3. 由于服务未在 Manifest 注册且系统设置返回值被钩子替换，用户无法在系统无障碍设置页发现并关闭该服务；同时恶意模块还包含 `com.system.security_update.xposed.HideApp.ActivityHider` 与 `LockScreenCtrl` 用于界面隐藏和锁屏控制，并配套开机自启、屏幕状态、去电及 SIM 卡变更广播接收器维持持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **样本物理指纹与明文取证（实样 `6eae6ac1...apk`）**：
  * APK 全长 `24,454,974` 字节，内含 `3` 个未加壳明文 DEX（合计 `18,137,236` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 `35` 项权限（归档统计共 `49` 项）。
  * 恶意核心位于 `com.system.security_update.xposed.keylogger` 等子包，共 `269` 个明文类；三方定位组件 `com.cuebiq.cuebiqsdk.model.Collector` 声明标签 `AnalyticsQ`。
* **Xposed 钩子免注册劫持无障碍关键锚点**：

```text
Entry & Hooking:
  com.system.security_update.xposed.keylogger.KeyLogger.hookAccessibility0
    -> XposedHelpers.findAndHookMethod(accessibilityManager, "onAccessibilityEvent", ...)

Settings Forgery:
  com.system.security_update.xposed.keylogger.KeyLogger$10.afterHookedMethod
  com.system.security_update.xposed.keylogger.KeyLogger$11.afterHookedMethod
    -> if setting.contentEquals("enabled_accessibility_services"):
         write ComponentName.unflattenFromString("com.system.security_update") into param.args[2]
    -> hooks readComponentNamesFromSettingLocked

Keylogger & Exfiltration:
  com.system.security_update.xposed.keylogger.AccessService
    -> buffers: sAppToAccessBuffer, sAppToOntextchangeBuffer, sForegroundPackage
    -> helpers: getEventText, getCurrentStack, getForegroundPackage
    -> broadcast: ONTEXTCHANGED_BROADCAST_FILTER = "com.system.security_update.xposed.ontextchanged"

Anti-Inspection & Persistence:
  com.system.security_update.xposed.HideApp.ActivityHider
  com.system.security_update.xposed.LockScreenCtrl
  com.system.security_update.MainActivity.RequestUserPermissions (requestCode=101)
  com.system.security_update.MainActivity$1.onClick -> startService(BackgroundService.class)
```

* **静态对抗特征**：
  * **Manifest 零注册隐身策略**：彻底放弃 `<service>` 中的 `BIND_ACCESSIBILITY_SERVICE` 声明与设置跳转 Intent，规避常规基于 Manifest 权限扫描和界面流转文本检测的端侧防御。
  * **系统更新命名伪装与界面隐藏**：内部模块采用 `com.system.security_update`、`com.smartagents.system_service` 仿冒系统组件命名，并结合 `ActivityHider` 与 `LockScreenCtrl` 压制用户排查与卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Lookout Threat Report: Lookout Discovers Monokle (PDF)](https://www.lookout.com/documents/threat-reports/lookout-discovers-monokle-threat-report.pdf)
  * 关联父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] Monokle俄罗斯STC定向安卓间谍框架：Root静默写入与Xposed钩子免注册劫持无障碍.md`
* **真实下载样本**：
  * 所属数据集：`MalRadar_2014_2021` · 完整 SHA-256：`6eae6ac151c5366b3d001382775192e98a4ed118050d8435b00cd35f01ad4b22`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Monokle-STC-APT_6eae6ac151c5366b.apk`
  * 本地原始样本库路径：[Monokle__6eae6ac151.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Monokle__6eae6ac151.apk)
