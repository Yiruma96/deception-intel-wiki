# [事件] Android UserManager与企业级安全策略（DISALLOW_DEBUGGING_FEATURES 与 DISALLOW_INSTALL_UNKNOWN_SOURCES 与 ENSURE_VERIFY_APPS）防侧载与ADB绕过基线

* **攻击类型**：高危权限诱导与侧载/调试通道绕过防护基线（未知来源应用安装、关闭应用校验与 USB/ADB 调试开启风险及 DPC 硬限制边界）
* **活跃时间与地区**：Android 4.x–Android 16+ 通用策略基线（文档涉及 Android 8.0 / API 26、Android 9.0 / API 28 及 2025-04 安全补丁默认行为变更） · 全球 · 原文为官方 API 与企业安全规范，未披露具体发案量或涉案金额
* **涉事软件与样本**：核心系统类 `android.os.UserManager`、`android.app.admin.DevicePolicyManager`、`android.app.admin.DeviceAdminReceiver`；关键策略常量 `DISALLOW_DEBUGGING_FEATURES`（`"no_debugging_features"`）、`DISALLOW_INSTALL_UNKNOWN_SOURCES`（`"no_install_unknown_sources"`）、`DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY`（`"no_install_unknown_sources_globally"`）、`DISALLOW_INSTALL_UNKNOWN_SOURCES_INCLUDING_REGISTERED_APP_STORES`、`ENSURE_VERIFY_APPS`（`"ensure_verify_apps"`）；关联系统包 `com.android.vending`（Google Play 托管配置键 `verify_apps:device_wide_unknown_source_block` 与 `allowed_accounts`，要求版本 `80812500` / `80970100` 及以上）及 `com.google.android.gms`；相关权限 `Manifest.permission.MANAGE_DEVICE_POLICY_DEBUGGING_FEATURES`、`Manifest.permission.MANAGE_DEVICE_POLICY_INSTALL_UNKNOWN_SOURCES`、`Manifest.permission.INSTALL_PACKAGES_AS_REGISTERED_APP_STORE`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：引导未知来源侧载与绕过可信应用商店分发

* **行为序列与强迫交互**：
  1. 在面向个人与 BYOD 设备的攻击场景中，恶意分发展开前通常需要让目标设备脱离 Google Play 等可信应用商店管控，通过开启系统 `"Unknown Sources"`（未知来源）设置来安装第三方未知来源 APK。
  2. 此外，即便工作资料（Work Profile）配置了局部未知来源限制，若未覆盖个人空间或设备全局，用户仍可通过系统设置向个人空间安装非可信商店应用，或借助受限设置之外的替代安装渠道规避常规应用商店审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱骗关闭应用校验与利用 ADB / 多用户通道绕过

* **行为序列与强迫交互**：
  1. 为防止侧载恶意包被 Google Play Protect 拦截或查杀，攻击链常试图促使设备禁用应用校验功能（Application Verification）。
  2. 当系统界面级未知来源安装被阻断时，依据 Android `UserManager` 规范，`DISALLOW_INSTALL_UNKNOWN_SOURCES` 明确不涵盖 Android Debug Bridge（`adb`）及已注册的特殊可信应用商店（持有 `INSTALL_PACKAGES_AS_REGISTERED_APP_STORE` 权限）。因此，若设备未同步封堵调试特性，用户仍可通过 `adb` 将应用安装至个人空间，或被诱导在“开发者选项”中启用 USB 调试（及 OEM 解锁等开关）以绕过常规安装与出厂重置保护（Factory Reset Protection）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：DPC 三联策略硬限制对侧载、关杀软与调试的端侧锁死

* **行为序列与强迫交互**：
  1. 在受管设备上，设备所有者（Device Owner）或资料所有者（Profile Owner）通过 `DevicePolicyManager.addUserRestriction()` 下发三项核心硬限制以阻断上述交互诱导路径：
     - 下发 `ENSURE_VERIFY_APPS`：禁止用户关闭应用校验；自 Android 8.0（API 26）起该限制具备全局效力，即便由工作资料所有者设置也会在全设备所有用户下强制执行应用校验。
     - 下发 `DISALLOW_INSTALL_UNKNOWN_SOURCES`（或设备级 `DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY` / `DISALLOW_INSTALL_UNKNOWN_SOURCES_INCLUDING_REGISTERED_APP_STORES`）：阻止用户开启 `"Unknown Sources"` 并阻断未授权应用安装；在仅配置工作资料的 BYOD 设备上，需额外向 `com.android.vending` 下发托管配置键 `verify_apps:device_wide_unknown_source_block = true`（Android 8.0+ 且 Google Play 版本 `>= 80812500`）才能实现跨空间全机阻断，此时系统设置界面虽仍可显示但实际安装会被系统直接拦截。
     - 下发 `DISALLOW_DEBUGGING_FEATURES`：由设备所有者、主用户资料所有者或企业自有受管资料（Organization-owned managed profile）所有者设置在父资料上时，彻底禁用包括 USB 调试在内的全部调试功能；若仅设置在受管资料或辅助用户上，则仅阻断该用户下的调试操作（含启动 Activity、调用服务、访问 ContentProvider、发送广播、安装/卸载包及清除用户数据等）。自 `2025-04` 安全补丁起，新建工作资料的 `DISALLOW_DEBUGGING_FEATURES` 默认值已调整为 `true`。
  2. 同时，DPC 可通过 `allowed_accounts`（Google Play `>= 80970100`）限制可用 Google 账号、通过 `setPackagesSuspended()` 挂起高风险应用（应用图标置灰、无法启动 Activity 且抑制通知与弹窗，点击时弹出系统“应用已暂停”提示），以及通过 `setFactoryResetProtectionPolicy()` 绑定企业管理员账号防止未授权刷机后绕过验证。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：安全日志审计与非关联用户/空间残留边界

