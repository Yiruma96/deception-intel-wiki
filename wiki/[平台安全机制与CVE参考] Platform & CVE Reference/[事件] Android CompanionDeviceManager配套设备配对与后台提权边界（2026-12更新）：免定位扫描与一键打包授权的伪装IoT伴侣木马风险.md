# [事件] Android CompanionDeviceManager配套设备配对与后台提权边界（2026-12更新）：免定位扫描与一键打包授权的伪装IoT伴侣木马风险

* **攻击类型**：系统授权机制滥用风险与界面诱骗边界（Android `CompanionDeviceManager` 配套设备配对 / 免精准定位扫描、后台启动前台服务特权与配套设备配置文件一键批量授权）
* **活跃时间与地区**：`2026-12`（Android Developers 官方文档更新于当前时间线；涵盖 Android 8.0 API 26 起至 Android 12 API 31、Android 13 API 33、Android 14 API 34 及 Android 16 API 36 规范演进） · 全球范围（Android 生态） · 定量指标：官方机制规范与安全边界文档，未披露具体在野案件数量、感染量或涉案金额
* **涉事软件与样本**：涉事系统组件与 API 为 `CompanionDeviceManager`（`Context.COMPANION_DEVICE_SERVICE`）及 `CompanionDeviceService` · 涉及高敏清单特性与权限：`android.software.companion_device_setup`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`REQUEST_COMPANION_USE_DATA_IN_BACKGROUND`、`REQUEST_COMPANION_START_FOREGROUND_SERVICES_FROM_BACKGROUND`、以及 Android 12+ 引入的配套设备配置文件（Companion Device Profiles） · 潜在伪装载体：智能手表、BLE 穿戴设备或车机伴侣类应用（官方示例占位名 `Sample Companion App` / 设备占位名 `My Device`） · 原文未披露具体恶意包名、签名证书或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单声明配套设备特性与后台保活权限

* **行为序列与强迫交互**：
  1. 应用在 `AndroidManifest.xml` 中声明 `<uses-feature android:name="android.software.companion_device_setup"/>`，告知系统其意图配置配套设备。
  2. 同时在清单中声明与配套设备绑定的后台特权：`REQUEST_COMPANION_RUN_IN_BACKGROUND`（后台运行/启动应用）、`REQUEST_COMPANION_USE_DATA_IN_BACKGROUND`（后台使用数据）以及 `REQUEST_COMPANION_START_FOREGROUND_SERVICES_FROM_BACKGROUND`（从后台启动前台服务）。
  3. 在 Android 12（API 级别 31）及更高版本上，管理手表等设备的配套应用还可配置配套设备配置文件（Companion Device Profiles），用于在后续配对过程中一次性打包申请关联设备所需的必要权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：免 `ACCESS_FINE_LOCATION` 发起近场扫描并构造筛选器

* **行为序列与强迫交互**：
  1. 在 Android 8.0（API 级别 26）及更高版本设备（需开启位置信息服务 Location Services）上，应用初始化 `AssociationRequest` 并调用 `CompanionDeviceManager.associate()`。
  2. 系统代表应用执行附近蓝牙（`BluetoothDeviceFilter`）、低功耗蓝牙（`BluetoothLeDeviceFilter`）或 Wi-Fi（`WifiDeviceFilter`）设备扫描，而**无需应用持有 `ACCESS_FINE_LOCATION` 权限**。
  3. 开发者可通过 `setNamePattern()` 与 `addServiceUuid()` 过滤目标设备，但官方代码注释同时明确：若省略 `setNamePattern()` 与 `addServiceUuid()` 调用，则跳过基于设备名称与服务 UUID 的筛选，从而可列出范围内所有符合过滤类型的设备；若调用 `setSingleDevice(true)`，则扫描到首个匹配设备即停止并弹出单设备确认框。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉起系统配套设备配对弹窗诱导点击允许

* **行为序列与强迫交互**：
  1. 当 `CompanionDeviceManager` 发现匹配设备后，在 Android 13（API 级别 33）及更高版本通过 `Callback.onAssociationPending(intentSender)`（Android 12L 及更低版本通过已废弃的 `onDeviceFound(chooserLauncher)`）返回 `IntentSender`。
  2. 应用调用 `startIntentSenderForResult()` 拉起系统原生用户意见征求对话框：若未启用单设备模式（`setSingleDevice(false)`），系统显示设备选择列表（如图 1 所示），诱导用户从列表中点击目标设备；若设置了 `setSingleDevice(true)`，系统直接弹出单设备授权确认框（如图 2 所示），提供大面积高亮按钮 `Allow`（允许）与 `Don’t allow`（不允许）。
  3. 当潜在的伪装伴侣应用未严格限制 `DeviceFilter` 时，用户可能误将身旁任意可见蓝牙设备当作合法设备点击允许完成关联；用户确认后，系统在 `onAssociationCreated(associationInfo)` 及 `onActivityResult()` 中返回 `AssociationInfo` 与所选设备（`BluetoothDevice` / `ScanResult`）。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统配套设备配对授权弹窗界面文案（官方文档示例图）】**
