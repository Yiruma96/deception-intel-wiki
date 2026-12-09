# [事件] Android后台定位强跳系统设置与Android 17定位按钮政策（2026-12更新）：阻断跟踪软件一键骗取“始终允许”后台定位

* **攻击类型**：高危权限诱导 / 后台精准定位滥用、分步图文引导跳转系统设置诱权及三方 SDK 隐蔽索权
* **活跃时间与地区**：2026-12 文档更新（权限机制演进覆盖 Android 9 / API 28 及更早版本、Android 10 / API 29、Android 11 / API 30、Android 12 / API 31 至 Android 17 / API 37） · 全球 · 原文未披露具体发案数或涉案金额；定位精度界定为粗略定位（`ACCESS_COARSE_LOCATION`，约 3 平方公里 / 1.2 平方英里范围）与精确定位（`ACCESS_FINE_LOCATION`，通常约 50 米 / 160 英尺以内，最高可达数米 / 10 英尺或更高）
* **涉事软件与样本**：涉及 Android 定位权限声明与接口 `ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION`、`ACCESS_BACKGROUND_LOCATION`、`<service android:foregroundServiceType="location">`、`LocationManagerService`、`FusedLocationProvider`、`Geofencing API`、`shouldShowRequestPermissionRationale()`、`getBackgroundPermissionOptionLabel()`、`getLocationPowerSaverMode()`（`LOCATION_MODE_FOREGROUND_ONLY`），以及面向 Android 17（API 37）及以上版本的系统 Location Button（Google Play location button policy）；本篇为 Android Developers 官方权限规范，无关联恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：权限声明与低版本残留/三方 SDK 隐蔽索权

* **行为序列与强迫交互**：
  1. 具备定位追踪意图的软件或集成高敏定位 SDK 的应用，在清单文件（`AndroidManifest.xml`）中声明 `ACCESS_COARSE_LOCATION`、`ACCESS_FINE_LOCATION` 与 `ACCESS_BACKGROUND_LOCATION`，试图在无可见前台界面与无常驻通知的情况下持续获取设备位置。
  2. 在 Android 9（API 28）及更早版本上，应用只要获得前台定位授权，便会自动一并获得后台定位能力；自 Android 10（API 29）起，系统要求在清单中显式声明 `ACCESS_BACKGROUND_LOCATION` 才能在运行时请求后台定位，且 Google Play 商店定位政策限制仅为核心功能确有持续共享位置或地理围栏（Geofencing API）需求的应用才允许申请后台定位。
  3. 此外，部分应用虽自身核心功能不需要精确定位，但因引入的第三方 SDK 依赖 `ACCESS_FINE_LOCATION` 或后台定位权限，可能将定位采集诉求连带引入宿主应用。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导话术。

#### 阶段 2：运行时弹窗受阻——Android 11+ 移除“始终允许”与降级精度限制

* **行为序列与强迫交互**：
  1. 当应用在运行 Android 10（API 29）的设备上请求后台定位时，系统运行时权限弹窗中仍直接提供 `Allow all the time`（始终允许）选项，用户单步点击即可授予后台定位权限。
  2. 从 Android 11（API 30）及更高版本开始，系统运行时权限弹窗中彻底移除了 `Allow all the time` 选项；即使用户在前台弹窗中仅授予“使用应用时允许”或“仅限这一次”，应用也无法一键直接取得 `ACCESS_BACKGROUND_LOCATION`。
  3. 同时，Android 支持用户主动选择仅授予“粗略定位（approximate location）”：即使用户后续授予了 `ACCESS_BACKGROUND_LOCATION`，只要其在前台权限弹窗中仅勾选粗略定位，应用在后台同样只能获得约 3 平方公里精度级别的粗略位置，无法获取米级精确坐标。
  4. 对于仅在特定交互时刻需要单次或会话级定位的应用，Google Play 政策针对目标版本为 Android 17（API 37）及更高版本的应用进一步要求必须使用系统提供的 Location Button 进行临时授权，压缩滥用持久后台定位授权的空间。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导话术。

#### 阶段 3：定制引导页诱导跳转系统设置手动开启“始终允许”

* **行为序列与强迫交互**：
  1. 在目标 SDK 为 Android 11 及以上版本的设备上，若 `ACCESS_BACKGROUND_LOCATION` 尚未获批且 `shouldShowRequestPermissionRationale()` 返回 `true`，应用可在引导页面（educational UI）中向用户解释为何需要后台定位，并调用 `getBackgroundPermissionOptionLabel()` 动态获取与设备系统语言一致的设置项名称（例如英文系统下的 `Allow all the time`）。
  2. 应用随后引导用户离开应用弹窗、跳转至系统设置中的应用权限页面，并在设置页面内诱导用户手动将定位权限更改为 `Allow all the time`（始终允许），从而绕开运行时单弹窗不再提供该选项的系统限制。
  3. 若目标 SDK 为 Android 10 或更低版本的应用在请求后台定位时，系统弹窗本身会提供一个入口选项，引导用户直接前往系统设置中的对应应用定位权限页完成修改。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导话术（官方仅要求合规引导 UI 提供明确的拒绝选项并允许用户拒绝后继续使用应用）。

#### 阶段 4：首次后台访问触发系统周期性提醒通知与持续追踪风险

* **行为序列与强迫交互**：
  1. 一旦用户按指引在系统设置中勾选后台定位权限，应用即可在无可见 Activity、也未运行带常驻通知的前台定位服务（`foregroundServiceType="location"`）的情况下，在后台持续读取设备当前位置（且当省电模式开启、Android 12+ `getLocationPowerSaverMode()` 返回 `LOCATION_MODE_FOREGROUND_ONLY` 时，前台或前台服务定位仍可在熄屏下继续接收更新）。
  2. 为防止用户遗忘自己曾经授出“始终允许”权限，Android 10（API 29）及更高版本在应用获权后首次于后台访问设备位置时，系统会自动调度并向用户发送一条提示通知，明确提醒用户其已允许该应用始终访问设备位置（提醒用户复核并回收非必要后台定位授权）。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗原话。

---

### 真实样本静态逆向与代码对抗特征

*注：本篇信源为 Android Developers 官方权限规范，以下保留文档披露的核心清单声明与服务配置特征。*

* **前台定位服务声明（Android 10 / API 29 及以上强制要求 `foregroundServiceType="location"`，需伴随常驻系统通知）**：
  ```xml
  <!-- Recommended for Android 9 (API level 28) and lower. -->
  <!-- Required for Android 10 (API level 29) and higher. -->
  <service
      android:name="MyNavigationService"
      android:foregroundServiceType="location"
      ... >
  </service>
  ```
* **粗略定位与精确定位权限声明**：
  ```xml
  <manifest ... >
      <!-- Always include this permission -->
      <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

      <!-- Include only if your app benefits from precise location access. -->
      <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
  </manifest>
  ```
* **后台定位权限声明（Android 10 / API 29 及以上必须显式声明）**：
  ```xml
  <manifest ... >
      <!-- Required only when requesting background location access on Android 10 (API level 29) and higher. -->
      <uses-permission android:name="android.permission.ACCESS_BACKGROUND_LOCATION" />
  </manifest>
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Request background location | Sensors and location - Android Developers](https://developer.android.com/develop/sensors-and-location/location/permissions/background)
  * [Request location permissions | Sensors and location - Android Developers](https://developer.android.com/develop/sensors-and-location/location/permissions)
