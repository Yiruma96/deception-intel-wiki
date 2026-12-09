# [事件] Android 14与15前台服务类型硬约束与BOOT_COMPLETED禁拉起mediaProjection（2026-12更新）：阻断远控重启自动隐蔽录屏

* **攻击类型**：高危权限诱导 · 屏幕共享/远控隐蔽录屏与后台保活机制对抗（Android 14/15 前台服务类型强校验与开机广播拉起 `mediaProjection` 阻断）
* **活跃时间与地区**：2023 年随 Android 14（API 34）引入前台服务类型硬约束，延续至 Android 15（API 35）及 2026 年 12 月开发者文档更新（`Foreground service types` 于 2026 年 12 月 4 日更新，`Foreground service types are required` 于 2026 年 9 月 21 日更新） · 全球范围 Android 生态
* **涉事软件与样本**：针对性遏制早期依赖静默前台服务与开机自启录屏的 Android 远控木马（RAT）及间谍软件；涉及关键系统权限与服务类型包括 `FOREGROUND_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`（`mediaProjection`）、`FOREGROUND_SERVICE_SPECIAL_USE`（`specialUse` + `android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE`）、`FOREGROUND_SERVICE_SYSTEM_EXEMPTED`（`systemExempted`）、`FOREGROUND_SERVICE_CAMERA`（`camera`）、`FOREGROUND_SERVICE_MICROPHONE`（`microphone`）、`FOREGROUND_SERVICE_DATA_SYNC`（`dataSync`）、`FOREGROUND_SERVICE_MEDIA_PLAYBACK`（`mediaPlayback`）、`FOREGROUND_SERVICE_PHONE_CALL`（`phoneCall`）及 `shortService`；未关联单一具体恶意家族或本地样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：早期远控的静默保活与开机自启录屏企图

* **行为序列与强迫交互**：
  1. 在 Android 14 之前，Android 远控木马与间谍软件通常仅需声明通用的 `FOREGROUND_SERVICE` 权限即可启动未细分业务类型的前台服务，借此在后台长期维持屏幕捕获、麦克风录音、摄像头偷拍或数据回传通道。
  2. 恶意载荷常在 `AndroidManifest.xml` 中注册 `BOOT_COMPLETED` 开机广播接收器；当受害者重启手机后，木马企图在用户无感知、未重新打开应用界面的情况下由 `BOOT_COMPLETED` 接收器直接拉起前台服务，自动恢复 `MediaProjection` 屏幕捕获或后台录音。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Android 14/15 系统硬约束落地与运行时前置校验阻断

* **行为序列与强迫交互**：
  1. 自 Android 14（API level 34）起，系统强制所有前台服务在清单文件 `<service>` 元素内显式声明精确的 `android:foregroundServiceType` 属性，并额外声明对应类型的普通权限（如 `FOREGROUND_SERVICE_MEDIA_PROJECTION`、`FOREGROUND_SERVICE_CAMERA`、`FOREGROUND_SERVICE_MICROPHONE` 等）；若缺失类型声明即调用 `startForeground()`，系统直接抛出 `MissingForegroundServiceTypeException`；若缺失对应类型权限，系统抛出 `SecurityException`。
  2. 运行时系统强制执行权限前置顺序检查：针对 `mediaProjection` 类型，应用必须在启动前台服务**之前**调用 `MediaProjectionManager.createScreenCaptureIntent()` 弹出系统级录屏授权通知并获得用户显式同意，之后才允许创建 `mediaProjection` 前台服务并调用 `MediaProjectionManager.getMediaProjection()`；同理，`camera` 需先获 `CAMERA` 运行时权限，`microphone` 需先获 `RECORD_AUDIO` 运行时权限，`location` 需启用定位并获 `ACCESS_COARSE_LOCATION`/`ACCESS_FINE_LOCATION`，且受「仅在使用期间（while-in-use）」限制约束，后台不可随意启动。
  3. 针对目标为 Android 15（API level 35）或更高版本的应用，系统进一步明确封堵开机广播链：严禁从 `BOOT_COMPLETED` 广播接收器启动 `mediaProjection`、`dataSync`、`mediaPlayback`、`phoneCall`、`camera`（除少数豁免情形）及 `microphone`（除少数豁免情形）前台服务，彻底阻断远控木马在设备重启后自动恢复隐蔽录屏的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：攻击者在合规声明审查与重启失权后的绕过及二次诱导

