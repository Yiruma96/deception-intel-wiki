# [sample] Anubis 冒充 MX Player 与 Google Play Protect 700ms 定时强跳及拒权级联电池优化实测逆向（ivo.baxkjggmgror.itiukv / 2d8c7e26）

* **攻击类型**：Android 高危权限诱导（无障碍服务滥用、使用情况统计权限胁迫、权限级联诱导、全局键盘记录与金融覆盖层窃密）
* **活跃时间与地区**：公开溯源归档于 Zimperium Z9 报告与 MalRadar（`MR_168`）；本机真机（`emulator-5556`）UTG 动态实测与静态字节取证核验于 2026-12-06 至 2026-12-07；原始单包档案未披露具体区域感染量与涉案金额统计
* **涉事软件与样本**：
  * 恶意家族：`Anubis`
  * 应用包名与系统版本：`ivo.baxkjggmgror.itiukv`（`targetSdk=26`）
  * 双轨身份伪装：桌面应用名 **`MX Player`**；系统无障碍服务名 **`Google Play Protect`**（组件类 `ivo.baxkjggmgror.itiukv.fkzjuttsqgbgcv`）
  * 开发工程残留：`res/xml/lgceikil.xml` 残留 `settingsActivity="com.example.root.myapplication.MainActivity"`，且刻意省略 `android:description` 描述字段
  * 高危权限（`AndroidManifest` 实测声明 23 项）：`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`RECORD_AUDIO` 等（DEX 同步命中 `MediaProjection`）
  * 远控配置接口：`/private/getSettingsAll.php`（动态下发并覆写 `StringActivate` / `StringAccessibility` / `StringPermis` 诱导话术）
  * SHA-256 哈希：`2d8c7e26be34608a9a78a7b9d0f8252f1ee7a910fbb540521f49af0c6ad513a8`
  * 样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_2d8c7e26be34608a.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动隐藏桌面图标与后台保活拉起

* **行为序列与强迫交互**：
  1. 用户点击桌面伪装的 **`MX Player`** 图标启动入口 `Activity.lbdeyt#onCreate`。
  2. 样本立即拉起后台常驻服务 `ipu`；若云端配置开关 `b.n` 为真，则通过 WebView 加载远程 URL（`b.o`）展示伪装外壳；否则默认调用 `setComponentEnabledSetting(lbdeyt, DISABLED)` 自禁用桌面启动入口并注册 `Alarm` 周期保活，用户视角表现为“点击后闪退”且图标从桌面消失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：不可取消假故障弹窗胁迫授予「使用情况访问权限」

* **行为序列与强迫交互**：
  1. 后台服务与源码中 20 余处调用入口经 `ivo.baxkjggmgror.itiukv.c#c(Context, "statistic")` 循环弹出原生 `AlertDialog`。
  2. 该弹窗显式调用 `setCancelable(false)` 屏蔽系统返回键，且仅设置正向按钮（无任何取消或拒绝按钮），谎称“系统无法正常运行”，必须为 `'MX Player'` 开启使用情况访问权限（用于后续监控金融 App 前台切换）。
  3. 用户点击唯一按钮 `Enable now` 后，页面直接跳转至系统 `android.settings.USAGE_ACCESS_SETTINGS` 授权页。
* **真实诱骗原话 / 界面文案**：

> **【不可取消假系统故障弹窗（源码 `c#c` 明文）】**
> * Title: `"Get permission"`（中文直译：“获取权限”）
> * Message: `"The system does not work correctly, you need to enable access to the statistics 'MX Player'"`（中文直译：“系统无法正常工作，您需要为‘MX Player’开启统计访问权限”）
> * Button: `"Enable now"`（中文直译：“立即启用”）

#### 阶段 3：700ms 高频强跳无障碍与冒充 `Google Play Protect`

* **行为序列与强迫交互**：
  1. 在检测到无障碍服务尚未启用期间，后台 IntentService `acuxuram#onHandleIntent` 以 **700ms 周期** 反复拉起无可见界面的透明跳转 Activity `ipnqp`（执行 `setContentView` 后立即 `finish`），持续将用户强甩至系统无障碍设置页 `Settings$AccessibilitySettingsActivity`。
  2. 同步由后台服务 `vpdfi` 在屏幕上叠加居中 Toast 提示，催促用户点击开启权限。
  3. 真机实测在系统 `DOWNLOADED APPS` 列表中，该样本并非以桌面名称 `MX Player` 出现，而是冒充官方安全引擎 **`Google Play Protect (Off)`**；点入服务详情页后，因刻意未设 `android:description`，仅显示 `No description provided.`（未提供说明），掩盖其真实用途。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表及详情页伪装名称（真机实测）】**
> * 服务名称：`"Google Play Protect"`（状态：`Off`）
> * 悬浮催权提示：`"Enable access for 'Google Play Protect'"`（中文直译：“为‘Google Play Protect’开启访问权限”）

