# [事件] Android 10隐私变更（2026-12更新）：封堵后台静默拉起Activity钓鱼、后台读取剪贴板与IMEI等不可重置设备标识

* **攻击类型**：高危权限诱导与后台窃密/界面劫持对抗（封堵后台静默拉起 Activity 钓鱼、非焦点后台读取剪贴板及不可重置设备硬件标识读取，倒逼转向 `SYSTEM_ALERT_WINDOW` 悬浮窗、无障碍服务、自定义输入法及 `MediaProjection` 授权诱导）
* **活跃时间与地区**：2026 年 12 月 4 日更新（对应 Android 10 / API Level 29 隐私与权限变更基线）· 全球
* **涉事软件与样本**：平台机制与防御基线文档（未指向单一恶意样本包名或家族）；涉及核心权限、接口与受限对象包括 `ACCESS_BACKGROUND_LOCATION`、`READ_PRIVILEGED_PHONE_STATE`、`READ_PHONE_STATE`、`CAMERA`、`ACCESS_FINE_LOCATION`、`ACTIVITY_RECOGNITION`、`READ_FRAME_BUFFER`、`CAPTURE_VIDEO_OUTPUT`、`CAPTURE_SECURE_VIDEO_OUTPUT`、`MediaProjection`、`Build.getSerial()`、`TelephonyManager.getImei()` / `getDeviceId()` / `getMeid()` / `getSimSerialNumber()` / `getSubscriberId()`、`WifiManager.setWifiEnabled()`、`getConfiguredNetworks()`、`/proc/net`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：传统静默窃密与后台界面劫持路径（变更前暴露面）

* **行为序列与强迫交互**：
  1. 在 Android 10 之前，恶意软件与木马可在后台静默执行多项高危操作而无需持续的显式前台交互：包括在后台轮询监听并读取系统剪贴板（窃取加密货币助记词、验证码或银行卡号），在检测到目标金融应用启动时直接从后台拉起高仿全屏钓鱼 Activity 覆盖登录页，以及通过 `READ_PHONE_STATE` 等常规权限直接读取 IMEI、设备序列号等不可重置硬件标识符或读取 `/proc/net` 网络状态、静默采集屏幕内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 10 平台级隐私收紧与静默通道封堵

* **行为序列与强迫交互**：
  1. **封堵后台启动 Activity**：Android 10 限制应用在后台无用户直接交互时启动 Activity，减少界面突然切换对用户的干扰并确保用户掌控屏幕前景；应用须改用直接用户交互或高时效性通知提示机制（time-sensitive alerts）。
  2. **限制非默认输入法与非焦点应用读取剪贴板**：在 Android 10 及更高版本上，除非应用是设备**默认输入法编辑器（IME）**或**当前拥有输入焦点的应用**，否则无法访问剪贴板数据。
  3. **封堵不可重置设备标识符与静默录屏**：访问 IMEI、序列号等不可重置标识符必须拥有 `READ_PRIVILEGED_PHONE_STATE` 特权权限（Google Play 第三方应用无法声明）；同时，`READ_FRAME_BUFFER`、`CAPTURE_VIDEO_OUTPUT` 和 `CAPTURE_SECURE_VIDEO_OUTPUT` 权限被收缩为仅限 `signature-access` 签名级访问，应用获取屏幕内容必须改用会弹出用户同意确认框的 `MediaProjection` API。
  4. **收紧后台定位、外存、Wi-Fi 与旧版权限**：引入 `ACCESS_BACKGROUND_LOCATION` 区分前后台定位权限；默认采用分区存储（Scoped Storage）；对针对 Android 5.1（API 22）及以下版本的旧应用在首次运行时展示面向用户的权限审查与撤权界面；并在默认情况下开启 MAC 地址随机化且禁止访问 `/proc/net` 文件系统。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导特权迁移（悬浮窗、无障碍、默认输入法与录屏授权）

* **行为序列与强迫交互**：
  1. 当后台静默拉起 Activity 与后台读取剪贴板被系统阻断后，钓鱼与窃密木马被迫升级端侧诱导策略，集中向能够突破上述限制的合法高危入口迁移。
  2. 为重新获得任意时机拉起钓鱼界面或覆盖网银页面的能力，攻击者集中诱导用户授予 `SYSTEM_ALERT_WINDOW` 悬浮窗权限、开启无障碍服务（Accessibility Service），或利用全屏高仿引导流程骗取 `MediaProjection` 屏幕共享/录制授权弹窗确认。
  3. 为绕过 Android 10 剪贴板焦点限制，部分窃密应用转而通过提示话术诱导用户将恶意应用切换为**默认输入法（IME）**，或借透明/瞬时前台 Activity 抢占焦点以继续读取剪贴板内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧持续监控与特权收割

