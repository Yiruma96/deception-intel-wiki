# [事件] Android 12+蓝牙权限拆分规范（BLUETOOTH_SCAN与BLUETOOTH_CONNECT与neverForLocation，2026-11更新）：防间谍软件借蓝牙扫描隐蔽推导室内定位

* **攻击类型**：高危权限诱导与隐蔽位置侧信道规避（在 Android 12/API 31 引入精细化蓝牙权限拆分之前，应用扫描蓝牙必须绑定 `ACCESS_FINE_LOCATION`；即便拆分后，若应用以「连接/扫描附近蓝牙设备」名义请求 `BLUETOOTH_SCAN` 运行时权限却刻意省略 `android:usesPermissionFlags="neverForLocation"` 标志，即可利用扫描结果中保留的 BLE 信标信息隐蔽推导用户物理位置，规避直接索要 GPS 精确定位的用户警觉）
* **活跃时间与地区**：全球范围（Android 12 / API 级别 31 起全平台生效；《iOS to Android: Comprehensive Bluetooth LE》迁移参考与《蓝牙权限》官方规范持续更新至 2026 年 11 月）。影响范围：覆盖所有搭载 Android 12（API 31）及以上版本的终端及以 API 31+ 为目标平台的应用（同时兼容 Android 8.0+ `CompanionDeviceManager` 与 Android 10/11 后台扫描过渡约束）。
* **涉事软件与样本**：
  * **系统权限与属性机制**：
    * Android 12+（API 31+）运行时蓝牙权限组（系统弹窗统一提示访问「附近的设备」）：`android.permission.BLUETOOTH_SCAN`（查找/扫描蓝牙或 BLE 外围设备）、`android.permission.BLUETOOTH_CONNECT`（与已配对蓝牙设备通信）、`android.permission.BLUETOOTH_ADVERTISE`（使本机可被其他蓝牙设备发现）。
    * 关键防定位声明属性：`android:usesPermissionFlags="neverForLocation"`（仅当可坚定声明绝不利用蓝牙扫描结果推导物理位置时配置于 `BLUETOOTH_SCAN`，系统据此从扫描结果中过滤可暴露位置的特定 BLE 信标）。
    * 位置与旧版兼容权限：`android.permission.ACCESS_FINE_LOCATION`（Android 11 及更低版本扫描必需，或 Android 12+ 需借蓝牙扫描推导位置时必需；非定位应用需设为 `android:maxSdkVersion="30"` 或移除）、`android.permission.ACCESS_BACKGROUND_LOCATION`（Android 10/API 29 与 Android 11 后台服务蓝牙发现必需）、`android.permission.BLUETOOTH` 与 `android.permission.BLUETOOTH_ADMIN`（仅作用于旧版设备，目标 Android 12+ 应用需声明 `android:maxSdkVersion="30"`）。
  * **替代系统托管组件与后台约束**：`CompanionDeviceManager`（CDM，Android 8.0/API 26 起由系统代为展示配对选择器界面 `AssociationRequest`，无需请求位置信息权限）、`BluetoothLeScanner.startScan()` 搭配 `PendingIntent` 后台唤醒扫描、Android 14（API 34）及以上长连接前台服务类型 `android:foregroundServiceType="connectedDevice"`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：旧版权限捆绑与高警觉 GPS 权限索取阻力

* **行为序列与强迫交互**：
  1. 在 Android 11（API 30）及更低版本体系中，系统认为蓝牙扫描结果可用于收集用户位置信息，因此任何需要发现本地传统蓝牙或低功耗蓝牙（BLE）外设的应用，除在清单文件声明 `BLUETOOTH` 与 `BLUETOOTH_ADMIN` 外，还必须同时申请运行时危险权限 `ACCESS_FINE_LOCATION`（若涉及 Android 10/11 后台服务扫描，还须额外声明 `ACCESS_BACKGROUND_LOCATION`）。
  2. 对非导航、非地图类的普通工具或灰产追踪应用而言，直接向用户弹出「精确位置信息」或「始终允许后台定位」授权框极易触发用户警觉并遭拒绝。
  3. 另一方面，对仅需连接手环、耳机等可穿戴外设的合法应用而言，旧版捆绑位置权限也迫使用户在「可用外设」与「交出物理位置」之间二选一。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 12+ 精细权限拆分与 `neverForLocation` 声明分叉

