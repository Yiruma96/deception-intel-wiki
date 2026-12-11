# [sample] Android 木马 TOASTAMIGO 进阶样本 Smart AppLocker 借 ROM 分流配置、全屏 GIF 教学遮罩与防撤权自动点击实样分析（2366a679）

* **攻击类型**：高危权限诱导 · 伪装应用锁按 ROM/系统版本分流引导 + 全屏半透明 GIF 录屏遮罩压栈系统设置 + 无障碍自动点选授权与防关闭/防卸载自动点「取消」
* **活跃时间与地区**：2017 年在野捕获（收录于 MalRadar 2014–2021 样本池，关联趋势科技披露的 TOASTAMIGO 攻击活动） · 主要针对搭载定制桌面（MIUI/OPPO/vivo/三星）的 Android 4.4–7.x 终端用户
* **涉事软件与样本**：
  * **恶意家族**：TOASTAMIGO
  * **伪装应用名称与包名**：`Smart AppLocker`（包名 `com.agomi.applocker`，内部代码命名空间互换为 `com.goami.applocker`；另有同证书分支变体 `com.goami.applocker` / `1ecdaa38`；`minSdkVersion=19` / `targetSdkVersion=24`）
  * **签名证书**：`Common Name: Migo, Organizational Unit: Amigo, Organization: Youmi, Locality: Guangzhou, State/Province: GuangDong, Country: CN`（广州有米证书）
  * **壳入口与内部组件**：Launcher 入口 `com.stub.stub01.Stub01`（360 加固壳 `com.stub.StubApp` + `assets/libjiagu.so` 及 `libjiagu_a64/ls/x64/x86.so`）；真实首屏 `com.goami.applocker.AppLocker.ApplicationListActivity`；无障碍服务 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`；关联模块 `com.luna.powersaver.gp`、`com.wuli.go.KaService`；GIF 渲染原生库 `libpl_droidsonroids_gif.so`
  * **高危权限与能力**：声明 20 项权限（`a11y=1`、`admin=0`、`vpn=0`），含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`；无障碍配置启用 `typeAllMask`、`canRetrieveWindowContent=True`、`canRequestFilterKeyEvents=True`、`isAccessibilityTool=False`，定向监听 `com.miui.home`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.sec.android.app.launcher`、`com.bbk.launcher2`、`com.oppo.launcher`
  * **本地实样 SHA-256 与路径**：`2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_2366a679bfb69522.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用锁外衣启动与功能开关按需触发

* **行为序列与强迫交互**：
  1. 用户点击桌面图标后，先由 360 加固壳入口 `com.stub.stub01.Stub01` 解密跳转至真实首页 `com.goami.applocker.AppLocker.ApplicationListActivity`（设置 `singleInstance` 与 `excludeFromRecents`），界面顶部及桌面显示名称为 `"Smart AppLocker"`。
  2. 首页将应用锁保护包装为常规服务开关（`setting_item_service_enable` / `service_running`）；当用户主动打开锁定开关或勾选任意待锁定应用、且系统检测到无障碍服务未开启时，触发前置诱导流程。
* **真实诱骗原话 / 界面文案**：

> **【首页服务开关与状态诱导原话（`res/values/strings.xml`）】**
> * `"Smart AppLocker"`
> * `"Applocker Server"`（「Applocker 服务」）
> * `"Service is Running"`（「服务正在运行」）

#### 阶段 2：身份名称错配指引与系统设置页全屏 GIF 录屏遮罩压栈

