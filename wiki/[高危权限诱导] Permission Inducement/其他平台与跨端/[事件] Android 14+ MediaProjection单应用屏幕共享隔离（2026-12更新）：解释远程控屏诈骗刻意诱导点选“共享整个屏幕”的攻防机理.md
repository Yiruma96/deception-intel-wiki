# [事件] Android 14+ MediaProjection单应用屏幕共享隔离（2026-12更新）：解释远程控屏诈骗刻意诱导点选“共享整个屏幕”的攻防机理

* **攻击类型**：屏幕投影权限诱导与跨应用界面窃视 · 围绕 Android 14+ `MediaProjection` 单应用屏幕共享（App Screen Sharing）隔离机制的社工诱导切换与 `MediaProjectionConfig` 停用滥用风险
* **活跃时间与地区**：Android 14（API 34）/ Android 14 QPR2 起引入单应用屏幕共享，Android 15 QPR1+ 引入醒目状态栏条状标签与锁屏自动停止；文档采集更新于 2026-12 · 全球 Android 14+ 设备 · 原文为 Android Developers 官方开发与隐私规范文档，未披露具体案件发案数或涉案金额
* **涉事软件与样本**：涉及系统框架 API `android.media.projection`（`MediaProjectionManager`、`MediaProjection`、`MediaProjection.Callback`、`MediaProjectionConfig`）；涉及清单权限 `android.permission.FOREGROUND_SERVICE` 与 `android.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION` 及前台服务类型 `foregroundServiceType="mediaProjection"`；原文未披露具体涉案诈骗 App 包名、域名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：建立投屏会话前置条件与请求屏幕捕获授权

* **行为序列与强迫交互**：
  1. 在远程控屏或屏幕共享诈骗场景中，诱导安装并运行的第三方应用需先声明 `FOREGROUND_SERVICE` 与 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 权限，并配置 `android:foregroundServiceType="mediaProjection"` 的服务，通过 `startForeground()` 启动前台媒体投影服务（若未声明服务类型将抛出 `MissingForegroundServiceTypeException`）。
  2. 应用随后通过 `MediaProjectionManager.createScreenCaptureIntent()` 启动系统授权 Activity，向用户请求开启屏幕投影或屏幕录制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发 Android 14+ 单应用共享隔离防线

* **行为序列与强迫交互**：
  1. 从 Android 14（API 34，以及 Android 14 QPR2 应用窗口共享特性）开始，凡调用 `createScreenCaptureIntent()` 的应用均默认启用“应用屏幕共享（App Screen Sharing）”功能，系统弹窗向用户提供“共享单个应用窗口”或“共享整个设备屏幕”两种选择。
  2. 若用户选择默认的单应用窗口共享，系统虚拟显示 `VirtualDisplay` 输出到 `Surface` 的画面中会自动剥离**状态栏、导航栏、通知（如短信验证码横幅）以及其他系统界面元素**——即便被捕获应用处于全屏模式，系统也仅共享所选单个应用的内容。
  3. 此外，宿主应用可通过 `MediaProjection.Callback#onCapturedContentVisibilityChanged()` 感知共享区域是否对用户可见（例如在多窗口模式下被其他应用完全遮挡时，在输出界面隐藏捕获画面）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导切换“共享整个屏幕”或滥用 `MediaProjectionConfig` 停用隔离

* **行为序列与强迫交互**：
  1. 由于单应用共享会阻断远控端窥视顶部通知栏中的短信验证码（OTP）及用户切换至银行/支付应用时的敏感界面，远程控屏诈骗分子在通话或界面引导中必须迫使用户在系统授权下拉选项中放弃默认的“共享单个应用”，手动切换为“共享整个设备屏幕”。
  2. 在技术对抗层面，Android 14+ 允许应用在调用 `createScreenCaptureIntent(MediaProjectionConfig)` 时传入 `createConfigForDefaultDisplay()` 来显式停用应用屏幕共享选项（强制仅允许全屏共享）；对此 Android 官方警告，若应用滥用该退出选项以泄露不应共享的私人数据，设备制造商可通过“设备兼容性模式”强行覆盖其停用设置。
  3. 为防止静默复用权限，Android 14+ 规定每次 `createVirtualDisplay()` 均须获得用户重新同意，单个 `MediaProjection` 令牌仅限使用一次；重复将 `Intent` 传入 `getMediaProjection()` 或在同一实例上多次调用 `createVirtualDisplay()` 将抛出 `SecurityException`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全屏投影窃视与 Android 15 QPR1+ 状态栏条状标签对抗

