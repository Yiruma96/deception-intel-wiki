# [事件] Android 14官方行为变更规范强制MediaProjection逐次录屏授权、收回默认全屏Intent（USE_FULL_SCREEN_INTENT）并拦截隐式Intent越权

* **攻击类型**：高危权限诱导与隐蔽控屏/弹窗劫持对抗 · `MediaProjection` 令牌复用阻断、锁屏全屏通知权限回收（`USE_FULL_SCREEN_INTENT`）、隐式/可变 `PendingIntent` 劫持拦截及动态代码加载只读化（Android 14 目标 API 34+ 行为变更）
* **活跃时间与地区**：随 Android 14（API level 34）正式施行；其中 Google Play 针对非通话/闹钟类应用默认收回 `USE_FULL_SCREEN_INTENT` 权限的政策强制截止日期为 **2024 年 5 月 31 日** · 全球范围 Android 生态
* **涉事软件与样本**：重点遏制依赖一次性录屏授权令牌长期静默偷录、利用锁屏全屏通知强弹勒索/钓鱼覆盖窗、劫持内部隐式 Intent 或在可写目录热加载恶意 DEX/JAR 的 Android 远控/VNC/金融木马；涉及关键系统组件与权限包括 `MediaProjection`、`MediaProjectionManager#createScreenCaptureIntent`、`USE_FULL_SCREEN_INTENT`、`ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT`、`PendingIntent`、`PathClassLoader`、`READ_MEDIA_VISUAL_USER_SELECTED` 及 `BIND_ALLOW_ACTIVITY_STARTS`；未关联单一具体恶意家族或本地样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Android 14 之前恶意软件的持久录屏、锁屏强弹与 Intent 劫持手法

* **行为序列与强迫交互**：
  1. **持久复用录屏令牌**：在早期 Android 版本中，恶意屏幕共享或 VNC 远控木马仅需通过社会工程学诱骗受害者同意一次 `MediaProjection` 录屏弹窗，即可缓存 `createScreenCaptureIntent()` 返回的 `Intent` 或在同一个 `MediaProjection` 实例上反复调用 `createVirtualDisplay()`，实现长期后台静默重启录屏而不再触发系统同意框。
  2. **锁屏态全屏钓鱼与勒索强弹**：自 Android 11（API level 30）起，任何应用只要在 `AndroidManifest.xml` 中声明 `USE_FULL_SCREEN_INTENT` 权限，即可在安装时自动获批并通过 `Notification.Builder.setFullScreenIntent()` 在设备锁屏状态下直接弹出全屏界面，部分勒索软件、广告软件与钓鱼木马借此强占锁屏视觉进行欺诈引导。
  3. **隐式 Intent 截获与动态载荷篡改**：部分应用向内部未导出组件发送隐式 Intent 或创建未指定组件/包名的可变 `PendingIntent`，导致同机恶意应用可注册匹配的 Intent Filter 拦截内部通信；同时，攻击者常利用可写动态加载文件（DEX/JAR/APK）实施代码注入或二次释放篡改，并借后台静默启动 Activity 干扰用户操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 14（API 34+）系统级权限回收与逐次会话强约束

