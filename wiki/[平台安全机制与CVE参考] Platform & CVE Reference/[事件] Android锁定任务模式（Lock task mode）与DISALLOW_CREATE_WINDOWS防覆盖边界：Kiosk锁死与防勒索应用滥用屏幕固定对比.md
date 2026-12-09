# [事件] Android锁定任务模式（Lock task mode）与DISALLOW_CREATE_WINDOWS防覆盖边界：Kiosk锁死与防勒索应用滥用屏幕固定对比

* **攻击类型**：高危权限诱导与屏幕独占控制机制 · 锁定任务模式（Lock task mode）DPC 白名单隔离边界、全界面接管（含屏蔽关机菜单与悬浮窗）及普通应用“固定屏幕（Screen pinning）”区分
* **活跃时间与地区**：Android 5.0（API 级别 21）引入、Android 6.0 / 8.0 / 9.0（API 级别 28）持续演进 · 全球 · 面向专用设备（Dedicated Devices / Kiosk）与企业移动管理（EMM / DPC）体系的系统级机制规范；明确界定 Android 5.0/5.1 移除白名单不停止锁定任务模式、Android 6.0+ 移除即恢复及 Android 9.0+ 新增细粒度系统界面开关与未列入白名单应用仅能触发可退出“固定屏幕”的权限边界
* **涉事软件与样本**：
  * **系统管理接口与策略实体**：设备政策控制器（DPC / Device Owner）、`DevicePolicyManager`、`ActivityOptions`、`DeviceAdminReceiver`、`ActivityManager`、`KeyguardManager`、`UserManager`
  * **核心示例包名与声明**：`com.example.kiosk`、`com.example.player`、`<activity android:name=".MainActivity" android:lockTaskMode="if_whitelisted">`
  * **关键控制标志与用户限制**：`LOCK_TASK_FEATURE_NONE`、`LOCK_TASK_FEATURE_HOME`、`LOCK_TASK_FEATURE_OVERVIEW`、`LOCK_TASK_FEATURE_GLOBAL_ACTIONS`、`LOCK_TASK_FEATURE_NOTIFICATIONS`、`LOCK_TASK_FEATURE_SYSTEM_INFO`、`LOCK_TASK_FEATURE_KEYGUARD`、`UserManager.DISALLOW_CREATE_WINDOWS`、`ActivityManager.LOCK_TASK_MODE_LOCKED`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限分水岭——普通应用调用 `startLockTask()` 与 DPC 白名单准入差异

* **行为序列与强迫交互**：
  1. 根据 Android Enterprise 官方机制，普通未获设备政策控制器（DPC）许可名单授权的应用若在生命周期（如 `onResume()`）中调用 `Activity.startLockTask()`，系统会检查 `dpm.isLockTaskPermitted(packageName)`：因不在许可名单内，系统**不会**进入不可退出的“锁定任务模式”，而是仅降级进入**固定屏幕（Screen pinning）**模式。
  2. 在“固定屏幕”模式下，虽然应用界面呈沉浸式锁定显示，但设备用户**随时可以通过系统操作退出该模式**；且非白名单应用在 Android 9.0 前后均无法强制剥夺系统退出路径。
  3. 相反，真正的“锁定任务模式（Lock task mode）”仅对已被 DPC 通过 `DevicePolicyManager.setLockTaskPackages(adminName, APP_PACKAGES)` 列入许可名单的应用开放（支持 Android 5.0+ 全托管式设备、Android 8.0+ 关联次要用户及 Android 9.0+ 次要用户）；在 Android 9.0（API 28）及以上版本中，DPC 更可通过 `ActivityOptions.setLockTaskEnabled(true)` 直接将任意已授权应用的 Activity 拉入锁定任务模式，无需该应用自身主动适配。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全系统导航与电源关机控制面剥夺（`LOCK_TASK_FEATURE_NONE`）

* **行为序列与强迫交互**：
  1. 一旦设备受 DPC 管控且指定应用进入锁定任务模式，默认状态下系统界面将被全面收紧：状态栏清空并隐藏通知与系统信息、“主页（Home）”和“概览（Overview）”导航按钮隐藏、其他应用无法启动新 Activity（已列入许可名单的应用任务除外），且设备锁屏（若已设置）处于停用状态。
  2. 在 Android 9.0 及更高版本中，DPC 可通过 `DevicePolicyManager.setLockTaskFeatures(adminName, flags)` 进一步精细裁剪或彻底禁用系统界面功能；凡未包含在 `flags` 参数中的功能均被系统停用，而传入 `LOCK_TASK_FEATURE_NONE` 则直接禁用全部系统界面功能。
  3. 尤为关键的是电源菜单边界：当 `LOCK_TASK_FEATURE_GLOBAL_ACTIONS`（长按电源按钮弹出的全局操作对话框）未在 `setLockTaskFeatures()` 中启用时，**用户通常无法将设备关机**；同样，未启用 `LOCK_TASK_FEATURE_HOME`、`LOCK_TASK_FEATURE_OVERVIEW` 与 `LOCK_TASK_FEATURE_NOTIFICATIONS` 时，用户既无法返回桌面或切换最近任务，也无法查看状态栏、浮动通知或展开通知栏。
  4. 因此，若恶意软件以“自助服务终端”或“迷你 DPC”形式骗取设备管理/Device Owner 控制权并把自己列入 `setLockTaskPackages` 白名单，即可合法调用 `LOCK_TASK_FEATURE_NONE` 将受害者锁死在单一界面内，令其既无法返回主屏幕、无法收看告警通知，甚至无法通过长按电源键正常关机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`DISALLOW_CREATE_WINDOWS` 叠加层隔离与状态防逃逸边界