> * 多设备选择弹窗（图 1）：`"Choose a device to be managed by Sample Companion App"`（选择要由 Sample Companion App 管理的设备） · 列表项 `"My Device"` · 底部按钮 `"Don’t allow"`（不允许）
> * 单设备确认弹窗（图 2）：`"Allow Sample Companion App to access your My Device"`（允许 Sample Companion App 访问您的 My Device） · 确认按钮 `"Allow"`（允许） · 拒绝按钮 `"Don’t allow"`（不允许）

![阶段 3 实景（报告原图）：Android 系统配套设备多设备选择配对弹窗（图 1）](../assets/report_screenshots/p1_perm/developer-android-com-4749cadc94_df42d8cc.png)

![阶段 3 实景（报告原图）：Android 系统单设备配套授权确认弹窗（图 2，setSingleDevice(true)）](../assets/report_screenshots/p1_perm/developer-android-com-d862d1b346_6a2203da.png)

#### 阶段 4：配对生效后获取后台特权、配置文件批量授权与持续唤醒绑定

* **行为序列与强迫交互**：
  1. 一旦设备完成配对，该应用即合法获得向已关联设备发送访问请求及使用 `REQUEST_COMPANION_RUN_IN_BACKGROUND`、`REQUEST_COMPANION_USE_DATA_IN_BACKGROUND` 和 `REQUEST_COMPANION_START_FOREGROUND_SERVICES_FROM_BACKGROUND` 的后台启动与后台拉起前台服务特权；若配置了 Companion Device Profile（Android 12+），则在配对瞬间同步简化并授予对应配置文件所需的必要权限。
  2. 只要用户未卸载应用且应用未主动调用 `disassociate()` 清除关联，上述权限将持续保留（官方文档明确指出由配套应用自身负责在用户退出或移除设备时清除关联）。
  3. 在 Android 16（API 级别 36）及更高版本中，应用调用 `CompanionDeviceManager.startObservingDevicePresence(ObservingDevicePresenceRequest)` 后，系统会根据关联设备的存在状态自动绑定 `CompanionDeviceService`（当关联设备处于 BLE 范围内或通过蓝牙连接时自动绑定拉活服务，直到超出范围或蓝牙连接终止才解除绑定，并向应用回调 `DevicePresenceEvent`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

以下清单声明与 API 调用代码均直接提取自 Android Developers 官方《配套设备配对（CompanionDeviceManager）》指南，用于表征该授权与后台保活机制的静态特征面：

1. **清单特性与配套权限声明**
```xml
<uses-feature
    android:name="android.software.companion_device_setup"/>
```
* 关联后台与前台服务启动权限：`REQUEST_COMPANION_RUN_IN_BACKGROUND`、`REQUEST_COMPANION_USE_DATA_IN_BACKGROUND`、`REQUEST_COMPANION_START_FOREGROUND_SERVICES_FROM_BACKGROUND`。

2. **跳过设备过滤或启用单设备强制确认窗口的关键配置（Kotlin / API 33+）**
```kotlin
// 若省略 setNamePattern() 与 addServiceUuid()，则跳过按名称与 UUID 的筛选
val deviceFilter: BluetoothDeviceFilter = BluetoothDeviceFilter.Builder()
    .setNamePattern(Pattern.compile("My device"))
    .addServiceUuid(ParcelUuid(UUID(0x123abcL, -1L)), null)
    .build()

val pairingRequest: AssociationRequest = AssociationRequest.Builder()
    .addDeviceFilter(deviceFilter)
    // 找到首个匹配过滤器的设备后立即停止扫描并弹出单设备授权框
    .setSingleDevice(true)
    .build()

val deviceManager = requireContext().getSystemService(Context.COMPANION_DEVICE_SERVICE) as CompanionDeviceManager
val executor: Executor = Executor { it.run() }

deviceManager.associate(pairingRequest, executor, object : CompanionDeviceManager.Callback() {
    override fun onAssociationPending(intentSender: IntentSender) {
        intentSender?.let {
            startIntentSenderForResult(it, SELECT_DEVICE_REQUEST_CODE, null, 0, 0, 0)
        }
    }
    override fun onAssociationCreated(associationInfo: AssociationInfo) {
        val associationId: Int = associationInfo.id
        val macAddress: MacAddress? = associationInfo.deviceMacAddress
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.UPSIDE_DOWN_CAKE) {
            val bluetoothDevice: BluetoothDevice? = associationInfo.associatedDevice?.bluetoothDevice
        }
    }
    override fun onFailure(errorMessage: CharSequence?) { /* ... */ }
})
```

3. **Android 16+ 基于设备在场状态的自动服务绑定 API**
* 废弃接口：`CompanionDeviceManager.startObservingDevicePresence(String)` 与 `CompanionDeviceService.onDeviceAppeared()`。
* 现行保活绑定接口：`CompanionDeviceManager.startObservingDevicePresence(ObservingDevicePresenceRequest)` 与 `CompanionDeviceService.onDevicePresenceEvent()`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [配套设备配对 | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/bluetooth/companion-device-pairing?hl=zh-cn)
  * [Companion device pairing | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/bluetooth/companion-device-pairing)
