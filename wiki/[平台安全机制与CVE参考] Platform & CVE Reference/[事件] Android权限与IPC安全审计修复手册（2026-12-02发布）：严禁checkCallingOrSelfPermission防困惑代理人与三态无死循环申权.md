# [事件] Android权限与IPC安全审计修复手册（2026-12-02发布）：严禁checkCallingOrSelfPermission防困惑代理人与三态无死循环申权

* **攻击类型**：高危权限诱导与跨进程边界绕过 · 自定义权限降级、过宽 URI 授权、调用方身份伪造、Bound Service 困惑代理人（Confused Deputy）、隐式广播劫持与死循环运行时申权
* **活跃时间与地区**：2026-12-02 发布（覆盖 Android 6.0 / API 23 至 Android 14 / API 34+ 生态权限与 IPC 安全审计规范） · 全球
* **涉事软件与样本**：手册示例包名、组件与类 `com.example.snippets.permission.*`（`ACCESS_SECURE_API`、`PARTNER_API`、`READ_DATA`、`WRITE_DATA`、`ACTION_SECRET_UPDATE`、`RECEIVE_SECRET_UPDATE`）、`com.example.partner`、`com.example.trusted_sender`、`SecureDataProvider`（`com.example.snippets.partnerprovider`）、`SecureDataService.kt`、`CallerVerifier`、`SecureBoundService`（`IMyService.Stub`）、`UriPermissionManager`、`RuntimePermissionsActivity`、`ProtectedReceiver`、`MediaPickerSnippets`、`LocationPermissionSnippets`、`PermissionErrorHandling`；示例签名证书 SHA-256 摘要 `103938ee4537e59e8ee792f654504fb8346fc6b346d0bbc4415fc339fcfc8ec1`、`A1B2C3D4E5F60708090A0B0C0D0E0F1011121314151617181920212223242526`；依赖库 `androidx.core:core-ktx`、`androidx.activity:activity-ktx`、`androidx.fragment:fragment-ktx`（无恶意样本哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单权限配置缺陷与 URI/组件权限面过度暴露

* **行为序列与强迫交互**：
  1. **弱自定义权限保护级别**：应用在 `AndroidManifest.xml` 中为私有 IPC 定义自定义 `<permission>` 时错误设置 `android:protectionLevel="normal"`、`"dangerous"` 或已弃用（API 23 起废弃）的 `"signatureOrSystem"`，导致未授权第三方应用可无限制声明并获取该权限。
  2. **通配符 URI 授权泄露**：`<provider>` 中包含 `<grant-uri-permission android:pathPrefix="/" />` 或 `pathPrefix=""`，将整个 ContentProvider 的全部路径数据暴露给第三方调用方，而非限定到具体共享子路径（如 `android:pathPrefix="/shared/"`）。
  3. **读写权限未拆分或缺失根级声明**：`<provider>` 仅使用泛化的 `android:permission` 或缺失独立的 `android:readPermission` 与 `android:writePermission`（或在拆分时未在 `<manifest>` 根节点以 `signature` / `signature|knownSigner` 显式声明对应 `<permission>`），造成只读调用方可执行写入操作，或只写调用方越权读取数据。
  4. **私有组件未显式关闭导出**：内部组件未显式配置 `android:exported="false"`，遗留可被外部应用触达的组件入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：IPC 调用方伪造、困惑代理人越权与广播劫持

* **行为序列与强迫交互**：
  1. **伪造 Intent 字符串绕过调用方校验**：服务端通过 `intent.getStringExtra("calling_package")`、`intent.getStringExtra("sender")`、`intent.getStringExtra("package")` 或 `getCallingPackage()` 读取包名，再用 `SignatureUtils.verifyPartnerPackage(this, callingPackage)` 校验证书。恶意应用只需在 Intent Extra 中伪造填入合法合作方包名 `"com.example.partner"`，校验逻辑实际核验的是磁盘上已安装的合法合作方签名，从而使恶意调用方成功冒名通过鉴权。
  2. **Bound Service 使用 `*CallingOrSelfPermission` 引发困惑代理人（Confused Deputy）**：Binder AIDL Stub 中误用 `checkCallingOrSelfPermission()` 或 `enforceCallingOrSelfPermission()`，或未在修改状态的 AIDL 方法（如 `modifyData`）内部执行方法级写权限校验。当调用发生在本地（非活跃 IPC 事务中，例如 `Service.onStartCommand()` / `Service.onBind()` 中 `Binder.getCallingUid()` 返回 `Process.myUid()`）或 `Binder.clearCallingIdentity()` 清除调用身份后，`*CallingOrSelfPermission` 会回退检查宿主应用自身的权限——由于宿主自身持有该权限，安全边界被直接绕过；而缺失方法级校验则会让仅具备只读绑定权限的调用方调用状态修改接口。
  3. **不安全广播与 `PendingIntent` 身份误用**：发送端调用 `sendBroadcast(intent)` 未指定 `intent.setPackage(...)` 或接收权限，导致数据被截获或指令被伪造；而在 API 33 及以下设备上，若接收端误用 `PendingIntent.getCreatorPackage()` 或 `PendingIntent.getCreatorUid()` 验证广播/IPC 发送方，任何获取到受信任应用 `PendingIntent` 的恶意应用均可附加并发送该 `PendingIntent` 完成身份冒充。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行时权限死循环逼权、后台定位混申与状态缓存失效

