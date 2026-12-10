# [sample] Android Xavier 清理木马 Master Cleanner 90% 黑底遮罩与从众话术诱导样本分析（245cab2f）

* **攻击类型**：高危权限诱导 · 伪装清理工具的 90% 黑底全屏图文遮罩诱导与“80% 用户已开启”从众话术施压
* **活跃时间与地区**：2017 年在野样本（Target SDK 22） · 签名证书指向越南（`C=VN`），内嵌英文与简体中文帮助文档
* **涉事软件与样本**：伪装应用名 `Master Cleanner`（故意拼写异常为 `Cleanner`，系统无障碍服务名同为 `Master Cleanner`）· 包名 `com.appativesh.masterclean` · 签名证书 `Common Name: appative, Organization: appative, Country: VN` · 恶意家族 `Xavier` · 无障碍服务类名 `com.appativesh.masterclean.process.MyAccessibilityService` · 声明权限（Manifest 实测 32 项，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`）· 体积 `8,699,854` 字节（1 个未加壳 DEX `6,745,740` 字节，内嵌 2 份 HTML/JS 帮助资产）· SHA-256 `245cab2f38c539c9daec89c9d00394b8699da18641af872b8f9cbe57a48a9e18` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_245cab2f38c539c9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清理工具伪装、隐私焦虑营造与从众心理劝诱

* **行为序列与强迫交互**：
  1. 样本以清理与手机加速工具 `Master Cleanner`（主入口 `PIPCleanerMainActivity`）呈现，提供内存清理、CPU 温度展示以及 `Phone Boost`（手机加速）、`Junk Clean`（垃圾清理）、`App Lock`（应用锁）等功能入口。
  2. 用户点击 `Phone Boost` 或 `Junk Clean` 后，界面在展示加速完成（`"Your phone was boosted"`）或垃圾清理结果（`"Cleaned 1.59M junk"`）的同时，在结果页内嵌 `"Apps with privacy issues"`（提醒开启应用锁保护隐私）与 `"Notification Toggle"`（提醒开启通知以方便管理手机）引导卡片；此外，样本还在 `strings.xml` 中预置 `dialog_dis_01` 从众话术资源，以“超过 80% 的用户已开启”软化用户对无障碍权限的戒心。
* **真实诱骗原话 / 界面文案**：

> **【清理结果页诱导卡片文案】**
> * `"Your phone was boosted"` / `"Cleaned 1.59M junk"` / `"Speed up your phone"`（您的手机已加速 / 已清理 1.59M 垃圾 / 加速您的手机）
> * `"Apps with privacy issues"` / `"Turn on AppLock to protect your privacy"`（存在隐私风险的应用 / 开启应用锁以保护您的隐私）
> * `"Notification Toggle: Turn on notification, more convenient to manage your phone."`（通知开关：开启通知，更便捷地管理您的手机。）
>
> **【社会从众心理劝诱文案（`strings.xml#dialog_dis_01`）】**
> * `"Master Cleanner uses accessibility features to help you stop unnecessary app(s). More than 80% of users enable this feature."`（Master Cleanner 使用无障碍功能来帮你停止不必要的应用。超过 80% 的用户都开启了此功能。）

![阶段 1 实景（本机实拍）：Master Cleanner 8 步运行期实采流程图，包含系统权限复核、PIPCleanerMainActivity 主页、ProcessManagerActivity 隐私风险与通知开关诱导卡，以及 JunkCleanActivity 垃圾扫描清理页](../../../../assets/samples/android/245cab2f38c5_utg_storyboard.png)

#### 阶段 2：跳转系统无障碍列表并压栈 90% 黑底图文教学遮罩

* **行为序列与强迫交互**：
  1. 当用户进入进程管理页 `ProcessManagerActivity`（主题 `Theme.Translucent.NoTitleBar`）并点击一键清理按钮（`id=2131165606`）时，`onClick` 直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳往系统无障碍服务列表页。
  2. 跳转后代码紧接着调用 `AccessTipActivity.a(this, "accessibilityServiceAccess")`，在系统无障碍设置页上方叠压一个背景色为 `#bb000000`（约 90% 不透明黑底）的全屏半透明 Activity `AccessTipActivity`（`Theme.Translucent.NoTitleBar`）。
  3. `AccessTipActivity.onCreate` 依据 `operationType` 显示 `rl_accessibilityService_layout`，将绝大多数指引信息置于两张系统步骤截图（`access_guide_step_01`、`access_guide_step_02`）与箭头图标（`access_arrow`）中，仅辅以极短文字指示用户进入列表点击 `Master Cleanner` 并打开开关；同时系统无障碍列表中该服务声明的 `android:description` 仅窄化宣称“停止不必要应用且不收集任何信息”。
  4. 同一个 `AccessTipActivity` 还复用分支布局 `open_window_layout`（配 `pop_notice_read` 截图教学开启 MIUI 悬浮窗）、`usage_Access_layout`（配 `usage_access` 截图教学开启使用情况访问）及 `boot_start_layout`（自启动引导），形成系统性的多高危权限图文串联诱导。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务说明（`phone_accessibility.xml` / `accessibility_service_description`）】**
