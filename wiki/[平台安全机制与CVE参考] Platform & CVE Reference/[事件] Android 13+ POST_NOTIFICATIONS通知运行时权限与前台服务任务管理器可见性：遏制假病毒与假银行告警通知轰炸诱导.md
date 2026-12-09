# [事件] Android 13+ POST_NOTIFICATIONS通知运行时权限与前台服务任务管理器可见性：遏制假病毒与假银行告警通知轰炸诱导

* **攻击类型**：高危权限诱导 · 通知运行时权限（`POST_NOTIFICATIONS`）滥用、备份恢复预授权边界与免权限通知豁免（`Notification.CallStyle`）滥用机制基线
* **活跃时间与地区**：Android 13（API level 33）及更高版本发布至今（文档同步核验至 2026-12，并涵盖至 Android 16 / API level 36 演进说明） · 全球 · 适用于所有搭载 Android 13+ 的移动设备与 Jetpack Compose / 原生应用生态
* **涉事软件与样本**：Android 13+（API level 33+）系统权限框架；涉及权限与系统组件 `android.permission.POST_NOTIFICATIONS`、`MANAGE_OWN_CALLS`、`ConnectionService`、`registerPhoneAccount()`、`Notification.CallStyle`、`ActivityResultContracts.RequestPermission()`、`shouldShowRequestPermissionRationale()`、`areNotificationsEnabled()`、`Task Manager`（系统任务管理器）、Foreground Services（FGS）；无单独披露恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用安装与默认静默 / 备份恢复自动预授权边界

* **行为序列与强迫交互**：
  1. 在 Android 13（API level 33）及更高版本设备上进行全新安装时，所有应用默认关闭通知发送权限，必须显式请求 `android.permission.POST_NOTIFICATIONS` 危险权限并获用户批准后才可发送非豁免通知。
  2. 若应用通过系统“备份与恢复（backup and restore）”功能从运行 Android 12L（API level 32）或更低版本的旧设备迁移至 Android 13+ 新设备，且用户在旧设备上未显式禁用该应用通知并已存在通知渠道（notification channel），系统会将其视为“已有应用（existing app）”并**自动预授权** `POST_NOTIFICATIONS`，应用无需弹窗即可直接发送通知。
  3. 对于目标 SDK（`targetSdkVersion`）仍停留在 Android 12L 或更低版本的新装应用，系统会在应用创建通知渠道后首次启动 Activity（如单 Activity 架构中的 `MainActivity`）时自动弹出权限请求框；若用户点击一次“Don't allow”，应用在未卸载重装或升级至目标 Android 13+ 前将无法再次弹窗请求。
  4. 对于目标 SDK 为 Android 13 或更高版本的应用，开发者可完全自主控制权限弹窗的展示时机（例如结合 `rememberLauncherForActivityResult()` 在用户交互后触发，或在 `shouldShowRequestPermissionRationale()` 返回 `true` 时先展示 `"Get notified!"` 引导说明页）。
* **真实诱骗原话 / 界面文案**：原文为 Android Developers 官方权限规范文档，未披露具体施害方诱骗话术。（系统标准权限弹窗与官方建议 UI 按钮文案为 `"Allow"`、`"Don't allow"`、`"Get notified!"` 及 `"Enable Notifications"`。）

#### 阶段 2：运行时权限弹窗交互与“Allow / Don't allow / 划掉”状态分支

* **行为序列与强迫交互**：
  1. 当应用通过 `Manifest.permission.POST_NOTIFICATIONS` 拉起系统运行时权限对话框后，用户面临三种操作分支：选择允许（`Allow`）、选择不允许（`Don't allow`）或直接划掉对话框（Swipe away）。
  2. **分支 A（用户点击 `Allow`）**：应用获得全量通知渠道（notification channels）的发送能力，同时前台服务（Foreground Services, FGS）相关的常驻通知也会正常显示在系统通知抽屉（notification drawer）中；低信誉或恶意应用一旦在此阶段诱导用户点击允许，即可高频推送各类告警或欺诈横幅。
  3. **分支 B（用户点击 `Don't allow`）**：除特定系统豁免角色外，应用所有通知渠道均被阻断，效果等同于用户在系统设置中手动关闭该应用全部通知。
  4. **分支 C（用户直接划掉对话框）**：既不选择允许也不选择拒绝时，通知权限状态保持不变。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

