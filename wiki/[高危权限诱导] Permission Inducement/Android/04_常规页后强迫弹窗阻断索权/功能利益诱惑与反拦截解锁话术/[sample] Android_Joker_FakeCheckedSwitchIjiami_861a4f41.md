# [sample] Android Joker 爱加密加壳桌面启动器假开关遮罩诱导实样（2021 · 861a4f41）

* **攻击类型**：高危权限诱导 · 不可点击假已开启 Switch 遮罩引导、品牌混用隐私承诺与爱加密加壳无障碍木马（Joker 家族）
* **活跃时间与地区**：2021 年在野捕获（来源：`MalRadar_2014_2021`，关联华为官方应用市场发现 Joker 恶意软件报道）；面向英语等移动用户群体，具体感染量指标未在单包实样中披露
* **涉事软件与样本**：桌面显示名 `Smart Computer Style Launcher`（宣称 Windows 风格电脑桌面，无障碍描述中另自称 `iTouch`）；包名 `com.windowspl.launcherwith`（`targetSdk=29`，声明 `27` 项权限）；恶意家族 `Joker`；无障碍服务类 `com.windowspl.launcherwith.MyAccService`；隐藏备用桌面入口 `FakeLauncherActivity`（`enabled="false"`）；签名证书主题 `CN=windowspl, OU=windowspl, O=windowspl, L=windowspl, ST=windowspl, C=31`；高危权限含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`MediaProjection`、定位、通知监听、壁纸与蓝牙权限；SHA-256 `861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8`（体积 `10,248,357` 字节）；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_861a4f41d6680f60.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动桌面伪装与双 HOME 入口声明

* **行为序列与强迫交互**：
  1. 用户点击桌面图标 `Smart Computer Style Launcher` 启动 `com.windowspl.launcherwith.SplashScreen`（`MAIN/LAUNCHER` 入口），闪屏页 `activity_splash.xml` 仅呈现启动视觉并自动过渡。
  2. `AndroidManifest.xml` 中同时声明第二个桌面入口 `FakeLauncherActivity`（附带 `clearTaskOnLaunch`、`excludeFromRecents` 属性），当前处于 `enabled="false"` 状态。
* **真实诱骗原话 / 界面文案**：本包启动闪屏页无文字诱导；在同序列系统故障/优化类告警诱导参照中，应用常在进入主流程后以设备风险提示制造紧迫感并引导点击授权按钮。

![阶段 1 实景（同序列机制参照）：8 步真机 UTG 展示伪造系统安全扫描/设备告警前置诱导流转——显示 RISKY/IN DANGER 风险提示并引导点击 ENABLE NOW 前往高危权限设置](../../../../assets/samples/android/282a4dcdc285_utg_storyboard.png)

#### 阶段 2：全屏半透明遮罩与假已开启开关诱导

* **行为序列与强迫交互**：
  1. 由 `com.windowspl.launcherwith.WelcomeGuildActivity`（`@style/NoTitleTranslucentTheme`）加载全屏半透明遮罩层 `res/layout/activity_welcome_guide.xml`（背景 `#66000000`）。
  2. 遮罩顶部蓝色条显示 `ic_warning` 警告图标与要求允许“通知权限”的提示文案；中部白色横条展示应用图标、名称 `Smart Computer Style Launcher`，以及一个 `android:checked="true"` 且 `clickable="false"` 的**不可点击假开关**，右侧叠加 `pointing_hand` 手指图标指向该开关，以此引导用户前往系统设置开启开关（右上角保留 `ic_close` 关闭图标）。
* **真实诱骗原话 / 界面文案**：

> **【全屏半透明引导遮罩文案（`res/values/strings.xml#find_and_grant`）】**
> * `"For better user experience, please allow the notification permission of app"`（为了更好的使用体验，请允许本应用的通知权限。）

#### 阶段 3：系统无障碍设置跳转与错配品牌隐私承诺

* **行为序列与强迫交互**：
  1. 引导遮罩虽以“通知权限”为名义，但应用通过爱加密壳内逻辑推动用户前往系统「设置 → 无障碍 → 已下载的服务」列表点选 `Smart Computer Style Launcher`（对应服务 `com.windowspl.launcherwith.MyAccService`）。
  2. 系统列表中渲染 `accessibility_service_description` 描述，文本却穿帮自称 `"iTouch"`（与桌面名称 `Smart Computer Style Launcher` 不一致）且存在 `"ike"` 拼写错误，同时作出“不会收集任何个人信息”承诺以消解用户警惕。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表说明文案（`res/values/strings.xml#accessibility_service_description`）】**
> * `"Enable Accessibility Service to perform global actions ike going back, opening notifications taking screen shot. Please be assured that iTouch will not collect any personal information"`（启用无障碍服务以执行返回、打开通知、截屏等全局操作。请放心，iTouch 不会收集任何个人信息。）

#### 阶段 4：高频通知栏监控与后台能力接管

* **行为序列与强迫交互**：
  1. 尽管系统说明宣称仅用于返回、打开通知、截屏等全局操作，但 `res/xml/accessibilityservice.xml` 实际配置 `accessibilityEventTypes="typeNotificationStateChanged"`、`notificationTimeout="100"` 与 `feedbackAllMask`，在获权后以 `100ms` 高频全局监听通知栏状态变化，可实时捕获包括一次性验证码、应用推送在内的敏感通知内容。
  2. 真实 `onServiceConnected` 与 `onAccessibilityEvent` 业务载荷封装于爱加密壳内于运行期解密执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **爱加密商业加壳与空方法体剥离**：`AndroidManifest.xml` 声明 `Application = s.h.e.l.l.S`、`appComponentFactory = s.h.e.l.l.A`，包内携带 `assets/ijiami.ajm`（`indl01` 头）及 `assets/ijm_lib/{arm64-v8a,armeabi,x86,x86_64}/libexec.so`、`classes.dex`、`classes2.dex`；反编译可见 `WelcomeGuildActivity.onCreate/a`、`MyAccService.onServiceConnected/onAccessibilityEvent/onInterrupt` 方法体全为空，`SplashScreen` 仅留壳回调桩（`SplashScreen$d.handleMessage` / `$e.run`），全包明文搜索 `ACCESSIBILITY_SETTINGS` 与 `APPLICATION_DETAILS_SETTINGS` 零命中，`assets/` 下亦无 HTML/JS 文件。
* **半透明遮罩 XML 假开关布局**：`res/layout/activity_welcome_guide.xml#L2-L15` 定义全屏 `#66000000` 遮罩层，嵌入 `android:checked="true"` 且 `android:clickable="false"` 的 `Switch` 控件并叠加 `pointing_hand` 指向手势引导用户点击；右上角设 `ic_close` 控件。
* **模板复用错配与高频通知监听配置**：`res/xml/accessibilityservice.xml` 未限定 `android:packageNames`（全局通配监听 `typeNotificationStateChanged`，`notificationTimeout="100"`），与 `strings.xml#accessibility_service_description` 中自称 `iTouch` 及错拼 `"ike"`（漏 `l`）的文案形成明显身份与能力错配。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android malware found on Huawei's official app store（MalRadar 原始来源报道）](https://therecord.media/android-malware-found-on-huaweis-official-app-store/)
* **真实下载样本**：
  * `Joker` 实样（SHA-256：`861a4f41d6680f6021aa24d36d4be36961f134550a748b25bd75ca5db7d2f5e8`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Joker_861a4f41d6680f60.apk`（另存及静态审计目录：`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Joker__861a4f41d6/静态审计报告.md`）
