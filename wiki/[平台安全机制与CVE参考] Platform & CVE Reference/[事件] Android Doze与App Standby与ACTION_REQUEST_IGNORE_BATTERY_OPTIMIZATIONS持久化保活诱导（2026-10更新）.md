# [事件] Android Doze与App Standby与ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS持久化保活诱导（2026-10更新）

* **攻击类型**：高危权限与系统白名单诱导 · 借 Android `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 一键忽略电池优化弹窗实现熄屏持久化驻留与后台网络保活
* **活跃时间与地区**：2026-10（Android Developers 文档更新于 2026-10-22；该机制自 Android 6.0 / API 23 起引入）· 全球 · 覆盖所有运行 Android 6.0 及以上系统的终端设备（无论应用 `targetSdkVersion` 是否为 API 23）；系统允许进入白名单的应用在 Doze 期间保持网络访问与部分唤醒锁（partial wake locks），并绕过常规 `setAndAllowWhileIdle()` / `setExactAndAllowWhileIdle()` 每 9 分钟最多触发一次的节流限制
* **涉事软件与样本**：涉事系统机制与 API 包括 Android Doze（低电耗模式）、App Standby（应用待机模式）、`ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Intent 动作、`ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS` 系统设置跳转、`PowerManager.isIgnoringBatteryOptimizations()` 状态检测接口；高危权限为 `android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`（配合无障碍服务、通知监听或悬浮窗权限形成持久化驻留链）；被银行木马、远控 RAT 及隐蔽住宅代理 SDK 广泛利用（原文为官方技术规范与滥用机理对照档案，未披露特定单一恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：系统熄屏休眠拦截与保活触发背景

* **行为序列与强迫交互**：
  1. 自 Android 6.0（API level 23）起，当设备未接通电源、静止放置且屏幕关闭一段时间后，系统进入 **Doze（低电耗模式）**；当应用长期未被用户触摸交互、无前台 Activity/前台服务（Foreground Service）且未在锁屏或通知栏展示可见通知时，系统将其判定进入 **App Standby（应用待机模式）**。
  2. 在 Doze 模式下，系统挂起应用网络访问（Suspends network access）、忽略唤醒锁（Ignores wake locks）、禁止 Wi-Fi 扫描、阻止 Sync Adapter 与 `JobScheduler` / `WorkManager` 任务运行，并将标准 `AlarmManager` 闹钟（含 `setExact()` 与 `setWindow()`）推迟至周期性**维护窗口（maintenance window）**才允许集中执行；随闲置时间延长，维护窗口触发频率逐步降低，而未豁免应用的 `setAndAllowWhileIdle()` / `setExactAndAllowWhileIdle()` 亦受限于每 9 分钟最多触发一次。
  3. 银行木马、远控 RAT 与隐蔽住宅代理 SDK 在设备熄屏后若未获得电池优化豁免，会因 Doze 断网休眠导致 C2 心跳失联、指令轮询中断及夜间后台任务被挂起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：Android Doze 模式周期性维护窗口与挂起后台网络/任务的时序示意图](../assets/report_screenshots/p1_perm/developer-android-com-fc18f8ced1_bafd3b6c.png)

#### 阶段 2：一键白名单弹窗诱导（直达电池优化豁免）

* **行为序列与强迫交互**：
  1. Android 系统虽提供 `ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS` 供应用引导用户前往 `Settings > Battery > Battery Optimization` 手动配置，但同时向特定合规场景（如无法使用 FCM `RemoteNotification` 的即时通讯/企业 VoIP、安全防护应用、任务自动化工具及持续为外设提供网络连接的伴侣应用）开放了 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Intent 动作。
  2. 恶意应用在 `AndroidManifest.xml` 中声明 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 权限后，不引导用户进入层级较深的系统电池设置页，而是在首次启动引导流程中直接发起 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` Intent，立即唤起系统级「停止优化电池用量」一键确认对话框。
  3. 恶意应用利用用户对“防护中断”或“消息漏收”的担忧，将其与无障碍服务、通知读取权或悬浮窗等高危权限引导串联，诱骗用户点击系统弹窗中的确认按钮（如「允许」）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意应用在触发系统停止优化电池用量直接授权弹窗前后，以防止安全服务被系统误杀、保持实时推送、避免后台断线或保障安全防护常驻为由，诱导用户点击允许将该应用加入电池优化豁免列表。

#### 阶段 3：免优化白名单生效与熄屏持久化驻留

* **行为序列与强迫交互**：
  1. 一旦用户点击允许，恶意应用即被加入系统的部分豁免名单（Partial Exemption），其可通过调用 `isIgnoringBatteryOptimizations()` 实时校验白名单状态是否就绪；若被用户手动移出，则可再次弹出引导诱导重新加白。
  2. 进入豁免列表后，尽管系统在 API 23 及以下版本的作业/同步以及常规 `AlarmManager` 闹钟仍受部分限制，但该应用在 Doze 与 App Standby 期间已可**直接恢复网络访问并持有部分唤醒锁（partial wake locks）**。
  3. 恶意远控木马与银行木马借此彻底绕过熄屏断网限制，在设备深度休眠及夜间锁屏时段继续维持 24 小时 C2 长连接心跳，支撑黑屏自动转账（ATS）操作或长期充当隐蔽住宅代理出口节点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键机制与系统调试/判定接口（源自 Android Developers 官方技术文档）**：
  * **直接弹窗 Intent 与状态核验 API**：
    * `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`：无需跳转设置菜单，直接弹出系统对话框请求将当前应用加入电池优化豁免名单（Google Play 政策明确禁止核心功能未受 Doze/App Standby 实质破坏的应用直接请求豁免，且能使用 Firebase Cloud Messaging `RemoteNotification` 唤醒的应用原则上属于“不可接受的豁免用例”）。
    * `ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS`：跳转至系统 `Settings > Battery > Battery Optimization` 列表页。
    * `isIgnoringBatteryOptimizations()`：应用在运行时主动查询自身是否仍处于免电池优化白名单中。
  * **系统限制与调试验证命令（官方测试基准）**：
    ```bash
    # 强制设备进入及退出 Doze 空闲模式
    $ adb shell dumpsys deviceidle force-idle
    $ adb shell dumpsys deviceidle unforce
    $ adb shell dumpsys battery reset

    # 强制指定包名进入及退出 App Standby 模式
    $ adb shell dumpsys battery unplug
    $ adb shell am set-inactive <packageName> true
    $ adb shell am set-inactive <packageName> false
    $ adb shell am get-inactive <packageName>
    ```
  * **合规豁免边界对照**：官方文档明确指出，使用 FCM `RemoteNotification` 即可满足即时消息/聊天/通话唤醒需求的应用（`Can use FCM? = Yes`）**不满足**使用 `ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 的合规条件；仅当因技术依赖无法使用 FCM 且 Doze/App Standby 会破坏核心功能时才允许申请豁免。恶意软件常伪装为“安全防护/即时通讯/自动化工具”等名义滥用该 Intent 接口，并常在启动初期与无障碍服务、通知监听、悬浮窗权限叠加索取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Optimize for Doze and App Standby | App quality - Android Developers](https://developer.android.com/training/monitoring-device-state/doze-standby)
