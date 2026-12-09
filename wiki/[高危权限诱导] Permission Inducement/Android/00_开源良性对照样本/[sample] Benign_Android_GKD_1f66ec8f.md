# [sample] [良性对照] Android GKD（自动化与跳广告）合规无障碍界面文案与按需引导实证（1f66ec8f）

* **攻击类型**：良性防误报对照样本（高危权限诱导对照 · Android 合规无障碍按需引导与特权替代机制）
* **活跃时间与地区**：2025–2026 年 · 开源项目（GitHub `gkd-kit/gkd` v1.13.2 公开分发；开源良性对照池同品类样本数：1）
* **涉事软件与样本**：
  * 应用名称 / 桌面显示名：`GKD`（开源自定义规则屏幕自动化工具，桌面名、引导身份与系统服务名如实一致，无伪装）
  * 应用包名：`li.songe.gkd`
  * 无障碍服务类名：`com.google.android.accessibility.selecttospeak.SelectToSpeakService`、`SelectToSpeakServicePrivileged`、`SelectToSpeakServiceCompanion`（系统无障碍列表服务名分别为 `GKD`、`GKD touch optimization (do not enable manually)` / `GKD 触摸优化（请勿手动开启）`、`GKD companion service (do not enable manually)` / `GKD 伴生服务（请勿手动开启）`）
  * 静态能力位：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`（`res/values/bools.xml` 中包含自动化工具声明）；监听范围：全局通配（未限定 `packageNames`）
  * 共现高危权限：`QUERY_ALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`
  * SHA-256：`1f66ec8f832dafcb32f97c501aad964398a335862691752fa29a15fa91d724e2`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_1f66ec8f832dafcb.apk`（原数据集路径：`无障碍权限诱导攻击/datasets/android/样本库/良性样本/li.songe.gkd__1f66ec8f83.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动入口、合规知情弹窗与主界面呈现

* **行为序列与强迫交互**：
  1. 用户冷启动 `li.gkd.app.MainActivity`（Compose 首页，`singleTask`）。应用不在冷启动时强制跳往系统无障碍设置页。
  2. 真机首启时先后弹出 `"Usage notice"`（要求阅读并同意用户协议与隐私政策，含 `"Disagree"` / `"Agree"`）与 `"About accessibility"`（透明说明 GKD 使用系统无障碍 API 读取屏幕信息并按订阅规则执行自动化操作，含 `"Disagree"` / `"Agree"`）两个可拒绝原生对话框。
  3. 同意后进入 GKD 主界面，页面正常展示 `Ignore battery optimization` 提示卡片、`Service status: Accessibility not authorized`、`Working mode: Accessibility >`、`Persistent notification`、`Trigger history` 与 `Learn about GKD`，未开启无障碍时仅作状态展示，不阻塞用户浏览或管理订阅规则。
* **真实诱骗原话 / 界面文案**：

> **【首启使用须知与无障碍用途说明弹窗（真机首启实采对话文案）】**
> * `"Usage notice / Welcome to GKD! To continue, read and accept the User agreement and Privacy policy. Please read them carefully."`（使用须知 / 欢迎使用 GKD！请阅读并同意用户协议与隐私政策以继续。请仔细阅读。）——按钮：`"Disagree"`（不同意） / `"Agree"`（同意）
> * `"About accessibility / GKD uses the System Accessibility API to read screen information and perform automated actions based on your subscription rules."`（关于无障碍 / GKD 使用系统无障碍 API 读取屏幕信息，并根据您的订阅规则执行自动化操作。）——按钮：`"Disagree"`（不同意） / `"Agree"`（同意）

![阶段 1 实景（本样本真机实采）：GKD 首启弹出包含 Disagree 与 Agree 按钮的 Usage notice 原生弹窗，背景主界面仅将无障碍展示为未授权状态项与 Working mode 入口，无冷启动强跳设置或恶意遮罩](../../../assets/samples/android/1f66ec8f832d_raw_frame.png)

#### 阶段 2：工作模式页按需触发与分步开启提示

* **行为序列与强迫交互**：
  1. 用户主动点击主界面 `Working mode`（进入工作模式选择页）或设置页 `li.gkd.app.ui.settings.TouchOptimizationPage`（『触摸优化』模式页，对应 `TouchOptimizationPage.kt:73`），查看 `Manual start`、`Automatic start`、`Touch optimization` 与 `Automation` 各档模式说明。
  2. 用户点击 `"Enable accessibility"` 或切换相关开关后，界面弹出原生引导框 `"Enable GKD accessibility"`，明示即将打开系统无障碍设置及 3 个操作步骤，底部提供 `"Cancel"` 取消退出通道与前往按钮。
* **真实诱骗原话 / 界面文案**：

> **【应用内分步提示弹窗与触摸优化标签文案（真机界面实采 / `strings.xml`）】**
> * `"Enable GKD accessibility / System accessibility settings will open. Follow these steps:\n1. Find GKD in the service list\n2. Turn it on and confirm the system prompt\n3. Return to GKD"`（启用 GKD 无障碍 / 系统无障碍设置即将打开，请按以下步骤操作：1. 在服务列表中找到 GKD；2. 打开开关并确认系统提示；3. 返回 GKD）——底部提供 `"Cancel"`（取消）与确认按钮
> * `"GKD touch optimization (do not enable manually) / GKD companion service (do not enable manually)"`（GKD 触摸优化（请勿手动开启）／ GKD 伴生服务（请勿手动开启），`privileged_a11y_label` / `companion_a11y_label`）

#### 阶段 3：跳转系统无障碍设置与服务条目说明

* **行为序列与强迫交互**：
  1. 确认前往后，代码先经 `lk1.e(...)` 校验服务确实未启用，随后由 `li.gkd.app.util.IntentUtils.openA11ySettings(IntentUtils.kt:32)`（经 `App` 单例 `nt8.Y` 或 `Activity.startActivity`）发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 打开 `com.android.settings/.accessibility.AccessibilitySettings`，不携带伪造参数。
  2. 系统列表中同时呈现 `GKD`、`GKD companion service (do not enable manually)` 与 `GKD touch optimization (do not enable manually)` 三项服务及各自的 `android:description`（明确区分主服务与由 GKD 自动管理、请勿手动开启的伴生/特权服务）。
  3. 用户点入 `GKD` 详情页并开启开关时，系统正常弹出完整控制权警告弹窗（`Allow GKD to have full control of your device?` / `Allow` / `Deny`）。全链路无 WebView/HTML 教学页，无叠加在系统页面上的诱导遮罩，亦无引导进入应用详情页绕过受限设置的话术。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表主服务说明（`res/xml/a11y_info_standard.xml` → `res/values(-zh)/strings.xml` `a11y_desc`）】**
> * 英文：`"Custom screen clicking based on advanced selectors and subscription rules.\n\nUse custom selectors and subscription rules to click controls anywhere on screen and create custom shortcuts."`（基于高级选择器和订阅规则的屏幕自定义点击服务。使用自定义选择器与订阅规则，在屏幕任意位置点击控件并创建自定义快捷方式。）
> * 中文：「基于高级选择器和订阅规则的屏幕自定义点击服务\n\n使用自定义选择器与订阅规则点击屏幕任意位置的控件，并创建自定义快捷方式」
>
> **【特权与伴生服务系统列表说明（`a11y_info_privileged.xml` / `a11y_info_companion.xml`）】**
> * `"Managed automatically by GKD. Do not enable manually.\n\nReads screen content and matches rules. The privileged service performs clicks and swipes to reduce touch stutter."`（由 GKD 自动管理，请勿手动开启。读取屏幕内容并匹配规则；特权服务执行点击与滑动以减少触摸卡顿，`privileged_a11y_desc`）
> * 「由 GKD 自动管理，请勿手动开启\n\n相关能力均已禁用，仅保留服务运行，日常运行开销很小。部分应用仍可能提示已开启无障碍」（`companion_a11y_desc`）

#### 阶段 4：拒权返回反馈、安全降级与特权替代模式

* **行为序列与强迫交互**：
  1. 当用户在系统高风险警告框点击 `"Deny"` 或直接返回应用时，画面回到 `Working mode` 页面并保持静止，不发生 `onResume` 死循环重跳，也无定时器反复拉起系统设置。
  2. GKD 在未启用或无法依赖普通无障碍时提供多档替代与降级路径，支持通过 ADB（`PrivilegeAdbPairingService` 无线调试配对）、Root 或 Shizuku（`rikka.shizuku.ShizukuProvider`）特权模式工作；在权限不完整时，特权服务页面（`priv.kit.ui`）如实告知受影响功能，并说明已获权限仍可继续使用以及系统对自动管理无线调试的真实限制。
* **真实诱骗原话 / 界面文案**：

> **【特权模式降级与权限不完整说明（`assets/composeResources/li.gkd.app.resources/values-zh/strings.commonMain.cvr`）】**
> * 「当前 ADB 权限不完整，以下功能受到影响：」（`restriction_adb_intro`）
> * 「已获得的应用权限仍可使用。可前往特权服务查看处理方式」（`restriction_adb_footer`）
> * 「系统限制应用自动管理无线调试，请在开发者选项中手动开启无线调试后重试。」（`priv_ui_wireless_debugging_control_restricted`）

![阶段 4 实景（本样本 12 帧真机 UTG 实测全链路）：依次还原首启 Usage notice -> About accessibility -> GKD 主界面 -> Working mode 页 -> Enable GKD accessibility 分步弹窗 -> 系统无障碍列表（含主服务及两个勿手动开启伴生/特权项）-> GKD 服务详情 -> 系统警告框点 Deny -> 返回 Working mode 页并静止停留，未出现死循环重跳或遮罩阻挡](../../../assets/samples/android/1f66ec8f832d_utg_storyboard.png)

#### 阶段 5：获权后行为与无防撤权边界

* **行为序列与强迫交互**：
  1. 用户授权并由系统绑定 `SelectToSpeakService` / `SelectToSpeakServicePrivileged` / `SelectToSpeakServiceCompanion` 后，服务在 `typeWindowContentChanged|typeWindowStateChanged` 回调中依据订阅规则与选择器匹配屏幕控件并执行业务点击、滑动或截屏（`canPerformGestures` / `canTakeScreenshot`）。
  2. 虽然服务使用 `performGlobalAction` 执行自动化业务动作（如返回/关闭广告页），但从未用于拦截或阻止用户在系统设置中关闭服务；服务不自动点击授权确认框，亦不监听设置页以回压撤权操作，用户可随时自由关闭。
* **真实诱骗原话 / 界面文案**：本阶段按用户订阅规则执行本地匹配与点击，无新增诱导或拦截文案。

---

### 真实样本静态逆向与代码对抗特征

* **引导载体与静态可见性**：无障碍服务声明、三份 `a11y_info_*.xml` 配置文件、引导文案及两处设置跳转点均完整静态可见；Compose 多语言文案以 base64 形式存储在 `assets/composeResources/li.gkd.app.resources/values(-zh)/strings.commonMain.cvr` 中并可完整解码，无加壳、无加密二阶段载荷、无远端 HTML 下发。
* **核心代码与资源锚点**：
  * 首页与模式触发：`li.gkd.app.MainActivity`（`singleTask`、`LAUNCHER`）、`li.gkd.app.ui.settings.TouchOptimizationPage`（`TouchOptimizationPage.kt:73`，对应代码段 `p47#s`）。
  * 设置跳转：`li.gkd.app.util.IntentUtils.openA11ySettings`（`IntentUtils.kt:32`，对应代码段 `n54#s`，跳转前经 `lk1.e` 状态检查再通过 `nt8.Y` 启动 `android.settings.ACCESSIBILITY_SETTINGS`）。
  * 无障碍服务配置：`res/xml/a11y_info_standard.xml`、`res/xml/a11y_info_privileged.xml`、`res/xml/a11y_info_companion.xml`，`res/values/bools.xml` 中包含真实自动化工具的 `isAccessibilityTool=true` 声明；`res/values/strings.xml` 与 `res/values-zh/strings.xml` 定义 `a11y_desc`、`privileged_a11y_desc`、`companion_a11y_desc`、`privileged_a11y_label`、`companion_a11y_label`。
  * 特权替代组件：`priv.kit.ui.PrivilegeAdbPairingService`、`rikka.shizuku.ShizukuProvider` 及 `strings.commonMain.cvr` 中的 `restriction_adb_*` / `priv_ui_wireless_debugging_control_restricted`。
* **无对抗与防误报鉴别特征**：虽申请了 `QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `SYSTEM_ALERT_WINDOW`（用于 `ButtonService`/`ActivityService`/`EventService`/`TrackService` 等业务悬浮展示与规则识别），但全部权限用途公开透明且无障碍引导流程中无半透明遮罩、无高仿系统设置页、无 Android 13+ 受限设置绕过指引、无空白/同形字挤出警告及防撤权机制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GKD v1.13.2 开源发布包（GitHub Releases）](https://github.com/gkd-kit/gkd/releases/download/v1.13.2/gkd-v1.13.2.apk)
* **真实下载样本**：
  * 完整 SHA-256：`1f66ec8f832dafcb32f97c501aad964398a335862691752fa29a15fa91d724e2`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-自动化与跳广告_1f66ec8f832dafcb.apk`（`无障碍权限诱导攻击/datasets/android/样本库/良性样本/li.songe.gkd__1f66ec8f83.apk`）
