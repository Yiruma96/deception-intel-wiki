# [事件] Android动态广播接收器隔离规范（RECEIVER_NOT_EXPORTED与RECEIVER_EXPORTED分区，2026-12更新）：防跨应用广播伪造与隐蔽指令触发

* **攻击类型**：高危权限诱导 · Android 广播接收器导出隔离规范（动态注册 `RECEIVER_NOT_EXPORTED` / `RECEIVER_EXPORTED` 分区、静态 `<receiver>` `android:exported` 隔离、权限与包名限定防跨应用伪造与信息泄露）
* **活跃时间与地区**：涵盖 Android 4.0（API 14）、Android 7.0（API 24）、Android 8.0（API 26）、Android 9（API 28）、Android 14、Android 16 及 Android 17 QPR2 的平台演进要求（文档抓取校验日期 2026-12-08） · 全球 Android 生态 · 官方开发者安全规范文档（未披露具体案件发案数或涉案金额）
* **涉事软件与样本**：Android `BroadcastReceiver`、AndroidX Core (`androidx.core:core:1.19.1` / `core-ktx:1.19.1`)、`ContextCompat.registerReceiver()`、`ContextCompat.RECEIVER_EXPORTED`、`ContextCompat.RECEIVER_NOT_EXPORTED`、`sendBroadcast()`、`sendOrderedBroadcast()`、`Intent.setPackage()`、`BroadcastReceiver.goAsync()`；示例 Action `com.example.snippets.ACTION_UPDATE_DATA`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：广播暴露面与跨应用风险成因

* **行为序列与强迫交互**：
  1. Android 广播机制作为跨进程通信（IPC）发布-订阅通道，允许系统与应用之间在常规用户界面流之外异步投递消息。
  2. 原文 Security considerations 明确指出两类核心威胁：
     * **接收端风险（伪造广播注入）**：当应用注册接收器时，设备上的任何其他应用都可能向该接收器发送潜在恶意的广播；特别是导出广播接收器后，其他应用可向目标应用投递未受保护的广播。同时，广播 Action 名称处于全局命名空间中，若未使用己方拥有的包名命名空间，还会与其他应用产生冲突或被截获/冒充。
     * **发送端风险（隐式广播数据泄露）**：若应用使用隐式 Intent 发送包含敏感信息的广播，设备上任何注册接收该广播的应用均可直接读取其中的数据。
     * **界面劫持与体验破坏风险**：文档明确禁止从 `BroadcastReceiver` 中启动 Activity，否则在存在多个接收器或后台触发时会造成极度突兀的界面跳转。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方广播通信机制与安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 2：动态注册接收器的导出分区隔离（`RECEIVER_EXPORTED` vs `RECEIVER_NOT_EXPORTED`）

* **行为序列与强迫交互**：
  1. 使用上下文动态注册（`ContextCompat.registerReceiver()`，依赖 AndroidX Core 1.9.0+）时，开发者必须显式选择接收器是否对设备上其他应用可见：
     * **仅限本应用内部广播与常规系统广播**：标志位设为 `ContextCompat.RECEIVER_NOT_EXPORTED`。此类接收器可接收部分系统广播与本应用自身发出的广播，但会拒绝来自其他应用（以及不运行在系统唯一进程 ID 下的高特权框架应用，如蓝牙和电话组件）的广播，从而防止外部应用向内部接收器注入伪造广播。
     * **需监听外部应用或高特权系统组件广播**：标志位设为 `ContextCompat.RECEIVER_EXPORTED`（即便监听的是同一开发者名下的其他应用，也必须使用该标志）。
  2. 若应用同时监听多类广播，其中部分需接收外部/高特权系统广播、另一部分仅用于内部通知，文档要求**必须将两类广播拆分注册到不同的 `BroadcastReceiver` 实例中**，分别施加 `RECEIVER_EXPORTED` 与 `RECEIVER_NOT_EXPORTED`，禁止混用同一接收器导致内部接口暴露。
  3. 同时应尽可能缩小生命周期作用域（优先在 `LifecycleResumeEffect` / `onResume`-`onPause`、`LifecycleStartEffect` / `onStart`-`onStop` 或 `DisposableEffect` 中注册并及时 `unregisterReceiver()`），避免内存泄漏与扩大暴露窗口。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方广播通信机制与安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 3：静态清单接收器隔离、权限校验与定向投递防线