> * `"Master Cleanner uses accessibility features to help you stop unnecessary app(s). We do not collect any information"`（Master Cleanner 使用无障碍功能来帮你停止不必要的应用。我们不收集任何信息）
>
> **【90% 黑底全屏遮罩引导文案（`activity_access_tip.xml`）】**
> * `"Please enter"` + `"Master Cleanner"` + `"off"`（请进入 Master Cleanner [当前状态：关]）
> * `"Master Cleanner"` + `"Turn the feature on"`（Master Cleanner 打开该功能）

![阶段 2 实景（同机制参照）：系统无障碍列表页顶部叠加跨窗引导卡片与后台运行提示窗的交互压栈参照（画面示 Install-app 的跨窗叠层效果，对应本案在系统设置页之上压栈引导层的设计思路）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：多业务入口重复拉起与获权后全局窗口监听

* **行为序列与强迫交互**：
  1. `AccessTipActivity` 本身在用户点击屏幕或按钮时仅执行 `finish()` 关闭遮罩，未发现 `onResume` 定时死循环；然而 `applock.activity.c/e/g/u/w#run`、`floatingwindow.aa#run` 与 `fragment.af#run` 等共 8 处 `Runnable` 均会在未授权状态下再次调用 `AccessTipActivity.a(...)`，在用户使用不同业务功能时反复拉起同一引导遮罩。
  2. 一旦无障碍服务获权绑定，`com.appativesh.masterclean.process.MyAccessibilityService` 按静态声明以 `canRetrieveWindowContent=true` 全局通配监听 `typeWindowStateChanged`（未限定 `packageNames`），类内持有 `WindowManager`、`MyDesktopLayout` 悬浮窗、`Handler` 与 `BroadcastReceiver`，结合 Manifest 中同时声明的 `BIND_DEVICE_ADMIN` 设备管理器权限实现窗口切换悬浮窗叠加与进程拦截。
* **真实诱骗原话 / 界面文案**：本阶段未新增独立诱骗文案，复用阶段 2 遮罩文案；包内本地帮助页面 `assets/help/help_v1_0_7.html` 标题为 `"AppLocker常见问题"`，仅作应用锁说明而不承载无障碍诱导。

---

### 真实样本静态逆向与代码对抗特征

* **用途声明窄化与全窗口监控反差**：`res/xml/phone_accessibility.xml` 通过 `@string/accessibility_service_description` 声称“不收集任何信息”，但 `MyAccessibilityService` 实际声明 `canRetrieveWindowContent="true"`、全局通配监听窗口状态变化并在类内维护 `WindowManager`（字段 `g`）、`MyDesktopLayout`（字段 `e`）、`Handler`（字段 `o`）与 `BroadcastReceiver`（字段 `p`）。
* **图像承载文本规避**：`res/layout/activity_access_tip.xml` 的核心操作引导主要封装于 `access_guide_step_01`、`access_guide_step_02`、`access_arrow`、`pop_notice_read` 与 `usage_access` 等 PNG 图片资源中，纯控件树文本节点极少。
* **关键代码与资源锚点**：
  * `com.appativesh.masterclean.PIPCleanerMainActivity`、`ProcessManagerActivity#onClick`（`id=2131165606`）。
  * `com.appativesh.masterclean.AccessTipActivity#a` / `#onCreate` / `#d`（无障碍引导）/ `#e`（MIUI 悬浮窗）/ `#c`（使用情况访问）/ `#b`（自启动）。
  * 重复调用入口：`applock.activity.c/e/g/u/w#run`、`floatingwindow.aa#run`、`fragment.af#run`。
  * 离线字节核验：单 DEX（6,745,740 字节，未加壳），Manifest 明文声明 32 项权限，命中 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 与 `AccessibilityNodeInfo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing Xavier, an Information-Stealing Ad Library on Android (Trend Micro)](https://www.trendmicro.com/en_us/research/17/f/analyzing-xavier-information-stealing-ad-library-android.html)
* **真实下载样本**：
  * SHA-256：`245cab2f38c539c9daec89c9d00394b8699da18641af872b8f9cbe57a48a9e18`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Xavier_245cab2f38c539c9.apk`
  * 本地 APK 实体路径：[Xavier__245cab2f38.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Xavier__245cab2f38.apk)
  * 本地静态审计与 UTG 目录：[Xavier__245cab2f38](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Xavier__245cab2f38)
