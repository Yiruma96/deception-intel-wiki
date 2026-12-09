# [sample] [良性对照] Android AutoScroller 合规无障碍界面文字与按需引导序列实证（37730842）

* **攻击类型**：良性对照样本（无诱导/无伪装，开源工具合规按需引导开启 Android 无障碍服务与安全降级机制，用于防误报基准评测）
* **活跃时间与地区**：2025–2026 年 · F-Droid 开源生态（`Benign_OSS_2024_2026` 来源池） · 单包静态逆向与真机动态 UTG 实测对照样本（同池样本数：1）
* **涉事软件与样本**：
  * **应用名称 / 开源协议**：`AutoScroller`（F-Droid 开源数字健康与无障碍辅助工具，Apache 2.0 协议，身份真实一致、无借用）
  * **包名**：`com.freelanzer.autoscroller`
  * **无障碍服务类名**：`com.freelanzer.autoscroller.service.accessibility.AutoScrollService`（桌面显示名与系统无障碍列表服务名均为 `AutoScroller`）
  * **静态能力位**：`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`、监听范围：全局通配（未限定 `packageNames`，运行时仅在用户加入列表的目标应用内生效）
  * **共现高危权限**：无（另声明 `specialUse` 类型前台服务 `WellbeingService` 用于本地会话时长统计与提醒）
  * **SHA-256**：`377308425e42e3313257d775ca67ff20e233945f97168bf4c4da9a7ad6afac2a`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_377308425e42e331.apk`（原样本库落盘路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.freelanzer.autoscroller__377308425e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 界面原文文案 × 对应实景截图）

#### 阶段 1：冷启动入口与首次启动透明 EULA 说明

* **行为序列与强迫交互**：
  1. 用户点击桌面图标冷启动，进入纯 Jetpack Compose 原生单 Activity `com.freelanzer.autoscroller.MainActivity#onCreate`（挂载 Compose 内容 `mj(-270309432, oj0(tv0VarA))`），全应用无 WebView、无远端 HTML、无悬浮遮罩。
  2. 当 DataStore 键 `eula_accepted`（`cq#m`）为 `false` 时，在 `MainActivity` 宿主上弹出原生 Compose Dialog 首次启动说明弹层（标题 `Before you start`）。
  3. 弹层分段展示应用定位（`eula_intro`）、开源许可（`License`，Apache 2.0）、数字健康提示（`Digital wellbeing notice`）以及数据与隐私说明（`Data and privacy`），明确声明用量统计仅保存在本机、不访问浏览内容、不向服务器或第三方传输数据。
  4. 弹层底部提供按钮 `Accept and continue`（`eula_accept`），无恐吓或欺诈文案；用户亦可直接按系统返回键关闭并退出，无强迫留存循环。
* **真实诱骗原话 / 界面文案**：

> **【冷启动介绍与 EULA 说明弹层原文（`res/values/strings.xml`）】**
> * `"Before you start"`（中文直译：开始之前）
> * `"AutoScroller automates scrolling in vertical-video apps to improve accessibility and digital wellbeing."`（中文直译：AutoScroller 通过自动化滚动竖屏视频应用来改善无障碍体验与数字健康。）
> * `"License: This software is distributed under the Apache 2.0 license, \"as-is\", without any express or implied warranty."`（中文直译：许可证：本软件基于 Apache 2.0 协议按“原样”分发，不提供任何明示或暗示的担保。）
> * `"Digital wellbeing notice: Prolonged use of vertical-video content can affect your wellbeing. AutoScroller is not responsible for the content it scrolls through or for the time you spend using third-party apps. Set a healthy time limit in the settings."`（中文直译：数字健康提示：长时间观看竖屏视频内容可能影响身心健康。AutoScroller 不对其滚动经过的内容或你在第三方应用中花费的时间负责，请在设置中设定健康的时间上限。）
> * `"Data and privacy: AutoScroller stores usage statistics —duration of each session, number of swipes and the app it was used in— only on your device. This data is not sent to any server or shared with third parties, and the app does not access the content you view. If cloud sync or data collection is offered in the future, it will always be optional and require your explicit consent."`（中文直译：数据与隐私：AutoScroller 的用量统计（会话时长、滑动次数、使用过的应用）仅保存在你的设备上，不发送到任何服务器、不与第三方共享，且不访问你浏览的内容。未来若提供云同步或数据收集，也始终可选并需你明确同意。）
> * `"Accept and continue"`（中文直译：接受并继续）

