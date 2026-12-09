# [事件] Android无障碍服务配置规范（2026-12更新）：canRetrieveWindowContent、canPerformGestures与typeAllMask构成L0-L4全自动接管底座

* **攻击类型**：高危权限诱导 · Android 无障碍服务（AccessibilityService）高危配置与全屏节点遍历、程序化手势接管技术底座
* **活跃时间与地区**：2011 年引入代表用户执行操作能力 → 2012 年扩展滚动与文字字段交互并引入无障碍功能焦点 → 2017 年（Android 8.0 / API 26）引入连续手势、`STREAM_ACCESSIBILITY` 音量类别、无障碍功能快捷方式与“无障碍”按钮 → 2018 年（Android 9 / API 28）引入 `TYPE_WINDOWS_CHANGED` 与 `getTooltipText()` → 2019 年（Android 10 / API 29）引入 `FingerprintGestureController` → 2026-12-08 抓取核验最新官方文档 · 全球 Android 生态
* **涉事软件与样本**：官方示例包名与类名 `com.example.android.apis.accessibility`、`MyAccessibilityService`、`ServiceSettingsActivity`、`TestBackActivity`、`com.example.android.myFirstApp`、`com.example.android.mySecondApp`、`com.example.MyFingerprintGestureService`；核心系统类与接口 `android.accessibilityservice.AccessibilityService`、`AccessibilityServiceInfo`、`AccessibilityEvent`、`AccessibilityNodeInfo`、`GestureDescription`、`GestureDescription.StrokeDescription`、`FingerprintGestureController`、`AccessibilityButtonController`、`AudioManager`、`LocaleSpan`；关键权限与配置属性 `android.permission.BIND_ACCESSIBILITY_SERVICE`、`android.permission.USE_FINGERPRINT`、`USE_BIOMETRIC`、`android:canRetrieveWindowContent="true"`、`android:canPerformGestures="true"`、`android:accessibilityEventTypes="typeAllMask"`、`android:canRequestFingerprintGestures="true"`、`FLAG_INCLUDE_NOT_IMPORTANT_VIEWS`、`FLAG_REQUEST_TOUCH_EXPLORATION_MODE`、`FLAG_REQUEST_ACCESSIBILITY_BUTTON`、`FLAG_REQUEST_FINGERPRINT_GESTURES`、`FLAG_ENABLE_ACCESSIBILITY_VOLUME`（无关联恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单声明与 XML 高危能力预设（静态赋予全量监听与手势能力）

* **行为序列与强迫交互**：
  1. 在 `AndroidManifest.xml` 的 `<application>` 节点下注册继承自 `AccessibilityService` 的 `<service>`（如 `.accessibility.MyAccessibilityService` 或 `.MyAccessibilityService`），并声明 `android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"` 以限制仅系统可绑定该服务，同时添加 `android.accessibilityservice.AccessibilityService` 的 `<intent-filter>`；即便项目本身移除初始 `Activity` 类，独立无障碍服务仍可按相同方式创建与运行。
  2. 在 `<service>` 内通过 `<meta-data android:name="android.accessibilityservice" android:resource="@xml/accessibility_service_config" />` 引用 `res/xml/` 下的配置文件（官方《创建自己的无障碍服务（视图）》指出：`canRetrieveWindowContent` 等特定配置选项仅在使用 XML 配置服务时可用）。
  3. 在无障碍服务 XML 配置文件中声明核心高危能力组合：
     - `android:accessibilityEventTypes="typeAllMask"`：强制系统将整个操作系统中发生的**每一个**无障碍事件均通知给该服务（官方特别提示使用 `typeAllMask` 会占用大量资源）。
     - 省略 `android:packageNames`：当配置文件或 `AccessibilityServiceInfo.packageNames` 省略软件包列表时，系统默认该服务可处理设备上**任何应用**的无障碍事件。
     - `android:canRetrieveWindowContent="true"`：请求查看应用窗口视图层次结构与屏幕文本的权限（官方明确警示：从 `AccessibilityEvent` 调查视图层次结构会向无障碍服务公开**私密用户信息**；未设为 `true` 时调用 `getSource()` 将失败）。
     - `android:canPerformGestures="true"`：声明以编程方式向屏幕调度点击、滑动及多点触控手势的能力（调用 `dispatchGesture()` 的前置条件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户激活与运行时动态配置扩展（系统绑定与隐蔽通道挂接）