* **行为序列与强迫交互**：
  1. 为规避精细化业务类型（如 `mediaProjection`、`camera`、`microphone`）的严格运行时前置条件与异常崩溃，部分恶意或灰产应用尝试在清单中滥用 `specialUse` 类型（`FOREGROUND_SERVICE_SPECIAL_USE`）或短时服务 `shortService` 蒙混保活；但 `specialUse` 要求在 `<service>` 内附加 `<property android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE" android:value="..."/>` 说明用途供 Google Play Console 人工审核，而 `shortService` 仅允许运行约 3 分钟、不支持粘性重启且无法启动其他前台服务，超时未调用 `stopSelf()`/`stopForeground()` 触发 `Service.onTimeout()` 后将被系统缓存并引发 ANR。
  2. 尝试冒用 `systemExempted`（`FOREGROUND_SERVICE_SYSTEM_EXEMPTED`）保活的非合规侧载应用，由于不满足设备所有者（Device Owner）、性能剖析所有者（Profiler Owner）、`ROLE_EMERGENCY` 安全应用、设备管理器（Device Admin）、精确闹钟或系统配置 VPN 等硬性准入条件，系统将直接抛出 `ForegroundServiceTypeNotAllowedException`。
  3. 由于 Android 15+ 禁止 `BOOT_COMPLETED` 拉起 `mediaProjection` 前台服务且前置校验 `createScreenCaptureIntent()`，远控木马一旦检测到手机重启导致屏幕捕获失权，被迫重新在前端制造恐吓通知或通过假冒客服回拨，二次诱导受害者打开应用并重新点击系统录屏授权提示中的屏幕共享确认按钮。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 远控木马在检测到设备重启导致录屏失权后，通过弹出恐吓通知或假冒客服回拨编造故障/协助理由，再次诱导受害者点击系统授权弹窗中的「立即开始共享屏幕」以重新激活 `createScreenCaptureIntent()` 录屏通道。

#### 阶段 4：端侧异常暴露与非合规服务识别

* **行为序列与强迫交互**：
  1. 在目标为 Android 14+ 的环境下，未在清单及 Play Console（`Policy > App content`）如实申报前台服务类型或未满足前置授权即强行拉起服务的载荷，会频繁触发 `MissingForegroundServiceTypeException`、`SecurityException`、`ForegroundServiceTypeNotAllowedException` 或 `ForegroundServiceStartNotAllowedException`，甚至因超时未停服触发含 `FOREGROUND_SERVICE_TYPE_SHORT_SERVICE` 的 ANR 报错，暴露其异常后台企图。
  2. 对端侧检测而言，非视频会议或非正当录屏工具类应用在清单中声明 `FOREGROUND_SERVICE_MEDIA_PROJECTION`、利用自由文本 `specialUse` 伪装长驻后台，或在设备重启后反复拉起引导录屏授权的界面流，构成高置信度的远控控屏对抗信号。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. Android 14+ 前台服务类型与权限清单硬约束（`AndroidManifest.xml`）**
  * 所有前台服务均须同时声明基础权限 `android.permission.FOREGROUND_SERVICE` 与对应类型的细分权限（均为普通权限 `normal permissions`，安装即授予但缺失则抛 `SecurityException`）：
