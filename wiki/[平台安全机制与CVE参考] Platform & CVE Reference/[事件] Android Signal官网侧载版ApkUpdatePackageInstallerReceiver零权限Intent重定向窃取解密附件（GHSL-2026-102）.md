# [事件] Android Signal官网侧载版ApkUpdatePackageInstallerReceiver零权限Intent重定向窃取解密附件（GHSL-2026-102）

* **攻击类型**：Android 未受保护导出广播接收器与 Intent 重定向越权委托读取（CWE-668：Exposure of Resource to Wrong Sphere，零权限本地应用借侧载自更新接收器重定向启动 Activity 并委托 `ContentProvider` 读权限）
* **活跃时间与地区**：2026 年 3 月 28 日通报 `security@signal.org`，2026 年 3 月 31 日 Signal 团队提交修复并将官网侧载 APK 更新至 `v8.4.2` · 全球使用 Signal 官网侧载版（`website` 渠道，主要面向无 Google Play 或规避 Google 服务的设备，如去谷歌化手机或 Play 不可用地区）的 Android 用户 · 受影响版本 `>= v6.38.0` 且 `< v8.4.2`（实测验证版本 `v8.4.1`，Play Store 与 GitHub 发行版不受影响）
* **涉事软件与样本**：受影响应用 `Signal-Android` 官网侧载版（`website` flavor，分发页 `https://signal.org/android/apk`，更新轮询端点 `https://updates.signal.org/android/latest.json`，应用包名/Authority 前缀 `org.thoughtcrime.securesms`，最低支持系统 Android 6.0 / `minSdk = 23`）；涉事组件 `.apkupdate.ApkUpdatePackageInstallerReceiver`（`android:exported="true"`）、`.providers.PartProvider`（`android:authorities="${applicationId}.part"`、`android:exported="false"`、`android:grantUriPermissions="true"`）、`KeyCachingService.isLocked()`、`SettingsValues.java`、`ApkUpdateNotifications.showInstallPrompt()`、`PartUriParser`、`AttachmentId`；可被顺带启动的非导出内部 Activity 包括 `ConversationActivity`、`WebRtcCallActivity` 等

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：零权限恶意应用驻留与后台启动限制规避

* **行为序列与强迫交互**：
  1. 攻击者在受害者设备上安装同机恶意应用，该恶意应用无需声明任何 Android 敏感权限（zero declared permissions）。
  2. 在 Android 6–9 设备上系统不存在后台 Activity 启动限制（BAL），攻击者可直接触发后续重定向；在 Android 10 及以上（SDK 29+）设备上，系统默认拦截无可见界面进程从广播接收器发起的 `startActivity()`，但恶意应用可通过先使用 Signal 的启动 Intent 调用 `startActivity` 将 Signal 切至前台，或周期性发送广播等待用户主动打开 Signal，从而绕过 BAL 缓解机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：向未校验导出接收器投递畸形更新广播

* **行为序列与强迫交互**：
  1. 恶意应用针对 Signal 官网侧载版专有的自更新组件 `.apkupdate.ApkUpdatePackageInstallerReceiver` 构造显式广播 Intent（该接收器在 `AndroidManifest.xml` 中设为 `android:exported="true"`，既无 `android:permission` 权限约束与 `<intent-filter>`，代码内部也未验证发送方身份）。
  2. 恶意应用故意省略 `PackageInstaller.EXTRA_STATUS` 参数，使 `onReceive()` 读取到的默认值落入 `-1`（对应 `PackageInstaller.STATUS_PENDING_USER_ACTION`），从而将执行流导入 `handlePendingUserAction()`。
  3. 恶意应用将 `EXTRA_USER_INITIATED`（`signal.user_initiated`）设为 `true` 以绕过仅弹出安装通知的安全回退分支，并在 `Intent.EXTRA_INTENT` 中嵌入指向攻击者自身 Activity 的内层 Intent，同时设置 `FLAG_GRANT_READ_URI_PERMISSION` 标志并在 `ClipData` 中附加可枚举的附件 URI（格式 `content://org.thoughtcrime.securesms.part/part/<id>`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：未净化 Intent 重定向与 Signal UID 权限委托

* **行为序列与强迫交互**：
  1. `handlePendingUserAction()` 调用 `getParcelableExtraCompat(Intent.EXTRA_INTENT, Intent::class.java)` 原样提取内层 `promptIntent`，未对目标组件、Data URI、ClipData 或标志位执行任何合法性校验。
  2. 代码执行 `promptIntent.apply` 并调用 `addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)`；由于 `addFlags()` 采用按位或运算，攻击者预设的 `FLAG_GRANT_READ_URI_PERMISSION` 被完整保留（若使用 `setFlags()` 则会覆盖清除）。
  3. Signal 进程以自身 `UID`（同时也是 `PartProvider` 的宿主进程）执行 `context.startActivity(promptIntent)`，Android 系统因此认可并授予攻击者 Activity 对 `PartProvider` 中指定 URI 的读取权限（同一原语亦可被用于启动 Signal 任意 `exported="false"` 内部页面，如 `ConversationActivity`、`WebRtcCallActivity`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：默认锁检查失效下顺序枚举窃取全量解密附件