* **行为序列与强迫交互**：
  1. 自 Android 12（API 31）起，Google 将蓝牙相关能力拆分为 `BLUETOOTH_SCAN`、`BLUETOOTH_ADVERTISE` 和 `BLUETOOTH_CONNECT` 三项运行时权限；当应用请求其中任意权限时，系统仅弹出请求访问「附近的设备（Nearby devices）」权限对话框，不再默认捆绑展示位置权限提示。
  2. 系统同时在 `BLUETOOTH_SCAN` 上提供关键安全门控属性 `android:usesPermissionFlags="neverForLocation"`：
     * **合规非定位路径**：应用在清单声明 `BLUETOOTH_SCAN` 时附上 `android:usesPermissionFlags="neverForLocation"`，并将 `ACCESS_FINE_LOCATION` 限制为 `android:maxSdkVersion="30"`（或直接移除）。系统随即在扫描回调中过滤掉可能泄漏地理位置的特定 BLE 信标。
     * **定位/侧信道路径**：若应用声称需要用蓝牙扫描推导物理位置，或刻意不在 `BLUETOOTH_SCAN` 声明中加入 `neverForLocation`，则不仅无法享受系统信标过滤保护，且官方迁移规范明确指出：在 Android 12+ 上若应用不基于蓝牙扫描推导位置却未设置 `neverForLocation` 而请求 `ACCESS_FINE_LOCATION`，将直接触发 Google Play 政策违规（Google Play policy violations）。
  3. 此外，对于不需要蓝牙推导位置但仍省略 `neverForLocation` 的应用，一旦联合引导用户授予「附近的设备」与位置权限，即可完整保留周边 BLE 信标的原始扫描结果。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：运行时静默扫描周边 BLE 信标与持续连接维持

* **行为序列与强迫交互**：
  1. 获批 `BLUETOOTH_SCAN` 与 `BLUETOOTH_CONNECT` 后，应用可在运行时通过 `BluetoothAdapter.bluetoothLeScanner` 构造 `ScanFilter` 与 `ScanSettings`（支持 `SCAN_MODE_LOW_POWER`、`SCAN_MODE_BALANCED`、`SCAN_MODE_LOW_LATENCY` 及不过滤重复广播的 `CALLBACK_TYPE_ALL_MATCHES`）调用 `scanner.startScan(...)` 持续收集周围外设与 BLE 信标的 `BluetoothDevice` 及信号强度 `rssi`。
  2. 为实现低功耗后台持续感知，应用可利用 `BluetoothLeScanner.startScan()` 配合 `PendingIntent` 让系统在发现匹配信标或设备时自动唤醒应用，或进一步通过 `device.connectGatt(...)` 与前台服务（Android 14+ 须声明 `foregroundServiceType="connectedDevice"`）保持长期 GATT 会话并订阅特征值通知（`setCharacteristicNotification` 与写入 `00002902-0000-1000-8000-00805f9b34fb` 描述符）。
  3. 相比之下，系统推荐的隐私最小化替代方案 `CompanionDeviceManager`（CDM，Android 8.0+）由系统接管配对选择器 UI（`AssociationRequest` + `BluetoothLeDeviceFilter`），应用在用户手动点选单个目标设备前无法遍历周边全量信标列表，从而从根本上切断借扫描侧信道推导室内定位的通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **合规非定位声明 vs 保留定位推导能力清单对比（Android 12+ / API 31+）**：

