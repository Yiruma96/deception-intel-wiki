# [事件] Android 13官方行为变更规范（2026-12更新）揭示拒绝通知权限致前台服务通知栏隐身效应及NEARBY_WIFI_DEVICES权限拆分

* **攻击类型**：高危权限诱导 · 通知拒权致前台服务（FGS）通知栏隐身副作用、近场 Wi-Fi / 细粒度媒体 / 后台体征传感器权限收紧及后台启动/蓝牙劫持限制机制基线
* **活跃时间与地区**：Android 13（API 级别 33）及更高版本目标应用（文档抓取核验时间 2026-12） · 全球 · 适用于所有将 `targetSdkVersion` 设为 Android 13（API 33）及以上的应用
* **涉事软件与样本**：Android 13（API level 33+）行为变更框架；涉及核心权限与接口：`NEARBY_WIFI_DEVICES`（`NEARBY_DEVICES` 权限组、`android:usesPermissionFlags="neverForLocation"`）、`READ_MEDIA_IMAGES` / `READ_MEDIA_VIDEO` / `READ_MEDIA_AUDIO`（替代 `READ_EXTERNAL_STORAGE`）、`BODY_SENSORS_BACKGROUND`（硬受限权限，需与 `BODY_SENSORS` 同用并由安装器加白）、`com.google.android.gms.permission.AD_ID`、`BOOT_COMPLETED` / `LOCKED_BOOT_COMPLETED`、`BluetoothAdapter#enable()` / `BluetoothAdapter#disable()`、`setForceDark()` / `setAlgorithmicDarkeningAllowed()`、`PlaybackState`、`Task Manager`；无单独披露恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通知权限被拒导致前台服务（FGS）通知栏“隐身”效应

* **行为序列与强迫交互**：
  1. 在面向 Android 13（API level 33）及以上版本的应用中，若用户拒绝授予应用的运行时通知权限，该应用启动的前台服务（Foreground Services）所关联的常驻提醒将**不再显示于系统通知抽屉（notification drawer）中**。
  2. 这意味着部分需长期保活的后台服务（如常驻代理、监听或持续运行服务）在未获通知权限或用户点击拒绝通知后，不会在日常下拉通知栏留下直观图标警示，从而在表层视觉上降低了用户察觉难度。
  3. 不过，无论通知权限是否被授予，该前台服务的运行状态仍会强制保留并显示在系统**任务管理器（Task Manager）**中（例如快速设置底部的 `"3 apps running in background"` 入口），可供用户点击排查和终止。
* **真实诱骗原话 / 界面文案**：原文为 Android 13 官方行为变更技术规范，未披露具体施害方诱骗话术。

![阶段 1 实景（报告原图）：Android 13 手机与平板通知栏及快速设置官方界面图，底部明确显示前台服务任务管理器入口“3 apps running in background”](../assets/report_screenshots/p1_perm/developer-android-com-6d1ae63820_860896d7.png)

#### 阶段 2：近场 Wi-Fi、媒体文件与后台人体传感器权限细粒度拆分与加白限制

