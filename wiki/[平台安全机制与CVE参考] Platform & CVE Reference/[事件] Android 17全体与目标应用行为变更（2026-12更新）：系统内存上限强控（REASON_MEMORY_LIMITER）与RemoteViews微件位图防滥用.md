# [事件] Android 17全体与目标应用行为变更（2026-12更新）：系统内存上限强控（REASON_MEMORY_LIMITER）与RemoteViews微件位图防滥用

* **攻击类型**：高危权限诱导与端侧系统防护机制演进 · 后台高耗能/重型进程驻留与桌面微件（RemoteViews）位图滥用防线（同步涵盖短信 OTP 延迟阻断、后台音频限制、隐式 URI 授权收敛及内容捕获防护）
* **活跃时间与地区**：2026-12（Android Developers 官方文档更新；涉及 Android 17 / API 级别 37，含 17.0、17 QPR1 与 17 QPR2）· 全球 Android 生态 · 适用于运行在 Android 17 上的全部应用及以 API 级别 37+ 为目标平台的应用（非系统应用密钥库上限 50,000 个，系统应用及低目标 API 应用 200,000 个；WebOTP/标准短信 OTP 对非优先应用延迟 3 小时；微件位图内存预算为活跃显示配置 `6 * width * height` 字节，未获取到窗口边界时的回退上限 `FALLBACK_MAX_BYTES` 为 `15_000_000L` 字节）
* **涉事软件与样本**：平台级行为变更规范（非单一恶意样本事件），涉及核心 Android 系统组件与 API：`ApplicationExitInfo`（`REASON_MEMORY_LIMITER = 17`、`"MemoryLimiter:AnonSwap"`）、`ProfilingManager`（`TRIGGER_TYPE_ANOMALY`）、`RemoteViews`（`mBitmapCache`、`mMaxWidgetBitmapMemory`）、`AppWidgetManager.updateAppWidget` / `partiallyUpdateAppWidget`、`SMS_RECEIVED_ACTION`、网络安全性配置（`<domainEncryption>`、ECH）、`ACCESS_LOCAL_NETWORK`（`NEARBY_DEVICES` 权限组）、`FLAG_SECURE`、`WindowManager.currentWindowMetrics`、`ContactsContract.Data` / `ContactsContract.RawContacts`、`System.load()`（只读约束）。无独立恶意 APK 样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：潜在滥用面与传统常驻/微件诱导前置条件

* **行为序列与强迫交互**：
  1. 在 Android 17 引入确定性内存与微件资源硬边界前，恶意或灰黑产应用常在后台长期驻留重型进程（如隐藏 WebView 或无头点击欺诈模块），引发异常内存膨胀、界面卡顿及设备高耗电。
  2. 在桌面交互面上，部分流氓或恶意应用利用 `AppWidgetManager` 向桌面微件推送超大尺寸高分辨率位图，借巨型桌面卡片渲染仿冒安全告警或诱导点击界面。
  3. 同时，窃密应用长期依赖诱获的 `READ_SMS` 权限监听 `SMS_RECEIVED_ACTION` 广播或查询短信提供程序数据库，在收信瞬间截取动态密码（OTP）；并借由 `ACTION_SEND` / `ACTION_SEND_MULTIPLE` / `ACTION_IMAGE_CAPTURE` 的隐式 URI 自动授权、明文 HTTP 通信（`usesCleartextTraffic`）、跨资料环回流量、后台静默音频调用或调用 `ContentCaptureManager.setContentCaptureEnabled(false)` 扩大交互劫持与逃避端侧分析的面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：全应用级内存硬上限管控与短信 OTP 延迟阻断