* **行为序列与强迫交互**：
  1. 攻击者 Activity 被拉起后打开被授权的 `PartProvider` URI，并按数据库顺序行号枚举 `content://org.thoughtcrime.securesms.part/part/1`、`.../part/2`、`.../part/3` 等全表附件路径。
  2. `PartProvider.openFile()` 仅检查 `KeyCachingService.isLocked()`；而在 Signal 默认配置（`SettingsValues.java`）中 `PASSPHRASE_DISABLED` 默认为 `true`、`SCREEN_LOCK_ENABLED` 默认为 `false`，导致 `isLocked()` 表达式结果恒为 `false`（仅当用户在 `Settings > Privacy > Screen lock` 手动开启屏幕锁并处于锁定状态时返回 `true` 并拦截返回 `null`）。
  3. `PartProvider.openFile()` 通过 `getParcelStreamProxyForAttachment()` 直接向攻击者回传完全解密的附件字节流，使攻击者无感窃取 Signal 加密数据库中的全部已解密内容，包括：联系人收发的全部照片与视频、全部文档与文件、全部语音消息、贴纸与 GIF、尚未清理的阅后即焚（disappearing messages）磁盘残留附件，以及尚未查看的一次性查看媒体（View-once media）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **入口清单配置（`AndroidManifest.xml`，仅存在于 `website` 自更新变体）**：
  * 未受保护的导出广播接收器与启用 `grantUriPermissions` 的私有附件提供者：
```xml
<receiver
    android:name=".apkupdate.ApkUpdatePackageInstallerReceiver"
    android:exported="true" />

<provider
    android:name=".providers.PartProvider"
    android:authorities="${applicationId}.part"
    android:exported="false"
    android:grantUriPermissions="true" />
```
* **广播接收与未净化 Intent 重定向（`ApkUpdatePackageInstallerReceiver.kt`）**：
  * 默认状态码 `-1` 命中 `STATUS_PENDING_USER_ACTION`，伪造 `EXTRA_USER_INITIATED=true` 后经 `addFlags()` 保留 `FLAG_GRANT_READ_URI_PERMISSION` 并以 Signal UID 启动任意内层 Intent：
```kotlin
override fun onReceive(context: Context, intent: Intent?) {
    val statusCode: Int = intent?.getIntExtra(PackageInstaller.EXTRA_STATUS, -1) ?: -1
    val userInitiated = intent?.getBooleanExtra(EXTRA_USER_INITIATED, false) ?: false
    when (statusCode) {
        // ...
        PackageInstaller.STATUS_PENDING_USER_ACTION ->
            handlePendingUserAction(context, userInitiated, intent!!)
        // ...
    }
}

private fun handlePendingUserAction(
    context: Context,
    userInitiated: Boolean,
    intent: Intent
) {
    val downloadId = intent.getLongExtra(EXTRA_DOWNLOAD_ID, -2)
    if (!userInitiated) {
        ApkUpdateNotifications.showInstallPrompt(context, downloadId)
        return // ← safe path: just shows a notification
    }

    val promptIntent: Intent? =
        intent.getParcelableExtraCompat(Intent.EXTRA_INTENT, Intent::class.java)
    if (promptIntent == null) {
        ApkUpdateNotifications.showInstallPrompt(context, downloadId)
        return
    }

    promptIntent.apply {
        putExtra(Intent.EXTRA_NOT_UNKNOWN_SOURCE, true)
        putExtra(Intent.EXTRA_INSTALLER_PACKAGE_NAME, "com.android.vending")
        addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
    }
    context.startActivity(promptIntent) // ← launches attacker's intent
}

fun <T : Parcelable> Intent.getParcelableExtraCompat(key: String, clazz: Class<T>): T? {
    return if (Build.VERSION.SDK_INT >= 33) {
        this.getParcelableExtra(key, clazz)
    } else {
        this.getParcelableExtra(key)
    }
}
```
* **附件解密输出与顺序行号解析（`PartProvider.java` & `PartUriParser`）**：
  * `PartUriParser` 仅提取 URI 末尾顺序自增的数据库行号 `rowId`，`openFile()` 在未锁定状态下直接返回解密流：
```java
public ParcelFileDescriptor openFile(@NonNull Uri uri, @NonNull String mode)
    throws FileNotFoundException {
    if (KeyCachingService.isLocked(getContext())) {
        Log.w(TAG, "masterSecret was null, abandoning.");
        return null;
    }
    // ...
    if (uriMatcher.match(uri) == SINGLE_ROW) {
        final PartUriParser partUri = new PartUriParser(uri);
        return getParcelStreamProxyForAttachment(partUri.getPartId());
    }
    throw new FileNotFoundException("Request for bad part.");
}
```
```kotlin
class PartUriParser(private val uri: Uri) {
    val partId: AttachmentId get() = AttachmentId(id)
    private val id: Long get() = ContentUris.parseId(uri)
}

data class AttachmentId(@JsonProperty("rowId") @JvmField val id: Long)
```
* **默认配置下失效的锁状态校验（`KeyCachingService.java` & `SettingsValues.java`）**：
  * 由于 `PASSPHRASE_DISABLED` 默认为 `true` 且 `SCREEN_LOCK_ENABLED` 默认为 `false`，默认配置下 `isLocked()` 恒为 `false`：
```java
public static synchronized boolean isLocked(Context context) {
    boolean locked = masterSecret == null
        && (!SignalStore.settings().getPassphraseDisabled()
            || SignalStore.settings().getScreenLockEnabled());
    return locked;
}
```
```java
public boolean getPassphraseDisabled() {
    return getBoolean(PASSPHRASE_DISABLED, true); // default: true (passphrase IS disabled)
}

public boolean getScreenLockEnabled() {
    return getBoolean(SCREEN_LOCK_ENABLED, false); // default: false (screen lock NOT enabled)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2026-102 — Unauthorized Exfiltration of Decrypted Attachments in Signal-Android Through Intent Redirection](https://securitylab.github.com/advisories/GHSL-2026-102_Android_SignalApp)