* **行为序列与强迫交互**：
  1. 一旦受害者在诱导下授予无障碍、悬浮窗、默认输入法或后台定位等特权，恶意软件即可重新建立与系统防线收敛前等效的监控闭环：记录按键与剪贴板敏感数据、捕获屏幕画面或覆盖金融应用登录凭据。
  2. 对于仍声明目标版本为 Android 9（API 28）或更低版本的样本，系统虽在首次安装或设备升级时存在部分兼容性回退（如自动补齐 `ACCESS_BACKGROUND_LOCATION`、或允许持 `READ_PHONE_STATE` 时对硬件标识符返回 `null`/占位数据而非直接抛出 `SecurityException`），但一旦应用更新目标版本至 Android 10，系统会主动撤销其 `ACCESS_BACKGROUND_LOCATION` 权限并全面执行严格约束。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

基于 Android Developers 官方文档《Privacy changes in Android 10》披露的受限接口、权限行为矩阵与异常响应特征：

* **剪贴板与后台界面限制**：
  * **剪贴板访问白名单**：仅当前默认输入法（IME）或当前持有焦点的应用可在 Android 10+ 上读取剪贴板数据。
  * **后台启动 Activity 限制**：禁止后台静默拉起 Activity，阻断无前置交互的界面覆盖。
* **不可重置设备标识符封堵矩阵**：
  * 受限方法：`Build.getSerial()`、`TelephonyManager.getImei()`、`TelephonyManager.getDeviceId()`、`TelephonyManager.getMeid()`、`TelephonyManager.getSimSerialNumber()`、`TelephonyManager.getSubscriberId()`。
  * 所需特权：`READ_PRIVILEGED_PHONE_STATE`（Play 商店第三方应用禁止声明；设备所有者或工作资料所有者仅需 `READ_PHONE_STATE`；具备特殊运营商权限的应用免权限）。
  * 无权调用响应：若应用目标版本为 Android 10+，直接抛出 `SecurityException`；若目标版本为 Android 9（API 28）及以下且持有 `READ_PHONE_STATE`，返回 `null` 或占位数据，否则抛出 `SecurityException`。
* **屏幕捕获与定位/权限模型收敛**：
  * **屏幕内容权限收缩**：`READ_FRAME_BUFFER`、`CAPTURE_VIDEO_OUTPUT`、`CAPTURE_SECURE_VIDEO_OUTPUT` 转为仅限签名访问（`signature-access`）；第三方应用须调用会弹出系统同意提示框的 `MediaProjection` API。
  * **后台定位权限（`ACCESS_BACKGROUND_LOCATION`）迁移矩阵**：

| 目标平台版本 | 粗略/精细定位权限已授？ | 清单是否声明后台定位权限？ | 设备升级 Android 10 后默认权限状态 |
| :--- | :--- | :--- | :--- |
| Android 10 | 是 | 是 | 前台与后台访问（Foreground and background access） |
| Android 10 | 是 | 否 | 仅前台访问（Foreground access only） |
| Android 10 | 否 | （系统忽略） | 无访问权限（No access） |
| Android 9 或更低 | 是 | 升级时由系统自动添加 | 前台与后台访问（Foreground and background access） |
| Android 9 或更低 | 否 | （系统忽略） | 无访问权限（No access） |

  * 若设备上已安装应用将 `targetSdkVersion` 更新至 Android 10，系统自动撤销其 `ACCESS_BACKGROUND_LOCATION` 权限。
  * 仅当应用有可见 Activity 或运行声明了 `foregroundServiceType="location"` 的前台服务时，才视为前台定位访问。
* **网络、摄像头、传感器与存储接口收紧**：
  * **Wi-Fi 与网络接口**：目标版本 Android 10+ 调用 `WifiManager.setWifiEnabled()` 恒返回 `false`；非系统/非 DPC 应用调用 `getConfiguredNetworks()` 返回空列表，`addNetwork()`/`updateNetwork()` 恒返回 `-1`，`removeNetwork()`/`reassociate()`/`enableNetwork()`/`disableNetwork()`/`reconnect()`/`disconnect()` 恒返回 `false`；禁止读取 `/proc/net`（须改用 `NetworkStatsManager` 或 `ConnectivityManager`）；`getRandomizedMacAddress()` 供设备/资料所有者获取随机 MAC，`getWifiMacAddress()` 仅设备所有者可用。
  * **细粒度定位依赖接口**：目标版本 Android 10+ 须持有 `ACCESS_FINE_LOCATION` 才能调用 `TelephonyManager`（`getCellLocation`、`getAllCellInfo`、`requestNetworkScan`、`requestCellInfoUpdate`、`getAvailableNetworks`、`getServiceState`）、`TelephonyScanManager`、`PhoneStateListener`、`WifiManager`（`startScan`、`getScanResults`、`getConnectionInfo`、`getConfiguredNetworks`）、`WifiAwareManager`、`WifiP2pManager`、`WifiRttManager`、`BluetoothAdapter`（`startDiscovery`、`startLeScan`）及 `BluetoothLeScanner.startScan()`。
  * **其他受限项**：`getCameraCharacteristics()` 含设备特定元数据须 `CAMERA` 权限；USB 设备序列号需先获用户 USB 访问授权；计步器/步数检测传感器需运行时权限 `android.permission.ACTIVITY_RECOGNITION`；移除 UI 权限分组查询接口及联系人亲密度（contacts affinity）排序。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Privacy changes in Android 10 - Android Developers](https://developer.android.com/about/versions/10/privacy/changes)