* **行为序列与强迫交互**：
  1. **违背三态流程的死循环申权**：应用缺失 `shouldShowRequestPermissionRationale()` 判断、未处理“不再询问/永久拒绝”状态，在用户拒绝授权后立即循环重弹系统权限框，持续施压胁迫用户同意授权；且在永久拒绝后未引导用户前往系统应用详情页（`Settings.ACTION_APPLICATION_DETAILS_SETTINGS`），导致功能不可恢复或交互卡死。
  2. **前后台定位权限同时申请**：在单次请求中同时传入 `arrayOf(ACCESS_FINE_LOCATION, ACCESS_BACKGROUND_LOCATION)`，在 Android 11（API 30）及更高版本上直接被系统拒绝。
  3. **媒体选择过度索权**：仅需用户选取照片/视频却申请宽泛的 `READ_EXTERNAL_STORAGE` 或 `READ_MEDIA_IMAGES` 存储权限，而非采用零权限的照片选择器（`ActivityResultContracts.PickVisualMedia`）。
  4. **内存缓存权限状态**：将授权状态缓存在内存变量（如 `var cachedLocationPermissionGranted = ...`）中，当系统一次性权限过期或用户在后台撤销权限时，应用未动态校验即调用受保护 API，触发未捕获的 `SecurityException` 或状态错乱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：官方安全审计与全链路修复基线（11 类高危项闭环）

* **行为序列与强迫交互**：
  1. **密码学调用方校验（`CallerVerifier`）**：彻底移除所有基于 Intent Extra 字符串的包名校验，在活跃 Binder IPC 事务中通过 `Binder.getCallingUid()` 获取真实 UID，显式拒绝 `callingUid == Process.myUid()`，并在 API 28+ 调用 `PackageManager.hasSigningCertificate(callingUid, certBytes, PackageManager.CERT_INPUT_SHA256)`（低版本回退 `getPackagesForUid` + `MessageDigest("SHA-256")`）验证调用方证书摘要。
  2. **Binder 方法级强制鉴权（`SecureBoundService`）**：在所有修改状态的 AIDL Stub 方法内强制调用 `enforceCallingPermission()` 或 `checkCallingPermission()`，严禁使用 `*CallingOrSelfPermission()`。
  3. **自定义权限与粒度化 URI 管控（`UriPermissionManager`）**：私有组件设为 `exported="false"`；自定义权限设为 `signature` 或 `signature|knownSigner`（API 31+ `android:knownCerts`）；替换 `pathPrefix="/"` 为精确子路径（如 `/shared/`）；运行时使用 `grantUriPermission`、`takePersistableUriPermission`、`releasePersistableUriPermission`、定期审计 `contentResolver.persistedUriPermissions`，并在传输完成后调用 `revokeUriPermission` 立即收权。
  4. **安全三态运行时申权与无状态校验**：按“检查授权状态（`ContextCompat.checkSelfPermission`） → 解释弹窗（`shouldShowRequestPermissionRationale`） → 发起请求（`ActivityResultContracts.RequestPermission`） → 永久拒绝跳系统设置（`ACTION_APPLICATION_DETAILS_SETTINGS`）”三态流实现，无死循环重试；以 `PickVisualMedia` 替代宽存储权限；前后台定位分步顺序申请；每次调用前动态验权并捕获 `SecurityException`。
  5. **Android 14+ 广播发送方身份共享**：发送端设置显式 `setPackage()`、接收权限及 `BroadcastOptions.setShareIdentityEnabled(true)`（API 34+），接收端校验 `sentFromPackage`；API 33 及以下通过 `signature` / `signature|knownSigner` 保护 `<receiver>` 或改用绑定 `Service` / `ContentProvider` 校验 `Binder.getCallingUid()`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 易受攻击的伪造包名校验 vs 密码学 `CallerVerifier` 修复实现**

```kotlin
// VULNERABLE PATTERN: DO NOT DO THIS
val callingPackage = intent?.getStringExtra("calling_package")
if (callingPackage != null && SignatureUtils.verifyPartnerPackage(this, callingPackage)) {
    // A malicious app passes "com.example.partner" in the extra.
    // The signature check verifies the installed partner on disk, but the CALLER was malicious!
}
```

