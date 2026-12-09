# [事件] Android 12目标应用行为变更规范强制PendingIntent可变性声明、封堵通知跳板（保留SYSTEM_ALERT_WINDOW豁免）与应用休眠撤权

* **攻击类型**：组件暴露劫持与后台隐蔽拉起对抗规范（针对恶意应用利用隐式导出组件、可变 `PendingIntent` 劫持、通知跳板静默拉起全屏界面、全覆盖自定义通知欺诈以及长期驻留闲置高危权限等风险，Android 12 对所有以 API 级别 31+ 为目标平台的应用施加硬性开发与运行期约束，但同时在通知跳板规则中明确保留了持有 `SYSTEM_ALERT_WINDOW` 权限应用的豁免通道）
* **活跃时间与地区**：全球范围（适用于以 Android 12 / API 级别 31 及更高版本为 `targetSdkVersion` 的全部应用）。
* **涉事软件与样本**：
  * **核心约束与豁免机制**：
    * 通知跳板封堵与豁免：`NOTIFICATION_TRAMPOLINE_BLOCK`（禁止从响应通知点击的 `Service` 或 `BroadcastReceiver` 中调用 `startActivity()`），**保留豁免条件：拥有 `SYSTEM_ALERT_WINDOW` 悬浮窗权限的应用仍可经通知跳板启动 Activity**。
    * 组件显式导出强制校验：`android:exported`（凡含 `<intent-filter>` 的 Activity、Service 或 BroadcastReceiver 未显式声明 `android:exported="true|false"` 时直接编译失败或安装触发 `INSTALL_FAILED_VERIFICATION_FAILURE`）。
    * `PendingIntent` 可变性强制声明：每个 `PendingIntent` 必须显式指定可变或不可变标志（缺失触发 Lint `UnspecifiedImmutableFlag`）。
    * 不安全 Intent 启动检测：`StrictMode` 违规告警。
    * 自定义通知外观限缩：`Notification.Style` 子类、`setCustomContentView(RemoteViews)`、`setCustomBigContentView(RemoteViews)`、`setCustomHeadsUpContentView(RemoteViews)` 强制嵌入系统标准装饰模板（折叠态最大自定义高度由 `106dp` 缩减至 `48dp`）；新版 Toast 限制最多两行文本并强制显示应用图标。
    * 应用休眠与自动撤权（App hibernation）：数月未与用户交互的应用自动进入休眠状态并重置所有已授予权限。
    * 后台启动与精确闹钟门控：禁止在后台直接启动前台服务（除少数例外）；设置精确闹钟需申请 `SCHEDULE_EXACT_ALARM` 并在系统设置「特殊应用权限（Special app access）」→「闹钟和提醒（Alarms & reminders）」获得授权（`REQUIRE_EXACT_ALARM_PERMISSION`）。
    * 其他安全/隐私约束：WebView 现代 `SameSite` Cookie（未标 `SameSite` 视为 `SameSite=Lax`，`SameSite=None` 须同时带 `Secure`，HTTP 与 HTTPS 互跳视为跨站）、数据访问审计归因标签声明、`adb backup` 默认排除应用私有数据（除非 `android:debuggable="true"`）、运动与位置传感器采样率限制、非 NDK 厂商原生共享库需声明 `<uses-native-library>`、D2D 传输与云备份规则分离 `<data-extraction-rules>`（`android:dataExtractionRules`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：组件显式导出与 `PendingIntent` 劫持面的系统收口

* **行为序列与强迫交互**：
  1. 在以 Android 12（API 31）及更高版本为目标平台的应用中，任何包含 `<intent-filter>` 的 Activity、Service 或 BroadcastReceiver 若未显式声明 `android:exported` 属性，Android Studio 将阻断构建（`Manifest merger failed`），旧版工具打包的 APK 在安装阶段也会在 Logcat 直接报 `INSTALL_FAILED_VERIFICATION_FAILURE` 被拒绝安装；除含 `LAUNCHER` 类别外通常应设为 `false`，从而压缩第三方应用误暴露组件遭外部 Intent 拉起或劫持的攻击面。
  2. 系统强制要求应用为创建的每一个 `PendingIntent` 显式声明可变性标志（否则触发 `UnspecifiedImmutableFlag` 检查），并开启 `StrictMode` 审计不安全 Intent 启动，防止恶意应用篡改未锁定的 `PendingIntent` 内部 Intent 越权跳转或提权。
  3. 同步收紧的还有后台数据与凭据暴露面：应用私有数据默认从 `adb backup` 导出中剔除；运动与位置传感器采样率受限；WebView 对无 `SameSite` 属性的 Cookie 按 `SameSite=Lax` 处理且将 HTTP 与 HTTPS 之间跳转视作跨站请求，阻断降级/跨站 Cookie 泄漏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全覆盖自定义通知欺诈受限与 Toast 溯源标识