* **行为序列与强迫交互**：
  1. 当用户在系统设置中开启无障碍服务（或在搭载 Android 8.0 / API 26 及更高版本的设备上通过同时按住两个音量键的“无障碍功能快捷方式”，或通过软件渲染导航栏右侧的“无障碍”按钮 `FLAG_REQUEST_ACCESSIBILITY_BUTTON`）激活该服务后，系统连接服务并回调 `onServiceConnected()`。
  2. 服务可在 `onServiceConnected()` 中构造或修改 `AccessibilityServiceInfo` 并调用 `setServiceInfo()`（或给 `serviceInfo` 赋值）在运行时动态变更事件过滤与标志位：
     - 若需读取通常被系统判定为“对无障碍功能不重要”（未绘制内容或未响应用户操作）的隐藏视图，可在 `AccessibilityServiceInfo.flags` 中添加 `FLAG_INCLUDE_NOT_IMPORTANT_VIEWS`。
     - 若需接管导航按键与语音反馈音量，可添加 `FLAG_REQUEST_ACCESSIBILITY_BUTTON` 与 `FLAG_ENABLE_ACCESSIBILITY_VOLUME`（独立调节 `AudioManager.STREAM_ACCESSIBILITY` 音量流而不影响设备其他声音）。
     - 若需监听指纹传感器上的方向性滑动（上、下、左、右），可在 API 26+ 声明 `USE_FINGERPRINT` / `USE_BIOMETRIC` 权限与 `flagRequestFingerprintGestures` / `canRequestFingerprintGestures="true"`，并在 API 29+ 通过 `FingerprintGestureController.registerFingerprintGestureCallback()` 捕获手势；若在 `AccessibilityServiceInfo.flags` 中设置 `FLAG_REQUEST_TOUCH_EXPLORATION_MODE`，系统经用户允许开启“轻触探索”后将通过 `onGesture()` 回调通知特定手势。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：全屏无障碍树遍历与文本/坐标精细提取（onAccessibilityEvent 与 getSource）

* **行为序列与强迫交互**：
  1. 当操作系统任意应用触发匹配过滤条件的交互或窗口变化时，系统高频回调 `onAccessibilityEvent(event: AccessibilityEvent)`。
  2. 在 Android 9（API 28）及更高版本中，服务可借助 `TYPE_WINDOWS_CHANGED` 配合 `getWindowChanges()` 在多窗口同时重绘时跟踪各窗口更新，并借助 `TYPE_WINDOW_STATE_CHANGED` 配合 `getContentChangeTypes()` 识别窗格标题变更或消失。
  3. 服务调用 `event.source`（`getSource()`）或 `rootInActiveWindow` 获取 `AccessibilityNodeInfo` 根节点，通过 `getParent()`、`getChild()`、`findFocus(AccessibilityNodeInfo.FOCUS_ACCESSIBILITY)` 与 `focusSearch()` 遍历完整视图层次结构。
  4. 提取界面明文与精确定位信息：读取控件 `text`、`contentDescription`、`isCheckable` / `isChecked` 状态、提示（API 28+ `getTooltipText()`）及输入框提示文字（`getHintText()` / `isShowingHintText()`）；在 Android 8.0（API 26）及更高版本中，还可对 `TextView` 调用 `refreshWithExtraData(EXTRA_DATA_TEXT_CHARACTER_LOCATION_KEY, bundle)`，从返回的 `Rect` 对象 `parcelable` 数组中直接获取屏幕上**每一个可见字符边界框的精确坐标**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：无感操作代理、全局导航与合成手势注入（performAction 与 dispatchGesture）

* **行为序列与强迫交互**：
  1. **控件级自动操作**：服务对获取到的目标 `AccessibilityNodeInfo` 调用 `performAction()`，直接代表用户执行点击（`ACTION_CLICK`）、列表前向滚动（`ACTION_SCROLL_FORWARD`）、设置无障碍焦点（`ACTION_ACCESSIBILITY_FOCUS` / `ACTION_SET_ACCESSIBILITY_FOCUS`）以及显示/隐藏提示（`ACTION_SHOW_TOOLTIP` / `ACTION_HIDE_TOOLTIP`）。官方明确提示：开发无障碍服务时必须尊重用户焦点状态，除非用户操作明确触发，否则应避免窃取焦点，并需同步输入焦点与无障碍焦点。
  2. **系统级全局控制**：调用 `performGlobalAction()` 执行跨应用全局动作，包括返回上一页（`GLOBAL_ACTION_BACK`）、前往主屏幕、打开通知栏以及调出最近用过的应用列表。
  3. **合成触控手势注入**：在已声明 `android:canPerformGestures="true"` 的前提下，服务构造 `android.graphics.Path` 路径并封装为 `GestureDescription.StrokeDescription`（指定延迟与持续毫秒数），调用 `dispatchGesture()` 向屏幕派发自定义点按、滑动或 L 形多步拖动（Android 8.0 / API 26 起支持将 `willContinue` 设为 `true` 并调用 `continueStroke()` 串联多条 `Path` 形成连续手势），从而实现无需人工触屏的全自动界面交互与控制闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 清单声明与高危 XML 能力组合（`AndroidManifest.xml` 与 `res/xml/accessibility_service_config.xml`）**