* **行为序列与强迫交互**：
  1. 针对运行在 Android 17（API 级别 37）上的**所有应用**（无论其 `targetSdkVersion` 为何），系统根据设备的 RAM 总容量引入强制性应用内存限制，在内存泄漏或异常进程引发系统级不稳定前执行强控与终止。
  2. 在进程终止追踪上，Android 17.0（API 级别 37.0）及 Android 17 QPR1（API 级别 37.1）中因内存限制器终止的会话，`ApplicationExitInfo.getReason()` 会返回 `REASON_OTHER` 并在 `getDescription()` 中包含 `"MemoryLimiter:AnonSwap"`；自 Android 17 QPR2（API 级别 37.2）起，`getReason()` 直接返回 `REASON_MEMORY_LIMITER`（值 `17`），且可配合 `ProfilingManager` 的 `TRIGGER_TYPE_ANOMALY` 触发器在触达上限时收集堆转储。
  3. 在短信动态密码（OTP）防劫持方面，Android 17 将原有的 `SMS Retriever` 格式延迟保护扩展至所有应用的 `WebOTP` 格式短信：若拥有读取短信权限的应用经域名验证并非该 `WebOTP` 消息的预期接收方，系统会扣留 `SMS_RECEIVED_ACTION` 广播并过滤短信提供程序数据库查询，延迟 3 小时后方允许访问（默认短信助理应用、已连接设备的配套应用等除外）。
  4. 同步对所有应用实施多项基础安全收敛：默认屏蔽跨资料环回流量（同一配置文件内不受影响）；对 Android 密钥库强制实施每应用密钥数量限制（以 API 37+ 为目标的非系统应用上限为 50,000 个密钥，其余应用及系统应用上限为 200,000 个，超限抛出 `KeyStoreException`）；计划在未来版本弃用 `usesCleartextTraffic`（要求迁移至网络安全配置）；并明确自 Android 18 起将停止向 `ACTION_SEND`、`ACTION_SEND_MULTIPLE`、`ACTION_IMAGE_CAPTURE` intent 目标应用隐式自动授予 URI 读写权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标 API 37+ 应用的 RemoteViews 微件位图封堵与权限交互收紧

* **行为序列与强迫交互**：
  1. 针对以 Android 17（API 级别 37）或更高版本为目标平台的应用，当通过 `AppWidgetManager.updateAppWidget` 传递 `RemoteViews` 更新桌面微件时，`system_server` 会逐个方向和大小存储桶核算载荷中所有图片的累计内存占用（涵盖 `RemoteViews.mBitmapCache` 中的内存中 `Bitmap` 以及 `Icon.TYPE_BITMAP` / `Icon.TYPE_ADAPTIVE_BITMAP` 图标，如 `setImageViewBitmap`、`Icon.createWithBitmap`、`Icon.createWithAdaptiveBitmap`、`ImageProvider(bitmap)`）。
  2. 系统将微件位图内存上限（`mMaxWidgetBitmapMemory`）设定为活跃显示配置的 `6 * width * height` 字节（即 `1.5 * 4 * width * height`，相当于全屏 `ARGB_8888` 缓冲区大小的 1.5 倍）。一旦超限，系统直接拒绝更新并抛出 `IllegalArgumentException`（目标 API 36 及以下应用则记录为 `Slog.w` 警告）；若传统 `AppWidgetProvider` 滥用 `AppWidgetManager.partiallyUpdateAppWidget` 替换图像，因旧缓存映像不会被逐出而更易超限拦截。
  3. 针对目标 API 37+ 应用，隐私与交互防护同步收紧：标准短信（未使用 `WebOTP` 或 `SMS Retriever` 格式的 OTP 短信）对非优先应用同样实施 3 小时访问延迟；强制执行 `ACCESS_LOCAL_NETWORK` 运行时权限（属于 `NEARBY_DEVICES` 权限组）或采用免权限隐私选择器管理本地网络访问；当用户使用外接键盘等实体输入设备输入密码时，系统按 `show_passwords_physical` 设置默认隐藏所有密码字符（取消末位字符回显），降低肩窥与大屏旁观风险；后台音频交互（播放、音频焦点请求、音量更改）强制要求运行具备“仅在使用时允许”（WIU）功能的前台服务（或具备精确闹钟权限且操作 `USAGE_ALARM` 音频流），否则静默失败或返回 `AUDIOFOCUS_REQUEST_FAILED`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统层抗篡改、数据视图隔离与遥测审计收敛