* **行为序列与强迫交互**：
  1. 当无障碍服务未启用时，应用依包内明文配置文件 `assets/conf/set1.conf`（76KB 未加密 JSON）中按 `normal`、`6.0+`、`7.0+`、`meizu`、`samsung`、`oppo`、`vivo` 等 ROM 与系统版本分流的任务表，以 `intent_time: 1500` ms 的定时窗口拉起 `Settings.ACTION_ACCESSIBILITY_SETTINGS` 系统无障碍设置列表。
  2. 引导文字以设备高于 Android 4.0.3 为由指示用户寻找 `"App Locker"` 并打开开关，但无障碍服务 `MyAccessibilityServiceTmp` 在 Manifest 中未声明 `android:label`，导致系统列表实际回退显示为应用名 `"Smart AppLocker"`，形成诱导名称与系统条目名称的错配；服务描述也仅以「方便锁应用」敷衍，完全隐藏其按键事件过滤与自动化点击能力。
  3. 跳转系统无障碍设置页后，应用在预设时间窗内于设置界面上方叠放 `#aa000000` 全屏半透明黑色遮罩 `res/layout/hint_set_accessibility.xml`，内嵌 `GifImageView` 循环播放 `res/drawable-xxhdpi-v4/pic_accessibility_guide.gif`（298KB 逐帧操作录屏动图，纯图像指示条目位置与开关坐标，无可读文本），遮罩底部仅提供单一正向按钮 `"Get It"`，不提供取消或跳过按钮。
* **真实诱骗原话 / 界面文案**：

> **【无障碍分步诱导与遮罩按钮原话（`res/values/strings.xml`）】**
> * `"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（「本机版本高于 Android 4.0.3，请前往 设置->无障碍服务->App Locker 并开启它。」）
> * `"Find Setting->AccessibilityService->App Locker and Open it."`（「找到 设置->无障碍服务->App Locker 并开启它。」）
> * `"Get It"`（「知道了 / 开始」——全屏 GIF 遮罩层唯一按钮，无取消出口）
>
> **【系统无障碍列表服务描述原话（`res/xml/phone_accessibility.xml` 引用）】**
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（「本服务用于在 Android 4.0.3 及以上系统中轻松锁定应用。」）

![阶段 2 实景（同序列系统机制参照）：实用工具功能强绑无障碍诱导弹窗、跳转系统 Accessibility 服务列表、系统完全控制授权确认框及拒权返回循环重弹 9 步真机流转参照](../../../../assets/samples/android/0a5a317859cc_utg_storyboard.png)

![阶段 2 实景（同序列系统机制参照）：系统无障碍列表页顶部并发叠加跨窗通知/引导卡片并伴随后台常驻请求弹窗流转参照](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：配置驱动的自动化勾选与系统授权确认代点

* **行为序列与强迫交互**：
  1. 按 `assets/conf/set1.conf` 明文任务表定义的动作序列（`open_accessibility → check_package_as_check_close_7.0 → click_package_as_check → click_enter_must`），一旦服务接通或进入详情页，逻辑旨在自动定位系统无障碍开关并代用户点击系统授权确认弹窗中的「确定」按钮。
  2. 获权后任务流按设备的 `rom` 字段继续向 `usage_access`（应用使用情况访问）、`notify`（通知访问）与 `unknown_source`（未知来源安装）等后续高危权限分支推进（注：读取并解释执行 `set1.conf` 的 DEX 代码位于 360 加固壳内，运行时行为尚需脱壳或真机动态执行进一步核实，静态层面已通过明文配置与布局资源确认完整意图）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用侧额外自建弹窗话术，交互主要针对系统原生的无障碍开关页与确认弹窗。

#### 阶段 4：自动点击「取消」阻断撤权卸载与国产桌面能力外溢

* **行为序列与强迫交互**：
  1. 在 `assets/conf/set1.conf` 中预置了 `background=true` 的后台对抗任务 `bgAsprotectDialog`（`"辅助防止关掉对话框"`）、`bgSettingUninstallDialog`（`"设置防止卸载对话框"`）及 `"桌面防卸载"`。
  2. 当用户在系统设置（`com.android.settings`）尝试关闭该无障碍服务，或在系统安装器（`com.android.packageinstaller`）尝试卸载该应用触发 `android.app.AlertDialog` 警告弹窗时，任务序列执行 `check_dialog_title_is_want → check_dialog_content_is_want → click_cancel_enter`，自动点击弹窗的「取消」按钮使关闭与卸载操作无法完成；若未获权或返回则按 `intent_time=1500` ms 循环重拉无障碍引导。
  3. 同份配置表还包含 `"打开未知来源"`、`"6.0自动安装"`、`"4.4自动安装"`、`"停止360security"`（及 `lbe` / `cclear`）、`"gp打星星"`、`"搜集用户google信息"` 等越界动作，并结合无障碍 XML 中对小米、OPPO、vivo、三星桌面及 Google Play、系统安装器的定向监听，在获权后实施竞品清理、静默装包、刷评与桌面劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外面向用户的欺骗话术（对抗主要体现为对系统关闭/卸载确认框自动执行取消点击）。

---

### 真实样本静态逆向与代码对抗特征

* **商业加固壳封装与本地明文配置/原生库线索**：
  * **360 加固壳对抗**：APK 主体 DEX 由 360 加固保护，入口为 `com.stub.StubApp` / `com.stub.stub01.Stub01`，随包携带 `assets/libjiagu.so`、`libjiagu_a64.so`、`libjiagu_ls.so`、`libjiagu_x64.so`、`libjiagu_x86.so` 共 5 枚加固动态库，将 `com.goami.applocker.*`、`com.luna.powersaver.gp`、`com.wuli.go.KaService` 等核心类与配置解释器隐藏于加密 DEX 中；包内另含 `assets/slogan.gpt`（4.1MB ZIP 容器）。
  * **包名与命名空间字母互换混淆**：对外包名为 `com.agomi.applocker`，而内部组件命名空间为 `com.goami.applocker`（仅 `agomi` 与 `goami` 字母互换），与同证书同期加固分支（如 `1ecdaa38`）形成高度同源的命名对抗。
  * **GIF 渲染与无障碍全屏遮罩布局**：携带原生库 `libpl_droidsonroids_gif.so` 支撑 `res/layout/hint_set_accessibility.xml` 中的 `pl.droidsonroids.gif.GifImageView` 加载 298KB 录屏动图 `pic_accessibility_guide.gif`，遮罩背景为 `#aa000000`，仅置 `@string/str_get_it`（`"Get It"`）按钮。