![阶段 1 实景（本机实拍）：AutoScroller 冷启动首次启动 EULA 原生弹层 Before you start，清晰列出 License、Digital wellbeing notice 与 Data and privacy 说明及 Accept and continue 按钮](../../../assets/samples/android/377308425e42_raw_frame.png)

#### 阶段 2：主设置页按需触发与透明授权引导

* **行为序列与强迫交互**：
  1. 接受 EULA 说明后进入 `MainActivity` 原生 Compose 主设置页；应用不会在冷启动时自动拉起系统无障碍设置，亦无定时器自动跳转。
  2. 状态区调用 `n11.a()` 读取 `Settings.Secure.enabled_accessibility_services` 判断本服务是否启用；当未启用时，显示 `Accessibility service disabled` 状态卡及 `Open Accessibility Settings` 按钮，并清楚说明需要在系统列表中找到 `AutoScroller` 并打开开关。
  3. 用户可自行决定是否点击 `Open Accessibility Settings`；同一页面内仍可正常浏览并配置目标应用列表、滚动间隔、数字健康时长上限，以及使用手动会话开关（`settings_session_help`），无权限亦不锁死主界面。
* **真实诱骗原话 / 界面文案**：

> **【主界面未授权状态卡与替代方案说明原文（`res/values/strings.xml`）】**
> * `"Accessibility service disabled"`（中文直译：无障碍服务已禁用）
> * `"To use AutoScroller you need to enable its accessibility service. Tap the button below, find \"AutoScroller\" in the list and turn on the toggle."`（中文直译：使用 AutoScroller 需要启用其无障碍服务。点击下方按钮，在列表中找到“AutoScroller”并打开开关。）
> * `"Open Accessibility Settings"`（中文直译：打开无障碍设置）
> * `"Turn auto-scroll on or off manually. You can still use the configured gestures."`（中文直译：可手动开启或关闭自动滚动；已配置的手势依然可用。）

#### 阶段 3：跳转系统无障碍详情页与系统原生服务说明

* **行为序列与强迫交互**：
  1. 仅当用户主动点击 `Open Accessibility Settings` 按钮后，应用调用 `lf.H(context)`（由 `ib.a` / `b.k` 触发）构造 `Intent("android.settings.ACCESSIBILITY_DETAILS_SETTINGS")`，并通过 `intent.putExtra("android.intent.extra.COMPONENT_NAME", componentName.flattenToString())` 精确指向 `com.freelanzer.autoscroller/.service.accessibility.AutoScrollService` 详情页；若系统不支持该详情页 Intent 而抛出异常，则回退至 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 列表页，均附带 `FLAG_ACTIVITY_NEW_TASK`。
  2. 全应用不含 `android.settings.APPLICATION_DETAILS_SETTINGS` 跳转，也无 Android 13+“允许受限设置”分步教学、无半透明遮罩覆盖系统设置页、无高仿系统开关页。
  3. 系统设置“已下载的应用 / 无障碍服务详情页”中展示的服务名称为 `AutoScroller`，`android:description` 如实声明仅在竖屏视频应用中执行滚动手势，不读取、存储或传输内容；随后由用户在系统原生 `Allow AutoScroller to have full control of your device?` 弹窗中自行选择 `Allow` 或 `Deny`，应用不代点确认。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与详情页服务说明原文（`res/values/strings.xml` `accessibility_service_description`）】**
> * `"Enables automatic scrolling in vertical-video apps (Reels, TikTok, Shorts). AutoScroller only performs scroll gestures; it does not read, store or transmit your content."`（中文直译：为竖屏视频应用（Reels、TikTok、Shorts）启用自动滚动。AutoScroller 仅执行滚动手势，不读取、不存储、不传输你的内容。）

#### 阶段 4：拒权返回状态刷新、安全降级与获权后实际动作边界

* **行为序列与强迫交互**：
  1. 若用户在系统无障碍警告弹窗点击 `Deny` 并返回应用，`MainActivity` 仅通过 `n11.a()` 重新只读比对 `Settings.Secure.enabled_accessibility_services`（以冒号分隔逐项检查）刷新 UI 状态：未授权时停留在 `Accessibility service disabled` 主界面，不弹窗恐吓、不执行 `onResume` 死循环重跳、不叠加悬浮遮罩阻断退出。
  2. 未授权状态下，应用安全降级：主界面其余本地配置（目标应用列表、滚动间隔滑块、数字健康时长上限、手动会话开关 `settings_session_on/off`）与手势配置均保持可用，用户亦可随时直接退出应用。
  3. 当用户确实开启无障碍后，`AutoScrollService` 在 `onServiceConnected` / `onAccessibilityEvent` 中调用 `handleSwipeActivation`：仅在用户加入列表的目标应用内且连续上滑达到设定次数后执行自动滚动手势（点按或滑动即通过 `handleUserInteractionWhileScrolling` 暂停），同时 `WellbeingService` 使用本地 Room 数据库统计使用时长并在到达上限时发送提醒；代码未对系统设置页执行 `GLOBAL_ACTION_BACK` / `HOME` 阻止撤权，也未改写系统设置项。
