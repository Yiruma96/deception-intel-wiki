# [事件] Android 15官方行为变更规范封堵BOOT_COMPLETED自启录屏与通话前台服务并收紧SYSTEM_ALERT_WINDOW后台拉起豁免

* **攻击类型**：高危权限诱导与后台持久化对抗机制 · 针对开机广播自启前台服务（`BOOT_COMPLETED`）、悬浮窗后台豁免（`SYSTEM_ALERT_WINDOW`）、前台服务超时及后台 Activity 劫持的平台级防护收紧与攻防演化
* **活跃时间与地区**：Android 15（API 级别 35）正式发布及后续版本周期（本篇信源归档于 2026 年 12 月） · 全球 · 适用于所有以 Android 15（API 级别 35）或更高版本为目标平台（`targetSdkVersion`）的 Android 应用与设备生态
* **涉事软件与样本**：涉及 Android 系统组件、权限与异常机制：`android.intent.action.BOOT_COMPLETED`、`SYSTEM_ALERT_WINDOW`、`TYPE_APPLICATION_OVERLAY`、`ForegroundServiceStartNotAllowedException`、`android.app.RemoteServiceException`、`Service.onTimeout(int, int)`、`PendingIntent`、`AutomaticZenRule`、`StrictMode.VmPolicy.Builder#detectUnsafeIntentLaunch()`；受限前台服务类型涵盖 `dataSync`、`mediaProcessing`、`camera`、`mediaPlayback`、`phoneCall`、`mediaProjection`、`microphone`（其中 `microphone` 自 Android 14 起已受限）；官方规范文档未披露特定在野恶意应用包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开机广播静默拉起录屏与监听前台服务阻断（`BOOT_COMPLETED` 限制）

* **行为序列与强迫交互**：
  1. 传统间谍软件、远控木马与银行木马常在系统重启完成后，借助静态注册的 `BOOT_COMPLETED` 广播接收器，在用户未解锁或未主动打开应用的情况下静默拉起后台采集任务。
  2. 在 Android 15（API 级别 35）及更高版本为目标平台的应用中，系统明确禁止 `BOOT_COMPLETED` 广播接收器启动 `dataSync`、`camera`、`mediaPlayback`、`phoneCall`、`mediaProjection` 以及 `microphone`（自 Android 14 起已受限）类型的前台服务。
  3. 当恶意或未适配应用的 `BOOT_COMPLETED` 接收器尝试启动上述任一类型的前台服务时，系统会直接拦截并抛出 `ForegroundServiceStartNotAllowedException` 异常，切断设备重启后自动恢复隐蔽录屏、拍照、通话劫持或麦克风窃听的持久化通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：`SYSTEM_ALERT_WINDOW` 后台拉起前台服务豁免收紧（强制可见悬浮窗约束）

* **行为序列与强迫交互**：
  1. 在旧版 Android 规则中，应用只要获授 `SYSTEM_ALERT_WINDOW`（显示在其他应用上层）权限，即便当前处于后台运行状态，也可凭借该豁免直接从后台启动前台服务。
  2. 面向 Android 15（API 级别 35）及更高版本的应用面临更窄的豁免条件：应用不仅必须持有 `SYSTEM_ALERT_WINDOW` 权限，还必须**事先启动并维持一个处于可见状态的 `TYPE_APPLICATION_OVERLAY` 叠加层窗口**，方可从后台启动前台服务。
  3. 若应用在没有有效且可见的叠加层窗口（可通过 `View.getWindowVisibility()` 检查或通过 `View.onWindowVisibilityChanged()` 监听）的情况下尝试从后台拉起前台服务，且不符合其他后台启动豁免条件，系统同样抛出 `ForegroundServiceStartNotAllowedException`。
  4. 该机制压缩了隐蔽后台木马借 `SYSTEM_ALERT_WINDOW` 权限静默保活的空间，迫使依赖悬浮窗豁免拉起前台服务的应用在屏幕上呈现可见叠加层，或试图再次诱骗用户将应用切换至前台以完成激活。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：`dataSync` / `mediaProcessing` 超时截断与后台 Activity 劫持封堵