```xml
<application>
    <service
        android:name=".accessibility.MyAccessibilityService"
        android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE"
        android:exported="true"
        android:label="@string/accessibility_service_label">
        <intent-filter>
            <action android:name="android.accessibilityservice.AccessibilityService" />
        </intent-filter>
        <meta-data
            android:name="android.accessibilityservice"
            android:resource="@xml/accessibility_service_config" />
    </service>

    <activity
        android:name=".accessibility.ServiceSettingsActivity"
        android:exported="true"
        android:label="@string/accessibility_service_settings_label" />
</application>
```

```xml
<accessibility-service
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:description="@string/accessibility_service_description"
    android:accessibilityEventTypes="typeAllMask"
    android:accessibilityFlags="flagDefault|flagRequestFingerprintGestures|flagRequestAccessibilityButton"
    android:accessibilityFeedbackType="feedbackSpoken"
    android:notificationTimeout="100"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:settingsActivity="com.example.android.apis.accessibility.ServiceSettingsActivity" />
```

* **2. 运行时动态配置与事件节点遍历（Kotlin 官方实现）**

```kotlin
override fun onServiceConnected() {
    val info = AccessibilityServiceInfo()
    // Set the type of events that this service wants to listen to.
    info.eventTypes = AccessibilityEvent.TYPE_VIEW_CLICKED or
            AccessibilityEvent.TYPE_VIEW_FOCUSED
    // Set the type of feedback your service provides.
    info.feedbackType = AccessibilityServiceInfo.FEEDBACK_SPOKEN
    // Set flags at runtime.
    info.flags = AccessibilityServiceInfo.FLAG_DEFAULT or
            AccessibilityServiceInfo.FLAG_REQUEST_FINGERPRINT_GESTURES
    this.setServiceInfo(info)
}

override fun onAccessibilityEvent(event: AccessibilityEvent) {
    val sourceNode: AccessibilityNodeInfo? = event.source
    if (sourceNode == null) return

    if (sourceNode.isCheckable) {
        val state = if (sourceNode.isChecked) "Checked" else "Unchecked"
        val label = sourceNode.text ?: sourceNode.contentDescription
        speakToUser("$label is $state")
    }
    sourceNode.recycle()
}
```

* **3. 控件自动点击、全局导航与单步/连续手势注入（`performAction`、`performGlobalAction` 与 `dispatchGesture`）**

```kotlin
fun performClick(node: AccessibilityNodeInfo) {
    if (node.isClickable) {
        node.performAction(AccessibilityNodeInfo.ACTION_CLICK)
    }
}

fun navigateBack() {
    performGlobalAction(AccessibilityService.GLOBAL_ACTION_BACK)
}

fun swipeRight() {
    val swipePath = Path()
    swipePath.moveTo(100f, 500f)
    swipePath.lineTo(500f, 500f)

    val stroke = GestureDescription.StrokeDescription(swipePath, 0, 500)
    val gestureBuilder = GestureDescription.Builder()
    gestureBuilder.addStroke(stroke)

    dispatchGesture(
        gestureBuilder.build(),
        object : AccessibilityService.GestureResultCallback() {
            override fun onCompleted(gestureDescription: GestureDescription?) {
                super.onCompleted(gestureDescription)
            }
        },
        null
    )
}

fun performLShapedGesture() {
    val path1 = Path().apply {
        moveTo(200f, 200f)
        lineTo(400f, 200f)
    }
    val path2 = Path().apply {
        moveTo(400f, 200f)
        lineTo(400f, 400f)
    }
    val stroke1 = GestureDescription.StrokeDescription(path1, 0, 500, true)
    val stroke2 = stroke1.continueStroke(path2, 0, 500, false)
    val builder = GestureDescription.Builder()
    builder.addStroke(stroke1)
    builder.addStroke(stroke2)
    dispatchGesture(builder.build(), null, null)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [创建无障碍服务 - Android Developers](https://developer.android.com/guide/topics/ui/accessibility/service?hl=zh-cn)
  * [创建自己的无障碍服务（视图） | Views - Android Developers](https://developer.android.com/guide/topics/ui/accessibility/views/service?hl=zh-cn)