* **行为序列与强迫交互**：
  1. **周边 Wi-Fi 设备发现权限拆分（`NEARBY_WIFI_DEVICES`）**：Android 13 将原先捆绑在精确定位权限 `ACCESS_FINE_LOCATION` 下的常见 Wi-Fi 操作（包括通过 BLE 接收带外 AP 信息、Wi-Fi Aware 设备发现与测距、本地热点、Wi-Fi Direct 以及连接已知 SSID 等）拆分到 `NEARBY_DEVICES` 权限组下的新运行时权限 `NEARBY_WIFI_DEVICES`。若应用不通过 Wi-Fi API 推导物理位置，须申请 `NEARBY_WIFI_DEVICES` 并设置 `android:usesPermissionFlags="neverForLocation"`，消除借“Wi-Fi 连接”索要精确定位权限的合理性借口。
  2. **媒体读取权限细分（`READ_MEDIA_*`）**：原统包权限 `READ_EXTERNAL_STORAGE` 被拆分为三项独立权限——图片与照片（`READ_MEDIA_IMAGES`）、视频（`READ_MEDIA_VIDEO`）和音频（`READ_MEDIA_AUDIO`）；同时申请图片与视频时仅弹一次合并弹窗，而升级场景下若此前已获 `READ_EXTERNAL_STORAGE` 则对应细粒度权限会自动延续授权（官方同时推荐仅需选图/选视频的场景改用 Photo Picker 以免申请全盘媒体权限）。
  3. **后台体征传感器硬受限（`BODY_SENSORS_BACKGROUND`）**：对心率、体温、血氧等人体传感器引入与位置权限类似的前后台分离模型；在后台读取传感器除需声明 `BODY_SENSORS` 外，还必须声明新权限 `BODY_SENSORS_BACKGROUND`。该权限属于**硬受限权限（hard-restricted permission）**，必须由设备安装器加入白名单后应用方可持有。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

#### 阶段 3：开机自启阻断、静默蓝牙开关封堵、WebView 外观与广告 ID 约束

* **行为序列与强迫交互**：
  1. **限制后台电池状态拦截开机自启广播**：若用户将目标为 Android 13 的应用置于后台电池使用`"restricted"`（受限）状态，系统将不再向其投递 `BOOT_COMPLETED` 和 `LOCKED_BOOT_COMPLETED` 开机广播，直到应用因其他原因被用户显式启动为止，从而阻断流氓应用借开机广播静默拉起。
  2. **封堵普通应用静默开关蓝牙**：针对 Android 13+ 应用，`BluetoothAdapter#enable()` 与 `BluetoothAdapter#disable()` 已废弃且调用时**恒定返回 `false`**（仅限 Device Owner、Profile Owner、系统应用及 Google Play 服务豁免），防止第三方恶意应用在无用户感知下强制启闭蓝牙。
  3. **广告 ID 声明与 WebView / 媒体控件规范化**：使用 Google Play 服务广告 ID 的应用必须显式声明普通权限 `com.google.android.gms.permission.AD_ID`，否则获取到的广告 ID 将被自动清零并替换为全零字符串；WebView 废弃 `setForceDark()`，改为依据应用 `isLightTheme` 自动同步 CSS `prefers-color-scheme`（或通过 `setAlgorithmicDarkeningAllowed()` 控制）；媒体控件则统一由 `PlaybackState` 的 5 个动作槽位派生渲染（紧凑模式下仅显示前 3 个槽位）；同时进一步收紧非 SDK 隐藏接口（non-SDK interfaces）调用限制。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **广告 ID 强制权限声明（未声明时广告 ID 返回全零字符串）**：
```xml
<manifest ...>
    <!-- Required only if your app targets Android 13 or higher. -->
    <uses-permission android:name="com.google.android.gms.permission.AD_ID"/>
    <application ...>
        ...
    </application>
</manifest>
```

* **ADB 核查从 `READ_EXTERNAL_STORAGE` 升级后的细粒度媒体权限状态**：
```bash
adb shell cmd appops get --uid PACKAGE_NAME
```

* **关键权限拆分与受限 API 对照表**：
  * **Wi-Fi 发现替代精确定位**：声明 `NEARBY_WIFI_DEVICES` 并附带 `android:usesPermissionFlags="neverForLocation"`。
  * **媒体权限三拆分**：`READ_MEDIA_IMAGES`、`READ_MEDIA_VIDEO`、`READ_MEDIA_AUDIO`。
  * **后台传感器硬受限**：`BODY_SENSORS` + `BODY_SENSORS_BACKGROUND`（需 installer 加白）。
  * **蓝牙接口失效返回值**：`BluetoothAdapter#enable()` / `BluetoothAdapter#disable()` 对非豁免应用恒返回 `false`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Behavior changes: Apps targeting Android 13 or higher - Android Developers](https://developer.android.com/about/versions/13/behavior-changes-13)