![阶段 3 实景（本机真机实拍）：Android 系统无障碍设置列表页，DOWNLOADED APPS 下显示冒充官方安全引擎的 Google Play Protect (Off)](../../../../assets/samples/android/2d8c7e26be34_raw_frame.png)

#### 阶段 4：拒权后级联跳转「电池优化白名单」持续保活

* **行为序列与强迫交互**：
  1. 真机探针在系统弹出的完全控制警告框（`"Allow Google Play Protect to have full control of your device?"`）点击 `Deny` 拒绝并按 Back 键返回后，样本并未停止索权。
  2. 仅在拒权返回 **`+2.0s`** 内，样本立即无缝接管栈顶，拉起系统电池优化白名单请求弹窗 `com.android.settings/fuelgauge.RequestIgnoreBatteryOptimizations`，试图优先获取后台无限运行保活权限，为后续通过 `Alarm` 与后台服务再次高频拉起无障碍弹窗创造条件。
  3. 到 **`+10.5s`** 时界面仍停留在电池优化请求窗，并叠加居中悬浮提示 `"Enable access for 'Google Play Protect'"` 继续施压。
* **真实诱骗原话 / 界面文案**：

> **【被诱导触发的系统级联权限弹窗与叠加 Toast（真机 Back +2.0s / +10.5s）】**
> * 电池优化系统框：`"Let app always run in background? / Allowing MX Player to always run in the background may reduce battery life."`（中文直译：“允许应用始终在后台运行吗？/ 允许 MX Player 始终在后台运行可能会缩短电池续航时间。”）
> * 叠加悬浮提示：`"Enable access for 'Google Play Protect'"`（中文直译：“为‘Google Play Protect’开启访问权限”）

![阶段 4 实景（本机真机 UTG 流转实拍）：从 Google Play Protect 无障碍列表与详情警告框拒权返回后，+2.0s 立即级联跳转 MX Player 电池优化白名单弹窗，+10.5s 仍叠加催权 Toast](../../../../assets/samples/android/2d8c7e26be34_utg_storyboard.png)

#### 阶段 5：获权后全局键盘记录、金融覆盖层窃密与 `System Error 495` 防卸载锁死

* **行为序列与强迫交互**：
  1. 一旦无障碍服务 `fkzjuttsqgbgcv` 获权，立即基于全局通配监听持续捕获所有窗口文本变更以实施键盘记录。
  2. 结合 `PACKAGE_USAGE_STATS` 监测前台金融应用启动，动态拉起数百款银行与金融 App 的仿冒钓鱼覆盖层窃取账户凭据，并截取短信验证码。
  3. 当检测到用户进入系统设置页试图停用权限或卸载应用时，样本立即利用无障碍执行全局 `HOME` 操作强制退回桌面，同时弹出伪造的系统错误提示框阻断卸载。
* **真实诱骗原话 / 界面文案**：

> **【防卸载假系统报错弹窗（源码明文）】**
> * Title: `"Sorry!"`（中文直译：“抱歉！”）
> * Message: `"System Error 495"`（中文直译：“系统错误 495”）

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与 Manifest 权限画像**：样本含 1 个未加壳 `classes.dex`（266,552 字节），无商用加壳特征；`AndroidManifest` 明文声明 23 项权限，并直接命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
* **无障碍能力位与工程残留**：无障碍配置 `res/xml/lgceikil.xml` 声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配；残留开发工程字段 `settingsActivity="com.example.root.myapplication.MainActivity"` 且刻意留空 `android:description`。
* **双轨身份分裂与云端文案动态覆写**：桌面标签 `application.label` 为 `"MX Player"`，而 `<service android:label>` 篡改为 `"Google Play Protect"` 借壳官方安全服务；内置多语种硬编码文案表（`a.h` / `a.i` / `a.j`），并支持通过远程 `/private/getSettingsAll.php` 动态覆写 `StringActivate`、`StringAccessibility` 与 `StringPermis` 字段。
* **强迫交互实现特征**：`AlertDialog.Builder#setCancelable(false)` 与 `USAGE_ACCESS_SETTINGS` 强绑定且仅设正向按钮；后台 `acuxuram#onHandleIntent` 以 700ms 轮询触发透明跳板 Activity `ipnqp`（`setContentView` 后立即 `finish`）并配合 `vpdfi` 居中 Toast 压栈；拒权返回后级联拉起 `RequestIgnoreBatteryOptimizations`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为本地单包样本静态字节取证与真机 UTG 实测分析，关联行业溯源为 Zimperium Z9 报告与 MalRadar（`MR_168`），原始旧档案未附外部网页报告 URL。
* **真实下载样本**：
  * 完整 SHA-256：`2d8c7e26be34608a9a78a7b9d0f8252f1ee7a910fbb540521f49af0c6ad513a8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Anubis_2d8c7e26be34608a.apk`