* **行为序列与强迫交互**：
  1. 针对以往应用利用 `setCustomContentView(RemoteViews)`、`setCustomBigContentView(RemoteViews)` 或 `setCustomHeadsUpContentView(RemoteViews)` 霸占整块通知区域、伪造系统警告或干扰视觉一致性（anti-patterns）的问题，Android 12 对目标 API 31+ 应用强制套用近似 `Notification.DecoratedCustomViewStyle` 的系统标准装饰模板。
  2. 在标准模板下，折叠态的自定义视图最大可用高度从 `106dp` 大幅压缩至 `48dp` 且水平空间收窄，系统在折叠态强制保留左侧应用图标与右侧展开箭头，在展开态强制保留应用图标、应用名称与收起箭头，使任何伪装通知均暴露真实发送应用身份。
  3. 同时，重新设计的 Toast 弹窗被限制为最多两行文本，并在文本旁强制展示发送方应用图标，防止无来源纯文字悬浮 Toast 误导用户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：Android 12 自定义通知标准装饰模板示意图，系统强制保留顶部应用图标、应用名与展开控件，仅开放中间虚线网格所示的受限 Customizable Area](../assets/report_screenshots/p1_perm/developer-android-com-1503e45a7c_27cba95c.png)

![阶段 2 实景（报告原图）：Android 12 自定义通知折叠态渲染效果，系统保留应用图标与向下展开箭头，自定义区域压缩为中间有限高度条带](../assets/report_screenshots/p1_perm/developer-android-com-1503e45a7c_75a07465.png)

![阶段 2 实景（报告原图）：Android 12 自定义通知展开态渲染效果，顶部强制展示发送应用名 Notify2-RVC 与向上收起箭头，防止整块通知区域被伪装覆盖](../assets/report_screenshots/p1_perm/developer-android-com-1503e45a7c_31405e6f.png)

#### 阶段 3：封堵常规通知跳板与 `SYSTEM_ALERT_WINDOW` 豁免通道博弈

* **行为序列与强迫交互**：
  1. 当用户点击通知或通知操作按钮时，目标 Android 12+ 应用不得再在 `Service` 或 `BroadcastReceiver` 中充当「通知跳板（Notification Trampoline）」调用 `startActivity()` 间接拉起界面，否则系统直接阻断 Activity 启动并在 Logcat 记录 `Indirect notification activity start (trampoline) from PACKAGE_NAME...`（合法应用须改用直接绑定目标 Activity 的 `PendingIntent`）。
  2. **关键安全豁免留口**：Android 12 官方文档在 `Note` 中明确指出——**持有 `SYSTEM_ALERT_WINDOW`（悬浮窗）权限的应用仍然可以通过通知跳板启动 Activity**。这一未封死的豁免通道使得诱导用户授予悬浮窗权限不仅能用于屏幕叠加，还能同时保留经由后台 Service/BroadcastReceiver 间接突发拉起 Activity 的跳板能力。
  3. 在后台驻留维度，应用休眠机制（App hibernation）进一步强化了权限回收：若用户在数月内未与目标 Android 12 应用交互，系统将自动重置其全部已授予权限并将应用置入休眠状态；同时，后台禁止直接拉起前台服务，精确闹钟也必须取得 `SCHEDULE_EXACT_ALARM` 特殊应用访问权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **组件显式导出与 `PendingIntent` 校验报错特征**：

```xml
<!-- 含 intent-filter 的组件必须显式声明 android:exported，否则拒绝构建或安装 -->
<service
    android:name="com.example.app.backgroundService"
    android:exported="false">
    <intent-filter>
        <action android:name="com.example.app.START_BACKGROUND" />
    </intent-filter>
</service>
```

```text
# Manifest 合并 / 安装 / Lint 阻断特征
Manifest merger failed : Apps targeting Android 12 and higher are required to specify an explicit value for android:exported when the corresponding component has an intent filter defined.
Installation did not succeed. The application could not be installed: INSTALL_FAILED_VERIFICATION_FAILURE
Warning: Missing PendingIntent mutability flag [UnspecifiedImmutableFlag]
```

* **通知跳板拦截日志与系统排查命令**：

```text
# 常规应用触发通知跳板被拦截时的 Logcat 输出（持有 SYSTEM_ALERT_WINDOW 者豁免）
Indirect notification activity start (trampoline) from PACKAGE_NAME, this should be avoided for performance reasons.
```

```bash
# 排查充当通知跳板的 Service 或 BroadcastReceiver（关注输出中的 NotifInteractionLog 段）
adb shell dumpsys activity service \
  com.android.systemui/.dump.SystemUIAuxiliaryDumpService

# 调试关闭精确闹钟权限要求（仅 debuggable 构建有效）
adb shell am compat disable REQUIRE_EXACT_ALARM_PERMISSION PACKAGE_NAME
```

* **云备份与设备到设备（D2D）迁移规则分离格式（Android 12+）**：

```xml
<data-extraction-rules>
    <cloud-backup>
        <exclude domain="sharedpref" path="string"/>
    </cloud-backup>
    <device-transfer>
        <exclude domain="sharedpref" path="string"/>
    </device-transfer>
</data-extraction-rules>
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: Apps targeting Android 12 - Android Developers](https://developer.android.com/about/versions/12/behavior-changes-12)