```xml
<manifest ...>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE" />
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK" />

    <application ...>
        <service
            android:name=".MyMediaPlaybackService"
            android:foregroundServiceType="mediaPlayback"
            android:exported="false">
        </service>
    </application>
</manifest>
```
* **2. 13 类前台服务类型与关键安全约束全表（源自 Android Developers 官方规范）**
  * `mediaProjection`（权限 `FOREGROUND_SERVICE_MEDIA_PROJECTION`，常量 `FOREGROUND_SERVICE_TYPE_MEDIA_PROJECTION`）：运行时必须先调用 `createScreenCaptureIntent()` 弹出权限提示并获用户同意，方可启动前台服务并调用 `MediaProjectionManager.getMediaProjection()`；**目标为 Android 15+ 的应用禁止从 `BOOT_COMPLETED` 广播接收器启动**。
  * `camera`（`FOREGROUND_SERVICE_CAMERA`）与 `microphone`（`FOREGROUND_SERVICE_MICROPHONE`）：须先获 `CAMERA` / `RECORD_AUDIO` 运行时权限，受 while-in-use 限制，不可在后台创建且不可从 `BOOT_COMPLETED` 接收器启动（仅少数例外）。
  * `dataSync`（`FOREGROUND_SERVICE_DATA_SYNC`）、`mediaPlayback`（`FOREGROUND_SERVICE_MEDIA_PLAYBACK`）、`phoneCall`（`FOREGROUND_SERVICE_PHONE_CALL`，须声明 `MANAGE_OWN_CALLS` 或持有 `ROLE_DIALER` 默认拨号角色）：**目标为 Android 15+ 的应用均禁止从 `BOOT_COMPLETED` 广播接收器启动**。
  * `location`（`FOREGROUND_SERVICE_LOCATION`）：须开启定位服务并获 `ACCESS_COARSE_LOCATION`/`ACCESS_FINE_LOCATION`（后台创建须获 `ACCESS_BACKGROUND_LOCATION`，通过 `PermissionChecker#checkSelfPermission()` 校验）。
  * `connectedDevice`（`FOREGROUND_SERVICE_CONNECTED_DEVICE`）：须声明至少一项网络/NFC/红外权限或获蓝牙/UWB 运行时权限或调用 `UsbManager.requestPermission()`；官方明确指出投影或远程消息场景不得借用该类型掩盖，应改用 `mediaProjection` 或 `remoteMessaging`。
  * `health`、`remoteMessaging`、`mediaProcessing`（24 小时内通常限运行 6 小时，超时触发 `Service.onTimeout(int, int)`，未及时调用 `Service.stopSelf()` 则引发 ANR 报错 `"A foreground service of <fgs_type> did not stop within its timeout: <component_name>"`）。
* **3. `specialUse` 与 `systemExempted` 滥用面及平台校验机制**
  * **`specialUse` 声明格式**：须在 `<service>` 中附加 `PROPERTY_SPECIAL_USE_FGS_SUBTYPE` 属性向 Google Play Console 审核员解释自由文本用途：
```xml
<service
    android:name="fooService"
    android:foregroundServiceType="specialUse">
    <property
        android:name="android.app.PROPERTY_SPECIAL_USE_FGS_SUBTYPE"
        android:value="explanation_for_special_use"/>
</service>
```
  * **`systemExempted` 准入硬门槛**：仅限演示模式设备、Device Owner、Profiler Owner、`ROLE_EMERGENCY` 安全应用、Device Admin、持有 `SCHEDULE_EXACT_ALARM`/`USE_EXACT_ALARM` 维持闹钟的前台服务，或系统配置中的 VPN 应用；不满足条件即抛出 `ForegroundServiceTypeNotAllowedException`。
  * **`shortService` 运行时限**：无需类型专属权限但限运行约 3 分钟，不可粘性保活、不可拉起其他前台服务；若应用不可见且无豁免，再次启动任何前台服务均抛出 `ForegroundServiceStartNotAllowedException`。
* **4. 运行时 `ServiceCompat` 启动调用方式**
  * AndroidX Core 1.12+ 推荐通过 `ServiceCompat.startForeground()` 显式传入按位组合的服务类型常量；若同时包含多个类型，服务必须同时满足所有类型的运行时前置条件：
```kotlin
ServiceCompat.startForeground(
    0,
    notification,
    FOREGROUND_SERVICE_TYPE_LOCATION
)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Foreground service types | Background work - Android Developers](https://developer.android.com/develop/background-work/services/fgs/service-types)
  * [Foreground service types are required - Android Developers](https://developer.android.com/about/versions/14/changes/fgs-types-required)
