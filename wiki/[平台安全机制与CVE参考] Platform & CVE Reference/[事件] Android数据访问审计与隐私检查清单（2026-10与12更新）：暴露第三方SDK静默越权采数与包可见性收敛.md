# [事件] Android数据访问审计与隐私检查清单（2026-10与12更新）：暴露第三方SDK静默越权采数与包可见性收敛

* **攻击类型**：内嵌第三方 SDK / 依赖库静默越权采数（寄生访问位置、通讯录、设备硬件标识及异步监听器回调）与跨应用信息侦察收敛
* **活跃时间与地区**：2026 年 10 月 28 日更新《Audit access to data》、2026 年 12 月 3 日更新《Privacy checklist》（技术机制涵盖 Android 9 / API 28 至 Android 12 / API 31+） · 全球
* **涉事软件与样本**：Android 数据访问审计与隐私治理接口：`AppOpsManager.OnOpNotedCallback`（`onNoted`、`onSelfNoted`、`onAsyncNoted`）、`SyncNotedAppOp`、`AsyncNotedAppOp`、`createAttributionContext()`、`<attribution>` 清单标签；系统治理机制：Android 12 隐私仪表盘（Privacy Dashboard）、包可见性声明（Package visibility）、分区存储（Scoped storage）、应用休眠（App hibernation）、Companion Device Manager、IMEI / 设备序列号限制（Android 10+ 触发 `SecurityException`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用集成第三方 SDK 与过度权限申请暴露面
* **行为序列与强迫交互**：
  1. 宿主应用在开发过程中引入第三方依赖库或 SDK，或在启动阶段集中请求过多运行时权限，而非在用户实际触发相关功能时按需申请并解释用途（违反最小权限原则）。
  2. 一旦用户向宿主应用授予位置、存储、通讯录、麦克风或相机等敏感权限，内嵌在同一进程中的第三方 SDK 即自动继承这些已授权能力；在终端用户视角下，第三方 SDK 发起的所有隐私访问都会直接归因于宿主应用本身。
  3. 传统模式下，若恶意或越权 SDK 在独立线程、后台任务或注册监听器回调中静默读取敏感数据，宿主应用与安全审计方极难区分该调用究竟源自宿主业务逻辑还是第三方 SDK。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：第三方 SDK 静默采数、持久标识符追踪与后台传感器窃密
* **行为序列与强迫交互**：
  1. **同步/异步静默采数**：第三方 SDK 在运行线程直接调用敏感 API，或通过注册监听器（如位置回调 `LocationManager`）在后续异步事件触发时暗中收割用户位置等隐私数据。
  2. **跨应用设备指纹与文件扫盘**：旧版应用中依赖 IMEI、设备序列号等不可重置硬件标识符进行跨应用追踪，或在未受限的外部存储中扫描其他应用文件及已安装应用列表。
  3. **后台静默采集与日志泄露**：部分应用尝试在后台无前台 UI 交互时启动前台服务调用定位、读取麦克风/相机，或直接将敏感用户数据写入 Logcat 日志及未受保护的隐式 Intent 中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：Data Access Auditing 回调捕获与归因标签（Attribution Tag）精准溯源
* **行为序列与强迫交互**：
  1. 自 Android 11（API Level 30）起，宿主可在 `Application.onCreate()` 或 `Activity.onCreate()` 中注册 `AppOpsManager.OnOpNotedCallback`，系统会在每次隐私数据访问发生所在线程实时触发回调，通过线程调用栈（`Throwable().stackTrace`）即可直接识别发起访问的是宿主自身代码还是第三方 SDK：
     - `onNoted(SyncNotedAppOp)`：捕获应用或 SDK 在同步 API 调用期间发生的隐私访问。
     - `onAsyncNoted(AsyncNotedAppOp)`：捕获非同步 API 调用期间（如已注册的定位监听器回调触发时）的异步隐私访问，并通过 `asyncNotedAppOp.message` 获取监听器的 `system-identity-hash` 等上下文详情。
     - `onSelfNoted(SyncNotedAppOp)`：捕获应用向 `noteOp()` 传入自身 UID 的特殊访问场景。
  2. 自 Android 12（API Level 31）起，开发者在 `AndroidManifest.xml` 中使用 `<attribution android:tag="..." android:label="..." />` 声明归因标签，并通过 `createAttributionContext("sharePhotos")` 绑定到具体业务模块；回调返回的 `attributionTag` 会精确标明触发源（若未在清单中声明或属于未归因的主程序/第三方调用，则返回 `null` 并在 Logcat 记录提示），从而暴露未报备的静默采数行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统硬性权限收敛、隐私仪表盘审计与异常阻断