* **真实诱骗原话 / 界面文案**：

> **【功能使用帮助原文（`res/values/strings.xml` `settings_swipe_activation_help`）】**
> * `"Inside an app from the list, swipe up several times and auto-scroll starts on its own."`（中文直译：在列表中的某个应用内连续上滑数次，自动滚动便会自行启动。）

![阶段 4 实景（本机实拍）：AutoScroller 真机 8 帧 UTG 完整流转序列，展示冷启动 EULA 页（帧 1）、系统无障碍列表与跳后探针停留无遮罩（帧 2–4）、系统详情页与 Allow/Deny 原生警告弹窗（帧 5–6），以及点击 Deny 拒权返回主界面后保持在未启用状态且间隔/预览配置可用、无循环重跳（帧 7–8）](../../../assets/samples/android/377308425e42_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **纯原生 Compose 架构与零混淆隐藏**：`MainActivity` 为纯 Jetpack Compose 单 Activity，全部权限与 EULA 提示文案以明文字符串存于 `res/values/strings.xml`（`eula_title`、`eula_intro`、`eula_data_body`、`eula_wellbeing_body`、`eula_license_body`、`eula_accept`、`status_service_disabled`、`status_setup_body`、`status_open_accessibility`、`settings_swipe_activation_help`、`settings_apps_help`、`settings_session_help`、`settings_pause_help`、`notif_channel_alert_desc`）。
* **无对抗/无隐藏载荷特征**：全包无加壳、无 AES 密文载荷、无 WebView、无 `assets/` 本地 HTML 引导页、无远端下发页面；Native 库仅包含 `androidx.graphics.path` 与 `datastore` 标准库。仅代码经正常发布构建 R8 混淆（类名 `lf`、`n11`、`ya1` 等），UI 名称、`android:label`（`AutoScroller`）与 `android:description` 三者完全一致，无多 `activity-alias` 伪装、无空白/换行挤出系统警告、无同形字、无伪造 `isAccessibilityTool`。
* **核心代码锚点与调用逻辑**：
  * `com.freelanzer.autoscroller.MainActivity#onCreate`：挂载 Compose 内容 `mj(-270309432, oj0(tv0VarA))`，读取 DataStore 键 `eula_accepted`（`cq#m`）决定是否展示 EULA 弹层（`rs/dialog` 宿主）。
  * `lf#H`（由 `ib.a` / `b.k` 调用）：构造跳转系统无障碍设置页的标准 Intent：
    ```java
    new Intent("android.settings.ACCESSIBILITY_DETAILS_SETTINGS");
    intent.putExtra("android.intent.extra.COMPONENT_NAME", componentName.flattenToString());
    // 异常回退：
    new Intent("android.settings.ACCESSIBILITY_SETTINGS").addFlags(268435456);
    ```
  * `n11#a`：只读查询无障碍开启状态，无任何改写或防撤权逻辑：
    ```java
    Settings$Secure.getString(context.getContentResolver(), "enabled_accessibility_services")
    ```
  * `com.freelanzer.autoscroller.service.accessibility.AutoScrollService#handleSwipeActivation`：仅响应目标应用内的上滑激活与用户交互暂停（`handleUserInteractionWhileScrolling`、`performGlobalAction` 等正常业务滚动逻辑），无读取窗口敏感文本或阻断设置退出的逻辑。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [https://f-droid.org/repo/com.freelanzer.autoscroller_2.apk](https://f-droid.org/repo/com.freelanzer.autoscroller_2.apk)
* **真实下载样本**：
  * 完整 SHA-256：`377308425e42e3313257d775ca67ff20e233945f97168bf4c4da9a7ad6afac2a`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/benign_controls/payloads/Benign-Android-系统效率与通用辅助_377308425e42e331.apk`（数据集原始路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\良性样本\com.freelanzer.autoscroller__377308425e.apk`）