* **行为序列与强迫交互**：
  1. **强制 `MediaProjection` 逐次授权**：针对目标为 Android 14（API level 34）或更高的应用，系统将单次捕获会话严格绑定为对 `MediaProjection#createVirtualDisplay` 的单次调用且每个 `MediaProjection` 实例仅限使用一次。若应用缓存 `createScreenCaptureIntent()` 返回的 `Intent` 并多次传入 `MediaProjectionManager#getMediaProjection()`，或在同一 `MediaProjection` 实例上多次调用 `createVirtualDisplay()`，系统直接抛出 `SecurityException`；同时必须注册 `Callback#onStop`（否则抛 `IllegalStateException`），配置变更仅能通过 `VirtualDisplay#resize` 与 `VirtualDisplay#setSurface` 更新，迫使每次新建录屏会话前必须重新弹出系统同意框。
  2. **收回默认全屏 Intent 权限**：自 Android 14 起，允许默认使用 `USE_FULL_SCREEN_INTENT` 的应用严格限定为仅提供「来电通话（calling）」与「闹钟（alarms）」功能的应用；Google Play 商店自 **2024 年 5 月 31 日** 起对不符合该画像的应用默认收回 `USE_FULL_SCREEN_INTENT` 权限（仅在用户升级至 Android 14 前已预装的应用保留启用状态，且用户可手动开关）。非通话/闹钟应用必须先调用 `NotificationManager.canUseFullScreenIntent` 检测权限状态，若未获批则需通过 `ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT` 拉起系统设置页由用户手动授权。
  3. **封堵隐式/可变 PendingIntent 与后台启动**：目标为 API 34+ 的应用，隐式 Intent 仅投递给已导出（exported）组件（向 `android:exported="false"` 组件发送隐式 Intent 将抛出 `ActivityNotFoundException`），且禁止创建未指定组件或包名的可变 `PendingIntent`（直接抛异常）；同时，调用 `PendingIntent#send()` 或 `bindService()` 向后台传递前台启动 Activity 特权时，必须显式传入 `MODE_BACKGROUND_ACTIVITY_START_ALLOWED` 或 `BIND_ALLOW_ACTIVITY_STARTS` 选项；此外 `TileService#startActivityAndCollapse(Intent)` 已废弃并直接抛异常，须改用 `PendingIntent` 重载。
  4. **收紧动态加载、广播导出、Zip 路径与媒体存储权限**：动态加载（DCL）的 DEX/JAR/APK 文件必须设为只读否则抛异常；运行时通过 `registerReceiver` 注册的非纯系统广播接收器必须显式声明 `RECEIVER_EXPORTED` 或 `RECEIVER_NOT_EXPORTED`；`ZipFile`/`ZipInputStream.getNextEntry()` 遇到含 `".."` 或以 `"/"` 开头的条目直接抛出 `ZipException` 拦截路径穿越；照片与视频访问引入「选定照片访问（Selected Photos Access）」机制及 `READ_MEDIA_VISUAL_USER_SELECTED` 权限，避免诱导授予全盘存储权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：攻击者对抗新规的叠加无障碍与设置页二次诱导

* **行为序列与强迫交互**：
  1. 在 `MediaProjection` 无法再缓存令牌复用、每次录屏都必须弹框的约束下，远控木马为维持跨会话持续窥屏，被迫在受害者端叠加滥用无障碍服务（`AccessibilityService`）自动点击系统录屏确认窗上的确认按钮，或在用户锁屏/后台切换导致录屏中断后频繁重新拉起确认界面诱导反复点击。
  2. 在 `USE_FULL_SCREEN_INTENT` 默认授权被回收后，试图继续实施全屏锁屏弹出或强制提醒的恶意应用，需诱导用户手动跳转 `ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT` 系统设置页开启全屏通知权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 由于每次录屏会话均重新触发系统同意弹窗且非通话/闹钟应用的默认全屏通知被收回，攻击者被迫叠加无障碍自动点击「立即开始」确认按钮，或引导用户手动进入全屏通知设置页重新授权。

#### 阶段 4：系统异常处理与高危绕过特征暴露