* **行为序列与强迫交互**：
  1. 在完全受管设备（单一用户或通过 `setAffiliationIds()` 关联的用户集合）上，设备所有者（或 `DELEGATION_SECURITY_LOGGING` 委派应用）可调用 `setSecurityLoggingEnabled()` 无感开启企业安全日志采集，并通过 `DeviceAdminReceiver.onSecurityLogsAvailable()` 与 `retrieveSecurityLogs()` / `retrievePreRebootSecurityLogs()` 捕获每次应用冷启动、短时多次解锁失败以及通过 USB 连接电脑执行的可疑 `adb` 命令。
  2. 官方文档同时明确了两类安全边界：其一，当设备上存在任何未关联的辅助用户或资料（如访客用户、应用分身 Clone Profile 或隐私空间 Private Space Profile，因其无 Profile Owner 而无法设置关联 ID）时，系统会立即暂停全机安全日志采集并在调用读取接口时抛出 `SecurityException`，需配合 `DISALLOW_ADD_USER` 与 `DISALLOW_ADD_PRIVATE_PROFILE` 加以封堵；其二，若“开发者选项”中启用了 OEM 解锁（OEM unlocking），企业级与消费级恢复出厂重置保护均会失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键 DPC 策略配置代码（源自 Android Enterprise Security 官方文档）**：
  * 以下 Kotlin 与 Java 实现展示了工作资料/设备管理员如何联动 `com.android.vending` 全机未知来源阻断键、`ENSURE_VERIFY_APPS` 与 `DISALLOW_INSTALL_UNKNOWN_SOURCES`：

```kotlin
internal val DEVICE_WIDE_UNKNOWN_SOURCES = "verify_apps:device_wide_unknown_source_block"
internal val GOOGLE_PLAY_APK = "com.android.vending"

val dpm = context.getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
var existingConfig = dpm.getApplicationRestrictions(adminName, GOOGLE_PLAY_APK)
val newConfig = Bundle(existingConfig)
newConfig.putBoolean(DEVICE_WIDE_UNKNOWN_SOURCES, true)
dpm.setApplicationRestrictions(adminName, GOOGLE_PLAY_APK, newConfig)

// Make sure that Google Play Protect verifies apps.
dpm.addUserRestriction(adminName, UserManager.ENSURE_VERIFY_APPS)
dpm.addUserRestriction(adminName, UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES)
```

```java
static final String DEVICE_WIDE_UNKNOWN_SOURCES = "verify_apps:device_wide_unknown_source_block";
static final String GOOGLE_PLAY_APK = "com.android.vending";

DevicePolicyManager dpm = (DevicePolicyManager) context.getSystemService(Context.DEVICE_POLICY_SERVICE);
Bundle existingConfig = dpm.getApplicationRestrictions(adminName, GOOGLE_PLAY_APK);
Bundle newConfig = new Bundle(existingConfig);
newConfig.putBoolean(DEVICE_WIDE_UNKNOWN_SOURCES, true);
dpm.setApplicationRestrictions(adminName, GOOGLE_PLAY_APK, newConfig);

// Make sure that Google Play Protect verifies apps.
dpm.addUserRestriction(adminName, UserManager.ENSURE_VERIFY_APPS);
dpm.addUserRestriction(adminName, UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES);
```

* **核心 `UserManager` 策略常量与权限要求**：
  * `UserManager.DISALLOW_DEBUGGING_FEATURES`（常量值 `"no_debugging_features"`）：需 `MANAGE_DEVICE_POLICY_DEBUGGING_FEATURES` 权限；自 `2025-04` 安全补丁起新建工作资料默认值为 `true`。
  * `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES`（常量值 `"no_install_unknown_sources"`）及全局变体 `DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY`（`"no_install_unknown_sources_globally"`）、`DISALLOW_INSTALL_UNKNOWN_SOURCES_INCLUDING_REGISTERED_APP_STORES`：需 `MANAGE_DEVICE_POLICY_INSTALL_UNKNOWN_SOURCES` 权限；其中前两项不拦截 `adb` 及已注册可信应用商店的安装行为。
  * `UserManager.ENSURE_VERIFY_APPS`（常量值 `"ensure_verify_apps"`）：需 `MANAGE_DEVICE_POLICY_INSTALL_UNKNOWN_SOURCES` 权限；在 Android 8.0（API 26）及以上为全局用户限制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [UserManager | API reference - Android Developers](https://developer.android.com/reference/android/os/UserManager)
  * [Security | Android Enterprise - Android Developers](https://developer.android.com/work/dpc/security)