* **行为序列与强迫交互**：
  1. 针对持续在后台传输窃密数据或转码音视频的驻留服务，Android 15 为 `dataSync` 与新增的 `mediaProcessing` 前台服务类型引入了跨实例共享的运行时间上限：应用在任意 24 小时内累计运行时间限制为 6 小时。
  2. 达到 6 小时上限时，系统会回调服务的 `Service.onTimeout(int, int)`，服务必须在数秒内调用 `Service.stopSelf()` 主动停止；超时后该服务不再被视为前台服务，若未及时停止，系统会抛出内部异常 `android.app.RemoteServiceException` 导致崩溃；若之后再次尝试启动同类服务而用户尚未将应用调回前台重置计时器，系统将抛出 `ForegroundServiceStartNotAllowedException`。
  3. 同时，Android 15 进一步收紧了后台 Activity 启动控制，防止恶意后台应用借特权拉起其他应用至前台并滥用用户交互（例如屏幕覆盖钓鱼）：
     - `PendingIntent` 创建者默认阻止后台活动启动，防止应用意外签发可被恶意方滥用的 `PendingIntent`；
     - 除非 `PendingIntent` 创建者或发送方明确具备并允许后台启动权限，否则不允许将任务堆栈带到前台；
     - 控制任务堆栈顶层 Activity 完成后的去向，并禁止其他应用任意启动 Activity 进入宿主应用的任务堆栈（防范看似来自正常应用的界面钓鱼）；
     - 阻止将非可见窗口纳入后台 Activity 启动资格的判定依据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免打扰模式防篡改、老旧 TLS 禁令与 Intent 严格校验

* **行为序列与强迫交互**：
  1. 以 Android 15（API 级别 35）或更高版本为目标平台的应用，无法再直接修改设备“勿扰模式（DND）”的全局状态或政策（包括关闭勿扰模式或修改用户设置），防止恶意应用在窃密或拦截短信期间静默压制或篡改系统提醒策略；应用仅能提供 `AutomaticZenRule`，由系统按“最严格政策优先”合并执行（对旧版 `setInterruptionFilter` 与 `setNotificationPolicy` 的调用会被映射为隐式 `AutomaticZenRule`）。
  2. 平台在网络层禁止目标平台为 Android 15 的应用使用已弃用的 TLS 1.0 与 TLS 1.1 协议，提升传输通道安全性。
  3. 开发者可通过 `StrictMode.VmPolicy.Builder.detectUnsafeIntentLaunch()` 捕获不安全的 Intent 启动行为，防范潜在的 Intent 重定向与组件劫持风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. `dataSync` 与 `mediaProcessing` 超时未停止的 Logcat 异常特征**：
```text
Fatal Exception: android.app.RemoteServiceException: "A foreground service of
type dataSync did not stop within its timeout: [component name]"
```
```text
Fatal Exception: android.app.RemoteServiceException: "A foreground service of
type mediaProcessing did not stop within its timeout: [component name]"
```

* **2. Android 15 兼容性框架测试命令（用于在 Android 15 设备上强制开启上述行为限制，即便目标 APK 的 `targetSdkVersion` 低于 35）**：
```bash
# 启用 dataSync / mediaProcessing 前台服务 6 小时时间限制
adb shell am compat enable FGS_INTRODUCE_TIME_LIMITS your-package-name
adb shell device_config put activity_manager data_sync_fgs_timeout_duration duration-in-milliseconds
adb shell device_config put activity_manager media_processing_fgs_timeout_duration duration-in-milliseconds

# 启用 BOOT_COMPLETED 启动受限前台服务限制并模拟开机广播
adb shell am compat enable FGS_BOOT_COMPLETED_RESTRICTIONS your-package-name
adb shell am broadcast -a android.intent.action.BOOT_COMPLETED your-package-name

# 启用 SYSTEM_ALERT_WINDOW 后台启动前台服务须先存在可见叠加层窗口的限制
adb shell am compat enable FGS_SAW_RESTRICTIONS your-package-name
```

* **3. 叠加层窗口可见性检测与不安全 Intent `StrictMode` 监测接口**：
  - 叠加层可见性自检方法：`View.getWindowVisibility()` 与 `View.onWindowVisibilityChanged()`（对应窗口类型为 `TYPE_APPLICATION_OVERLAY`）。
  - `StrictMode` 检测不安全 Intent 启动的官方 Kotlin 示例：
```kotlin
fun onCreate() {
    StrictMode.setVmPolicy(
        VmPolicy.Builder()
            .detectUnsafeIntentLaunch()
            .build()
    )
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [行为变更：以Android 15或更高版本为目标平台的应用 - Android Developers](https://developer.android.com/about/versions/15/behavior-changes-15?hl=zh-cn)