#### 阶段 3：拒权后的前台服务任务管理器暴露与特定通知豁免绕过面

* **行为序列与强迫交互**：
  1. **前台服务（FGS）不依赖通知权限但暴露于任务管理器**：应用启动前台服务本身**无需**事先申请或获批 `POST_NOTIFICATIONS` 权限（仍须在启动 FGS 时按旧版要求附带一个通知对象）。
  2. 当用户拒绝 `POST_NOTIFICATIONS` 时，该前台服务的通知不会出现在通知抽屉中，但仍会作为常驻运行状态暴露在系统**任务管理器（Task Manager）**内，使用户得以察觉后台驻留服务。
  3. **免权限通知豁免面**：两类通知不受 `POST_NOTIFICATIONS` 限制——其一为媒体会话通知（Media sessions）；其二为配置了“自管理通话（self-manage phone calls）”的应用使用 `Notification.CallStyle` 样式发送的通话类通知（前提是声明 `MANAGE_OWN_CALLS` 权限、实现 `ConnectionService` 接口并调用 `registerPhoneAccount()` 向设备电信服务注册）。攻击者可借此类豁免样式在不具备常规通知权限的情况下触发高优先级通话态界面提示。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

#### 阶段 4：权限滥用审计、每日发送量可见性与随时撤权处置

* **行为序列与强迫交互**：
  1. 应用发送通知前应通过 `areNotificationsEnabled()` 检查通知权限状态（Android 16 / API level 36 及以上发送 Live Update 通知还需检查 promotion permission）。
  2. 在系统设置中，用户可直观查看各应用每日发送的通知数量，并可随时撤销（revoke）已授予的 `POST_NOTIFICATIONS` 权限；结合 Task Manager 中的前台服务可见性，用户与端侧防护组件可定位高频弹窗骚扰或静默运行的可疑应用并切断其通知触达通道。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **Manifest 权限声明（Android 13+ 目标应用必须显式声明）**：
```xml
<manifest ...>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <application ...>
        ...
    </application>
</manifest>
```

* **Jetpack Compose 运行时权限请求实现（基于 `ActivityResultContracts.RequestPermission`）**：
```kotlin
val context = LocalContext.current
val permissionLauncher = rememberLauncherForActivityResult(
    ActivityResultContracts.RequestPermission()
) { isGranted ->
    if (isGranted) {
        // Permission granted, you can now send notifications.
    } else {
        // Permission denied, handle accordingly.
    }
}

// ... in your UI ...
Button(onClick = {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
        permissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
    }
}) {
    Text("Enable Notifications")
}
```

* **自管理通话免 `POST_NOTIFICATIONS` 权限豁免三要素**：
  * 声明 `MANAGE_OWN_CALLS` 权限；
  * 实现 `ConnectionService` 接口；
  * 调用 `registerPhoneAccount()` 向系统电信管理框架注册账号，之后即可免 `POST_NOTIFICATIONS` 权限发送 `Notification.CallStyle` 通知。

* **ADB 权限状态与升级迁移测试命令（官方模拟序列）**：
```bash
# 模拟 Android 13+ 全新安装默认未授权状态
adb shell pm revoke PACKAGE_NAME android.permission.POST_NOTIFICATIONS
adb shell pm clear-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-set
adb shell pm clear-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-fixed

# 模拟从 Android 12L 保留通知权限并升级至 Android 13+ 的自动预授权状态
adb shell pm grant PACKAGE_NAME android.permission.POST_NOTIFICATIONS
adb shell pm set-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-set
adb shell pm clear-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-fixed

# 模拟在 Android 12L 手动关闭通知后升级至 Android 13+ 的持久化拒绝状态
adb shell pm revoke PACKAGE_NAME android.permission.POST_NOTIFICATIONS
adb shell pm set-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-set
adb shell pm clear-permission-flags PACKAGE_NAME \
  android.permission.POST_NOTIFICATIONS user-fixed
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Notification runtime permission | Jetpack Compose - Android Developers](https://developer.android.com/develop/ui/compose/notifications/notification-permission)