* **行为序列与强迫交互**：
  1. 一旦用户授予全屏媒体投影，整个设备屏幕内容均会通过 `VirtualDisplay` 实时投射至应用持有的 `MediaRecorder`、`SurfaceTexture` 或 `ImageReader` Surface 中，导致短信通知、银行密码输入及财务信息面临泄露风险。
  2. 为应对“用户不知自己设备屏幕正在共享”导致的财务隐私泄露问题，Android 15 QPR1 及更高版本在系统状态栏中强制展示醒目的大尺寸**媒体投影状态栏条状标签**（分别以红色胶囊图标提示 `Screen share`、`Cast` 或 `Record` 及持续计时），用户点击该条状标签或锁定设备屏幕时，系统会自动终止投影会话并触发 `MediaProjection.Callback#onStop()`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Android 15 QPR1+ 屏幕共享（Screen share）、投屏（Cast）与录制（Record）状态栏醒目条状标签提醒](../../assets/report_screenshots/p1_perm/developer-android-com-965425b71b_0d5f678d.png)

---

### 真实样本静态逆向与代码对抗特征

以下为 Android 官方文档披露的 `MediaProjection` 清单权限声明、单次令牌校验与窗口尺寸获取核心代码特征（用于端侧静态审计与运行时沙箱识别）：

1. **`AndroidManifest.xml` 前台媒体投影服务强制声明（Android 14+）**：
```xml
<manifest ...>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PROJECTION" />

    <application ...>
        <service
            android:name=".MyMediaProjectionService"
            android:foregroundServiceType="mediaProjection"
            android:exported="false">
        </service>
    </application>
</manifest>
```

2. **拉起录屏授权弹窗与创建虚拟显示（`MediaProjection.kt`）**：
```kotlin
val mediaProjectionManager = getSystemService(MediaProjectionManager::class.java)
var mediaProjection: MediaProjection?

val startMediaProjection = registerForActivityResult(
    StartActivityForResult()
) { result ->
    if (result.resultCode == RESULT_OK) {
        result.data?.let { data ->
            mediaProjection = mediaProjectionManager.getMediaProjection(result.resultCode, data)
        }
    }
}

startMediaProjection.launch(mediaProjectionManager.createScreenCaptureIntent())

// 创建虚拟屏幕（未注册 MediaProjection.Callback 将抛出 IllegalStateException）
virtualDisplay = mediaProjection.createVirtualDisplay(
    "ScreenCapture",
    width,
    height,
    screenDensity,
    DisplayManager.VIRTUAL_DISPLAY_FLAG_AUTO_MIRROR,
    surface,
    null,
    null
)
```

3. **不可调整大小应用（`resizeableActivity="false"`）获取最大显示边界与停用单应用共享的风险 API**：
```kotlin
val windowContext = context.createWindowContext(
    context.display,
    WindowManager.LayoutParams.TYPE_APPLICATION,
    null
)
val projectionMetrics = windowContext
    .getSystemService(WindowManager::class.java)
    .maximumWindowMetrics
```
* 停用单应用屏幕共享的敏感 API 组合：`createScreenCaptureIntent(MediaProjectionConfig.createConfigForDefaultDisplay())`（默认用户可选模式对应 `MediaProjectionConfig.createConfigForUserChoice()`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [媒体投影 | Android media - Android Developers](https://developer.android.com/media/grow/media-projection?hl=zh-cn)
  * [分享应用界面 - Android Developers](https://developer.android.com/about/versions/14/features/app-screen-sharing?hl=zh-cn)