* **行为序列与强迫交互**：
  1. 当应用处于锁定任务模式运行时，其他第三方应用或后台服务原本仍可能创建新窗口或悬浮叠加层（Overlay），并由 Android 显示在当前锁定任务应用的前端界面之上（用于向操作设备的人员弹出提示或遮挡劫持）。
  2. 为彻底阻断外部窗口覆盖与界面劫持，合法的金融/自助终端 DPC 会在 `DeviceAdminReceiver.onLockTaskModeEntering()` 回调触发时立即调用 `dpm.addUserRestriction(admin, UserManager.DISALLOW_CREATE_WINDOWS)`，系统层面屏蔽其他应用和后台服务在前端创建任何新窗口或悬浮窗。
  3. 从反面视角看，若恶意的迷你 DPC 同样在进入锁定任务模式后施加 `DISALLOW_CREATE_WINDOWS`，系统内任何安全软件的告警悬浮窗、防诈提示弹窗或辅助退出工具窗口均会被底层直接拦截，无法浮现于恶意锁屏之上；仅当 DPC 主动调用 `setLockTaskPackages()` 将应用移出许可名单（Android 6.0+ 生效，Android 5.0/5.1 移除白名单并不会终止已运行的锁定任务模式，须由应用自身调用 `Activity.stopLockTask()`）时，设备方能退出锁定状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

Android Enterprise 官方文档披露的锁定任务模式白名单授权、界面功能剥夺及防悬浮窗覆盖核心 API 实现如下：

1. **DPC 将应用列入锁定任务白名单（`setLockTaskPackages`）**：
   ```kotlin
   private val KIOSK_PACKAGE = "com.example.kiosk"
   private val PLAYER_PACKAGE = "com.example.player"
   private val APP_PACKAGES = arrayOf(KIOSK_PACKAGE, PLAYER_PACKAGE)

   val dpm = context.getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
   val adminName = getComponentName(context)
   dpm.setLockTaskPackages(adminName, APP_PACKAGES)
   ```
2. **Android 9.0+ 从外部直接拉起进入锁定任务模式 & 旧版自检调用 `startLockTask()`**：
   ```kotlin
   // Android 9.0+ DPC 强拉目标应用进入锁定任务模式
   val options = ActivityOptions.makeBasic()
   options.setLockTaskEnabled(true)
   val launchIntent = packageManager.getLaunchIntentForPackage(KIOSK_PACKAGE)
   if (launchIntent != null) {
       context.startActivity(launchIntent, options.toBundle())
   }
   ```
   ```kotlin
   // 非白名单应用调用 startLockTask() 仅会退化为可退出的屏幕固定（Screen pinning）
   override fun onResume() {
       super.onResume()
       if (dpm.isLockTaskPermitted(context.packageName)) {
           activity.startLockTask()
       } else {
           // Because the package isn't allowlisted, calling startLockTask() here
           // would put the activity into screen pinning mode.
       }
   }
   ```
   * 清单声明方式：`<activity android:name=".MainActivity" android:lockTaskMode="if_whitelisted">`；需配合 `KeyguardManager` 避免在设备锁屏未解锁前启动导致用户无法解锁。
3. **系统界面与关机菜单控制（`setLockTaskFeatures`）**：
   * 可配置标志位涵盖：`LOCK_TASK_FEATURE_HOME`（主页键）、`LOCK_TASK_FEATURE_OVERVIEW`（最近任务，依赖主页键）、`LOCK_TASK_FEATURE_GLOBAL_ACTIONS`（长按电源全局操作/关机对话框，未包含则通常无法关机）、`LOCK_TASK_FEATURE_NOTIFICATIONS`（通知与状态栏展开，依赖主页键）、`LOCK_TASK_FEATURE_SYSTEM_INFO`（状态栏电量/连接等）、`LOCK_TASK_FEATURE_KEYGUARD`（锁屏）、`LOCK_TASK_FEATURE_NONE`（全部停用）。
   ```kotlin
   dpm.setLockTaskFeatures(
       adminName,
       DevicePolicyManager.LOCK_TASK_FEATURE_HOME or
       DevicePolicyManager.LOCK_TASK_FEATURE_OVERVIEW
   )
   ```
4. **进入锁定态时屏蔽所有第三方窗口与悬浮覆盖层（`DISALLOW_CREATE_WINDOWS`）**：
   ```kotlin
   override fun onLockTaskModeEntering(context: Context, intent: Intent) {
       val dpm = getManager(context)
       val admin = getWho(context)
       dpm.addUserRestriction(admin, UserManager.DISALLOW_CREATE_WINDOWS)
   }
   ```
   * 应用可通过 `ActivityManager.getLockTaskModeState() == ActivityManager.LOCK_TASK_MODE_LOCKED`（API 23+）精确区分真正的 DPC 锁定任务模式与普通屏幕固定模式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [锁定任务模式 | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/lock-task-mode?hl=zh-cn)