* **行为序列与强迫交互**：
  1. 在底层代码与组件抗篡改层面，以 Android 17（API 级别 37）+ 为目标的应用不可再修改 `static final` 字段（反射修改抛出 `IllegalAccessException`，通过 JNI 如 `SetStaticLongField()` 修改则直接导致应用崩溃）；通过 `System.load()` 加载的所有原生库文件必须标记为只读，否则抛出 `UnsatisfiedLinkError`；`IntentSender` 纳入后台 Activity 启动（BAL）限制，弃用 `MODE_BACKGROUND_ACTIVITY_START_ALLOWED` 而要求采用 `MODE_BACKGROUND_ACTIVITY_START_ALLOW_IF_VISIBLE` 等精细控制；默认启用证书透明度（CT）并在 TLS 握手中支持加密客户端 Hello（ECH）。
  2. 在联系人与屏幕内容防窃取方面，Contacts Provider 2（CP2）从数据视图中移除 `ACCOUNT_NAME`、`ACCOUNT_TYPE`、`ACCOUNT_TYPE_AND_DATA_SET` 等个人身份信息字段，且在无 `READ_CONTACTS` 权限访问 `ContactsContract.Data` 表时强制执行 `StrictColumns` 与 `StrictGrammar` 严格 SQL 校验；同时废弃 `ContentCaptureManager.setContentCaptureEnabled(false)`（不再停用内容捕获），需要限制系统或设备端捕获屏幕内容的窗口必须显式设置 `WindowManager.LayoutParams.FLAG_SECURE`。
  3. 终端运维与安全排查可借助 `ApplicationExitInfo` 中的 `REASON_MEMORY_LIMITER` / `"MemoryLimiter:AnonSwap"` 异常退出记录、`adb shell am memory-limiter status` 与 `adb shell dumpsys appwidget` 审计应用内存受限情况及桌面微件的序列化位图内存用量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 系统内存上限调试与异常退出遥测特征（Android 17 全应用）**：
  * `ApplicationExitInfo` 终止特征：17.0 / 17 QPR1 返回 `REASON_OTHER` + `getDescription()` 含 `"MemoryLimiter:AnonSwap"`；17 QPR2+ 直接返回 `REASON_MEMORY_LIMITER` (`17`)。
  * ADB 内存限制器调试子命令：
```bash
am memory-limiter ignore <uid>|none|all
am memory-limiter manual <pid> <limit>|max|none
am memory-limiter status
```
* **2. `RemoteViews` 微件位图内存硬上限拦截异常与窗口预算校验代码（API 37+）**：
  * 超出 `mMaxWidgetBitmapMemory` 时 `system_server` 抛出的典型异常：
```text
java.lang.IllegalArgumentException: RemoteViews for widget update exceeds maximum bitmap memory usage (used: XXXXX, max: YYYYY)
```
  * 微件序列化位图内存用量现场排查命令：
```bash
adb shell dumpsys appwidget
```
  * 官方基于 `WindowManager.currentWindowMetrics.bounds` 的活跃显示预算计算示例（Kotlin）：
```kotlin
private const val FALLBACK_MAX_BYTES = 15_000_000L

fun calculateWidgetMemoryCapBytes(context: Context): Long {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
        val wm = context.getSystemService(WindowManager::class.java)
            ?: return FALLBACK_MAX_BYTES
        val bounds = wm.currentWindowMetrics.bounds
        return 6L * bounds.width().toLong() * bounds.height().toLong()
    }
    val dm = context.resources.displayMetrics
    return 6L * dm.widthPixels.toLong() * dm.heightPixels.toLong()
}
```
* **3. 隐式 URI 授权审计与 `FLAG_SECURE` 窗口保护迁移代码**：
  * 使用 `StrictMode` 检测隐式 URI 权限授予（Kotlin）及日志过滤：
```kotlin
val policy = StrictMode.VmPolicy.Builder()
    .detectImplicitUriPermissionGrant()
    .penaltyLog()
    .build()
StrictMode.setVmPolicy(policy)
```
```bash
adb logcat | grep "Please set the grant explicitly in the app"
```
  * 显式授予读/写 URI 权限及替代 `setContentCaptureEnabled(false)` 的 `FLAG_SECURE` 设置：
```kotlin
intent.addFlags(
    Intent.FLAG_GRANT_READ_URI_PERMISSION or
    Intent.FLAG_GRANT_WRITE_URI_PERMISSION
)

window.setFlags(
    WindowManager.LayoutParams.FLAG_SECURE,
    WindowManager.LayoutParams.FLAG_SECURE
)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [行为变更：所有应用 (Android 17) - Android Developers](https://developer.android.com/about/versions/17/behavior-changes-all?hl=zh-cn)
  * [行为变更：以 Android 17 或更高版本为目标平台的应用 - Android Developers](https://developer.android.com/about/versions/17/behavior-changes-17?hl=zh-cn)