* **明文 JSON 任务表 `assets/conf/set1.conf`（76KB）与 `res/xml/phone_accessibility.xml` 静态实证**：
  * `res/xml/phone_accessibility.xml` 声明 `typeAllMask`、`canRetrieveWindowContent` 与 `canRequestFilterKeyEvents`（`android:description` 引用 `@string/accessibility_service_description`），服务 `MyAccessibilityServiceTmp` 定向监听 9 个国产及系统关键包名（`com.miui.home`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.sec.android.app.launcher`、`com.bbk.launcher2`、`com.oppo.launcher`）。
  * `assets/conf/set1.conf` 明文列出 ROM 分流与自动化任务名称及动作序列，包括：
    * `"打开Tes2辅助"` / `"打开辅助7.0"`（`task_type: accessibility`, `intent_time: 1500`, `action: open_accessibility → check_package_as_check_close_7.0 → click_package_as_check → click_enter_must`）
    * `"辅助防止关掉对话框"` / `"7.0辅助防止关掉"` / `"设置防止卸载对话框"` / `"桌面防卸载"`（`click_cancel_enter`）
    * `"打开未知来源"` / `"6.0自动安装"` / `"4.4自动安装"` / `"停止360security"` / `"gp打星星"` / `"搜集用户google信息"`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: Toast Overlay Weaponized to Install Android Malware in Single Attack Chain](https://www.trendmicro.com/en_us/research/17/k/toast-overlay-weaponized-install-android-malware-single-attack-chain.html)
* **真实下载样本**：
  * [MalwareBazaar: 2366a679bfb69522](https://bazaar.abuse.ch/sample/2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5/) | SHA-256: `2366a679bfb69522f37cfe92507e1b028e10b84d4e784568b14211941b5236d5` | 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_2366a679bfb69522.apk`