```xml
<!-- 合规非定位场景：显式声明 neverForLocation 过滤位置信标，并限制旧版定位权限至 API 30 -->
<manifest>
    <uses-permission
        android:name="android.permission.BLUETOOTH"
        android:maxSdkVersion="30" />
    <uses-permission
        android:name="android.permission.BLUETOOTH_ADMIN"
        android:maxSdkVersion="30" />

    <uses-permission
        android:name="android.permission.BLUETOOTH_SCAN"
        android:usesPermissionFlags="neverForLocation" />
    <uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />

    <uses-permission
        android:name="android.permission.ACCESS_FINE_LOCATION"
        android:maxSdkVersion="30" />
</manifest>
```

```xml
<!-- 保留位置推导能力声明：BLUETOOTH_SCAN 缺失 neverForLocation 且保留 ACCESS_FINE_LOCATION -->
<manifest>
    <uses-permission android:name="android.permission.BLUETOOTH_SCAN" />
    <uses-permission android:name="android.permission.BLUETOOTH_ADVERTISE" />
    <uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
</manifest>
```

* **运行时 API 版本分流与 BLE 扫描关键调用**：

```kotlin
// 运行时按 Build.VERSION.SDK_INT 分流请求权限
if (Build.VERSION.SDK_INT >= 31) {
    // Request ["android.permission.BLUETOOTH_SCAN", "android.permission.BLUETOOTH_CONNECT"]
} else {
    // Request ["android.permission.ACCESS_FINE_LOCATION"]
}

// BLE 扫描（需 BLUETOOTH_SCAN 权限；扫描回调可获取周边设备标识与 RSSI 信号强度）
val scanner = bluetoothAdapter.bluetoothLeScanner
val scanFilter = ScanFilter.Builder().setServiceUuid(ParcelUuid(uuid)).build()
val settings = ScanSettings.Builder()
    .setScanMode(ScanSettings.SCAN_MODE_LOW_LATENCY)
    .build()

val scanCallback = object : ScanCallback() {
    override fun onScanResult(callbackType: Int, result: ScanResult) {
        val device = result.device // BluetoothDevice
        val rssi = result.rssi
    }
}
scanner.startScan(listOf(scanFilter), settings, scanCallback)
```

* **安全替代方案：`CompanionDeviceManager` 系统托管配对与 Android 14+ 前台服务类型**：

```xml
<!-- Android 14 (API 34)+ 长期蓝牙连接前台服务必须显式声明 connectedDevice 类型 -->
<service
    android:name=".MyBluetoothService"
    android:foregroundServiceType="connectedDevice" />
```

```kotlin
val deviceManager = context.getSystemService(CompanionDeviceManager::class.java)
val request = AssociationRequest.Builder()
    .addDeviceFilter(
        BluetoothLeDeviceFilter.Builder()
            .setNamePattern(Pattern.compile("MyDevice.*"))
            .build()
    )
    .setSingleDevice(true)
    .build()

deviceManager.associate(request, object : CompanionDeviceManager.Callback() {
    override fun onDeviceFound(chooserLauncher: IntentSender) {
        intentSenderLauncher.launch(IntentSenderRequest.Builder(chooserLauncher).build())
    }
    override fun onFailure(error: CharSequence?) { /* Handle failure */ }
}, null)
```

* **静态审计与政策合规红线特征**：
  * 官方迁移规范中的强制禁止项（`NEVER`）：严禁在 Android 12+ 上申请 `ACCESS_FINE_LOCATION` 进行蓝牙扫描却不按实际用途正确声明 `android:usesPermissionFlags="neverForLocation"`，否则将导致 Google Play 政策违规。
  * 硬件特性与后台合规：`BluetoothAdapter` 启用检查、`<uses-feature android:name="android.hardware.bluetooth_le" android:required="false" />` 运行时降级检测（`PackageManager.hasSystemFeature(PackageManager.FEATURE_BLUETOOTH_LE)`），以及连接结束后必须成对调用 `gatt.disconnect()` 与 `gatt.close()`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [蓝牙权限 | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions?hl=zh-cn)
  * [iOS to Android: Comprehensive Bluetooth LE - Android Developers](https://developer.android.com/agents/skills/migration/ios-to-android/references/bluetooth-ble)