* **行为序列与强迫交互**：
  1. 未适配新规或试图硬闯限制的载荷会在运行时触发一系列高信噪比系统异常：`SecurityException`（`MediaProjection` 复用或 `JobScheduler` 未声明 `ACCESS_NETWORK_STATE`）、`IllegalStateException`（未注册 `Callback#onStop`）、`ActivityNotFoundException`（隐式 Intent 投递非导出组件）或 `ZipException`（路径穿越）。
  2. 在端侧行为检测层面，非会议/录屏工具高频重复拉起 `createScreenCaptureIntent()`、配合无障碍服务自动确认录屏弹窗，或普通工具应用频繁跳转 `ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT` 索取锁屏全屏弹出权，构成明确的端侧权限诱导与控屏对抗特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `MediaProjection` 单次会话强约束与回调校验（API 34+）**
  * 以下两种场景均会导致 `MediaProjection#createVirtualDisplay` 直接抛出 `SecurityException`：
    1. 缓存 `MediaProjectionManager#createScreenCaptureIntent` 返回的 `Intent`，并多次传入 `MediaProjectionManager#getMediaProjection`。
    2. 在同一 `MediaProjection` 实例上多次调用 `MediaProjection#createVirtualDisplay`。
  * 配置变更（如横竖屏旋转、分辨率变化）必须沿用既有 `MediaProjection` 实例调用 `VirtualDisplay#resize` 与 `VirtualDisplay#setSurface`；且调用 `createVirtualDisplay` 前必须注册 `Callback#onStop` 释放 `VirtualDisplay` 和 `Surface`，未注册将抛出 `IllegalStateException`。
* **2. 隐式 Intent 越权阻断与显式修复规范**
  * 当组件在 `AndroidManifest.xml` 中声明为非导出（`android:exported="false"`）时：
```xml
<activity
    android:name=".AppActivity"
    android:exported="false">
    <intent-filter>
        <action android:name="com.example.action.APP_ACTION" />
        <category android:name="android.intent.category.DEFAULT" />
    </intent-filter>
</activity>
```
  * 在目标 API 34+ 下，直接通过隐式 Intent 启动将抛出 `ActivityNotFoundException`，必须显式绑定包名：
```kotlin
// Throws an ActivityNotFoundException exception when targeting Android 14.
context.startActivity(Intent("com.example.action.APP_ACTION"))

// This makes the intent explicit.
val explicitIntent = Intent("com.example.action.APP_ACTION")
explicitIntent.apply {
    package = context.packageName
}
context.startActivity(explicitIntent)
```
* **3. 安全动态代码加载（Safer DCL）只读文件校验**
  * 所有动态加载的 DEX、JAR 或 APK 文件必须在打开输出流写入前标记为只读，防止竞争条件与运行时代码注入篡改，否则系统抛出异常：
```kotlin
val jar = File("DYNAMICALLY_LOADED_FILE.jar")
val os = FileOutputStream(jar)
os.use {
    // Set the file to read-only first to prevent race conditions
    jar.setReadOnly()
    // Then write the actual file content
}
val cl = PathClassLoader(jar, parentClassLoader)
```
* **4. 其他关键系统安全硬约束接口**
  * **全屏通知自检与引导接口**：`NotificationManager.canUseFullScreenIntent` 检查权限；未获批时可拉起 `ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT` 设置页。
  * **Zip 路径穿越防护**：`ZipFile(String)` 与 `ZipInputStream.getNextEntry()` 遇到包含 `".."` 或以 `"/"` 开头的条目名抛出 `ZipException`（可通过 `dalvik.system.ZipPathValidator.clearCallback()` 显式关闭，审计中若见该调用需高度警惕）。
  * **后台 Activity 启动显式授权**：`ActivityOptions.setPendingIntentBackgroundActivityStartMode(MODE_BACKGROUND_ACTIVITY_START_ALLOWED)` 与 `bindService()` 的 `BIND_ALLOW_ACTIVITY_STARTS` 标志。
  * **部分照片/视频访问与蓝牙强制校验**：引入 `READ_MEDIA_VISUAL_USER_SELECTED`；`BluetoothAdapter.getProfileConnectionState()` 强制要求声明并获授 `BLUETOOTH_CONNECT` 权限；`JobScheduler` 使用 `setRequiredNetworkType`/`setRequiredNetwork` 必须声明 `ACCESS_NETWORK_STATE`（否则抛 `SecurityException`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: Apps targeting Android 14 or higher - Android Developers](https://developer.android.com/about/versions/14/behavior-changes-14)