* **行为序列与强迫交互**：
  1. **标识符与存储/可见性硬阻断**：针对 Android 10（API 29）及以上目标版本，任何企图读取 IMEI 或设备序列号的行为直接抛出 `SecurityException`（强制改用应用私有 GUID、同开发者共享的 SSAID 或仅限广告用途且受限的 Advertising ID）；外部存储默认收敛为分区存储（Scoped storage）；Android 11（API 30）起默认隐藏其他已安装应用，必须显式声明包可见性需求。
  2. **后台传感与休眠收敛**：Android 9（API 28）起全面禁止应用在后台访问麦克风与相机；Android 10+ 支持“仅在使用期间允许定位”，可通过 Companion Device Manager 免定位权限完成蓝牙/Wi-Fi 配对；Android 11+ 对数月未交互应用自动启用应用休眠（App hibernation）。
  3. **用户侧透明审计与优雅降级**：Android 12（API 31）系统设置中的 **Privacy Dashboard（隐私仪表盘）** 向用户展示各应用调用定位、麦克风和相机的精确时间与用途说明，配合前台实时麦克风/相机指示器、Google Play 显著披露与 Data safety 声明表单，以及被多次拒绝后的权限请求忽略与功能优雅降级机制，彻底压缩隐藏 SDK 的越权生存空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **注册 `AppOpsManager.OnOpNotedCallback` 与 `attributionTag` 审计回调（Kotlin）**：
```kotlin
val appOpsCallback = object : AppOpsManager.OnOpNotedCallback() {
    private fun logPrivateDataAccess(
        opCode: String,
        attributionTag: String,
        trace: String
    ) {
        Log.i(MY_APP_TAG, "Private data accessed. " +
            "Operation: $opCode\n " +
            "Attribution Tag: $attributionTag\nStack Trace:\n$trace")
    }

    override fun onNoted(syncNotedAppOp: SyncNotedAppOp) {
        logPrivateDataAccess(
            syncNotedAppOp.op,
            syncNotedAppOp.attributionTag,
            Throwable().stackTrace.toString()
        )
    }

    override fun onSelfNoted(syncNotedAppOp: SyncNotedAppOp) {
        logPrivateDataAccess(
            syncNotedAppOp.op,
            syncNotedAppOp.attributionTag,
            Throwable().stackTrace.toString()
        )
    }

    override fun onAsyncNoted(asyncNotedAppOp: AsyncNotedAppOp) {
        logPrivateDataAccess(
            asyncNotedAppOp.op,
            asyncNotedAppOp.attributionTag,
            asyncNotedAppOp.message
        )
    }
}

val appOpsManager = getSystemService(AppOpsManager::class.java) as AppOpsManager
appOpsManager.setOnOpNotedCallback(mainExecutor, appOpsCallback)
```

* **`AndroidManifest.xml` 归因标签声明与上下文创建（Android 12 / API 31+）**：
```xml
<manifest ...>
    <attribution
        android:tag="sharePhotos"
        android:label="@string/share_photos_attribution_label" />
    ...
</manifest>
```
```kotlin
class SharePhotoLocationActivity : AppCompatActivity() {
    lateinit var attributionContext: Context

    override fun onCreate(savedInstanceState: Bundle?) {
        attributionContext = createAttributionContext("sharePhotos")
    }

    fun getLocation() {
        val locationManager = attributionContext.getSystemService(
            LocationManager::class.java
        ) as LocationManager
        // Use "locationManager" to access device location information.
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Audit access to data | Privacy - Android Developers](https://developer.android.com/privacy-and-security/audit-data-access)
  * [Privacy checklist - Android Developers](https://developer.android.com/privacy-and-security/about)