```kotlin
object CallerVerifier {
    private const val TRUSTED_PARTNER_SHA256 =
        "A1B2C3D4E5F60708090A0B0C0D0E0F1011121314151617181920212223242526"

    fun isCallerAuthorized(context: Context): Boolean {
        val callingUid = Binder.getCallingUid()
        if (callingUid == android.os.Process.myUid()) return false

        val pm = context.packageManager
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            val certBytes = hexStringToByteArray(TRUSTED_PARTNER_SHA256)
            return pm.hasSigningCertificate(
                callingUid,
                certBytes,
                PackageManager.CERT_INPUT_SHA256
            )
        }
        val callingPackages = pm.getPackagesForUid(callingUid) ?: return false
        for (pkg in callingPackages) {
            if (verifyPackageSignature(pm, pkg)) return true
        }
        return false
    }

    @Suppress("DEPRECATION")
    private fun verifyPackageSignature(pm: PackageManager, packageName: String): Boolean {
        return try {
            val packageInfo = pm.getPackageInfo(packageName, PackageManager.GET_SIGNATURES)
            val signatures = packageInfo.signatures ?: return false
            for (sig in signatures) {
                val digest = java.security.MessageDigest.getInstance("SHA-256")
                    .digest(sig.toByteArray())
                val hex = digest.joinToString("") { "%02X".format(it) }
                if (hex.equals(TRUSTED_PARTNER_SHA256, ignoreCase = true)) return true
            }
            false
        } catch (e: PackageManager.NameNotFoundException) {
            false
        }
    }

    private fun hexStringToByteArray(s: String): ByteArray {
        val len = s.length
        val data = ByteArray(len / 2)
        for (i in 0 until len step 2) {
            data[i / 2] = ((Character.digit(s[i], 16) shl 4) +
                    Character.digit(s[i + 1], 16)).toByte()
        }
        return data
    }
}
```

* **2. Bound Service 防困惑代理人与签名级 ContentProvider 拆分声明**

```kotlin
class SecureBoundService : Service() {
    private val binder = object : IMyService.Stub() {
        override fun getData(): String = "Confidential Data"

        override fun modifyData(newData: String) {
            // NEVER use checkCallingOrSelfPermission or enforceCallingOrSelfPermission.
            this@SecureBoundService.enforceCallingPermission(
                "com.example.snippets.permission.WRITE_DATA",
                "Caller lacks WRITE_DATA permission"
            )
            updateInternalState(newData)
        }
    }

    override fun onBind(intent: Intent?): IBinder = binder
    private fun updateInternalState(data: String) {}
}
```

```xml
<permission
    android:name="com.example.snippets.permission.READ_DATA"
    android:protectionLevel="signature" />
<permission
    android:name="com.example.snippets.permission.WRITE_DATA"
    android:protectionLevel="signature" />

<provider
    android:name=".permissions.SecureDataProvider"
    android:authorities="com.example.snippets.partnerprovider"
    android:exported="true"
    android:readPermission="com.example.snippets.permission.READ_DATA"
    android:writePermission="com.example.snippets.permission.WRITE_DATA"
    android:grantUriPermissions="true">
    <grant-uri-permission android:pathPrefix="/shared/" />
</provider>
```

* **3. 三态无死循环运行时权限流与 Android 14+ 广播发送方鉴权**

```kotlin
class RuntimePermissionsActivity : ComponentActivity() {
    private val cameraLauncher =
        registerForActivityResult(ActivityResultContracts.RequestPermission()) { isGranted ->
            if (isGranted) {
                startCameraPreview()
            } else if (!shouldShowRequestPermissionRationale(Manifest.permission.CAMERA)) {
                val intent = Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS).apply {
                    data = Uri.fromParts("package", packageName, null)
                }
                startActivity(intent)
            } else {
                showSnackbar("Camera permission is required to preview camera feed.")
            }
        }

    fun requestCameraPermissionSafely() {
        val permission = Manifest.permission.CAMERA
        when {
            ContextCompat.checkSelfPermission(this, permission) == PackageManager.PERMISSION_GRANTED ->
                startCameraPreview()
            shouldShowRequestPermissionRationale(permission) ->
                showRationaleDialog(permission)
            else ->
                cameraLauncher.launch(permission)
        }
    }
}
```

```kotlin
// Android 14+ (API 34+) 广播发送方身份共享与接收端校验
if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
    val options = BroadcastOptions.makeBasic().apply {
        setShareIdentityEnabled(true)
    }.toBundle()
    sendBroadcast(intent, "com.example.snippets.permission.RECEIVE_SECRET_UPDATE", options)
}

// Receiver 端校验 sentFromPackage
if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
    val sender = sentFromPackage
    if (sender != "com.example.trusted_sender") return
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android permission security: Audit and remediation guide - Android Developers](https://developer.android.com/agents/skills/security/android-permissions-security/skill)