* **行为序列与强迫交互**：
  1. 对于清单声明的接收器（`<receiver>`），自 Android 8.0（API 26）起已禁止接收大多数隐式广播（仅少数豁免广播除外，Android 7.0+ 也移除了 `ACTION_NEW_PICTURE`/`ACTION_NEW_VIDEO` 并要求 `CONNECTIVITY_ACTION` 必须动态注册）；若静态接收器无需接收系统或外部应用广播，必须在 Manifest 中显式设置 `android:exported="false"`。
  2. 为限制谁能向导出接收器发送广播或谁能读取发出广播，官方文档给出三项强制约束机制：
     * **发送侧限权**：调用 `sendBroadcast(intent, permission)` 或 `sendOrderedBroadcast(...)` 指定权限字符串，仅清单声明 `<uses-permission>`（危险权限还需获用户授予）的接收方可收到；使用 `<permission>` 自定义权限时，定义方应用必须先于使用方安装。
     * **发送侧定包**：Android 4.0（API 14）+ 通过 `intent.setPackage("com.example.snippets")` 将广播投递范围严格限定到指定包名应用。
     * **接收侧验权**：在 `<receiver android:permission="...">` 或 `ContextCompat.registerReceiver(..., permission, null, receiverFlags)` 中声明权限要求，仅持有并获授对应权限的发送方才能向该接收器投递 Intent。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方广播通信机制与安全规范文档，未披露具体攻击者诱骗话术。

#### 阶段 4：跨版本广播优先级收窄与同进程广播替代

* **行为序列与强迫交互**：
  1. **Android 16 优先级隔离**：自 Android 16 起，不再保证跨不同进程的 `android:priority` 或 `IntentFilter.setPriority()` 投递顺序；优先级仅在同一应用进程内生效，且自动限制在 `(SYSTEM_LOW_PRIORITY + 1, SYSTEM_HIGH_PRIORITY - 1)` 区间内，仅系统组件可设置极值。
  2. **Android 9 与 Android 14 隐私与性能约束**：Android 9（API 28）+ 的 `NETWORK_STATE_CHANGED_ACTION` 广播不再携带位置或个人可识别数据，Wi-Fi 广播不再附带 SSID、BSSID、连接信息或扫描结果；Android 14 对处于缓存态（cached state）应用的低优先级系统广播（如 `ACTION_SCREEN_ON`）延迟投递。
  3. **禁止滥用同进程自广播（Self-broadcast）**：文档强烈反对进程内组件间（Activity、Fragment、Service 等）或定时任务回调中发送自广播（即便 Android 17 QPR2+ 优化了主线程直接派发且不提升进程优先级、无法阻止缓存进程被冻结），应改用 Kotlin `SharedFlow` / `StateFlow`、共享 `ViewModel` 或直接接口回调；长耗时任务应使用 `goAsync()`（仍须在 10 秒内完成）或 `JobScheduler` / `WorkManager`。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方广播通信机制与安全规范文档，未披露具体攻击者诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

Android Developers《Broadcasts overview》规范给出的动态接收器分区注册、权限限制与定包发送标准代码模板如下：

* **动态广播接收器导出分区标志选择与注册（Kotlin / Java）**：
```kotlin
val listenToBroadcastsFromOtherApps = false
val receiverFlags = if (listenToBroadcastsFromOtherApps) {
    ContextCompat.RECEIVER_EXPORTED
} else {
    ContextCompat.RECEIVER_NOT_EXPORTED
}

ContextCompat.registerReceiver(context, myBroadcastReceiver, filter, receiverFlags)
```
```java
boolean listenToBroadcastsFromOtherApps = false;
int receiverFlags = listenToBroadcastsFromOtherApps
        ? ContextCompat.RECEIVER_EXPORTED
        : ContextCompat.RECEIVER_NOT_EXPORTED;

ContextCompat.registerReceiver(context, myBroadcastReceiver, filter, receiverFlags);
```

* **带发送方权限校验的清单与动态接收器配置**：
```xml
<!-- 若不监听系统或其他应用广播，设 android:exported="false" -->
<receiver
    android:name=".MyBroadcastReceiverWithPermission"
    android:permission="android.permission.ACCESS_COARSE_LOCATION"
    android:exported="true">
    <intent-filter>
        <action android:name="com.example.snippets.ACTION_UPDATE_DATA" />
    </intent-filter>
</receiver>
```
```kotlin
ContextCompat.registerReceiver(
    context,
    myBroadcastReceiver,
    filter,
    android.Manifest.permission.ACCESS_COARSE_LOCATION,
    null, // scheduler that defines thread, null means run on main thread
    receiverFlags
)
```

* **定包广播与带接收方权限限制的广播发送**：
```kotlin
val intent = Intent("com.example.snippets.ACTION_UPDATE_DATA").apply {
    putExtra("com.example.snippets.DATA", newData)
    setPackage("com.example.snippets")
}
context.sendBroadcast(intent, android.Manifest.permission.ACCESS_COARSE_LOCATION)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Broadcasts overview | Background work - Android Developers](https://developer.android.com/develop/background-work/background-tasks/broadcasts)
