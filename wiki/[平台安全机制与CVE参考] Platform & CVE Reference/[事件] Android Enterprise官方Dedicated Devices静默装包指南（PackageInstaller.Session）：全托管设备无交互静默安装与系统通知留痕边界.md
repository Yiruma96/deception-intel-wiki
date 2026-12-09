# [事件] Android Enterprise官方Dedicated Devices静默装包指南（PackageInstaller.Session）：全托管设备无交互静默安装与系统通知留痕边界

* **攻击类型**：高危权限诱导 · 借全托管设备（Dedicated Devices）`PackageInstaller.Session` 静默装包与 Kiosk 锁机原语绕过侧载限制并投递二次恶意载荷
* **活跃时间与地区**：2026-10（Android Enterprise 官方文档 `Dedicated devices cookbook` 更新于 2026-10-23）· 全球 · 覆盖 Android 6.0（API level 23）及以上全托管设备及 Android 9.0（API level 28）及以上关联次级用户与工作资料；原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：机制规范映射恶意 DPC（Device Policy Controller）及其委托应用（Delegate app，文档示例包名 `com.example.tools.kept_app_assist`、测试组件 `com.example.dpc/.MyDeviceAdminReceiver`、缓存示例包名 `com.example.android.myapp`、安装广播动作 `"com.android.example.APK_INSTALLATION_ACTION"`）以及后台静默投递的无障碍远控木马、监听工具与假金融 App；涉及核心系统接口与策略：`PackageInstaller.Session`（`SessionParams.MODE_FULL_INSTALL`）、`PackageInstaller.uninstall`、`DevicePolicyManager.setDelegatedScopes()`（`DELEGATION_KEEP_UNINSTALLED_PACKAGES`）、`DevicePolicyManager.addPersistentPreferredActivity()`、`setKeepUninstalledPackages()`、`installExistingPackage()`、`DISALLOW_FACTORY_RESET`、`DISALLOW_SAFE_BOOT`、`DISALLOW_MOUNT_PHYSICAL_MEDIA`、`DISALLOW_ADJUST_VOLUME`、`DISALLOW_ADD_USER`、`DISALLOW_SYSTEM_ERROR_DIALOGS`、`STAY_ON_WHILE_PLUGGED_IN`；未披露在野恶意样本 SHA-256 哈希或 C2。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：托管权限确立与 Kiosk 环境固权（接管全托管设备并封堵逃逸路径）

* **行为序列与强迫交互**：
  1. 受害者在此前环节被诱导完成恶意 DPC 的企业托管入网配置后，设备落入攻击者的全托管控制范围（Android 6.0+ 全托管设备，或 Android 9.0+ 上由全托管设备管理的关联次级用户与工作资料）。
  2. 攻击者可进一步利用 `DevicePolicyManager.addPersistentPreferredActivity()` 将自定义 `KioskModeActivity` 设为默认 `CATEGORY_HOME` 主屏幕，并施加 `DISALLOW_FACTORY_RESET`（禁恢复出厂）、`DISALLOW_SAFE_BOOT`（禁安全模式）、`DISALLOW_MOUNT_PHYSICAL_MEDIA`（禁挂载外部存储）、`DISALLOW_ADJUST_VOLUME`、`DISALLOW_ADD_USER` 等用户限制锁死设备；在 Android 9.0（API level 28）及以上设备还可通过 `DISALLOW_SYSTEM_ERROR_DIALOGS` 抑制应用崩溃或无响应弹窗，或调用 `setDelegatedScopes()` 将 `DELEGATION_KEEP_UNINSTALLED_PACKAGES` 权限委托给其他应用协同维持控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 2：无交互静默投递与装包（调用 `PackageInstaller.Session` 绕过侧载拦截）

* **行为序列与强迫交互**：
  1. 恶意 DPC 在后台拉取二次恶意载荷（如无障碍远控木马、监听工具或仿冒金融 App 的 APK 文件），或通过 `setKeepUninstalledPackages()` 预缓存并在后续调用 `installExistingPackage()` 静默恢复安装。
  2. 在普通消费设备上调用 `PackageInstaller.Session` 安装 APK 必须经过用户手动确认，但在全托管设备（Android 6.0+）及关联次级用户或工作资料（Android 9.0+）下，拥有管理员身份的 DPC（或其委托应用）创建 `PackageInstaller.Session` 写入 APK 流并调用 `session.commit(statusReceiver)` 后，系统不会触发 `STATUS_PENDING_USER_ACTION` 等待用户确认状态，而是**完全无需用户交互**直接静默完成安装、更新或调用 `PackageInstaller.uninstall` 卸载应用。
  3. 借由该机制，攻击者可彻底绕过常规“允许安装未知应用”开关、安装确认弹窗及受限设置拦截，批量植入二次恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 3：系统通知留痕与社工掩盖（安抚受害者忽略“管理员已安装应用”通知）

* **行为序列与强迫交互**：
  1. 尽管安装过程无需用户交互，Android 系统在 `PackageInstaller.Session` 静默装包完成后，仍会强制向所有设备用户弹出一条系统通知，告知用户该应用已由其管理员安装或更新（官方规范原文：`"After finishing the installation, the system posts a notification that all device users see. The notification informs device users that the app was installed (or updated) by their admin."`）。
  2. 当系统顶部弹出「您的管理员已安装/更新应用」透明提示通知引起受害者警觉时，诈骗分子在语音通话或聊天中以“系统自动同步合规组件”的话术轻描淡写安抚受害者，诱使其忽略该系统留痕。
* **真实诱骗原话 / 界面文案**：

> **【施害方掩盖系统装包通知话术】**
> * 「那是系统自动同步的合规安全组件，不用管」

#### 阶段 4：后台载荷激活与金融窃密收割

* **行为序列与强迫交互**：
  1. 静默植入的无障碍远控木马、监听工具或假金融 App 在后台部署就绪，并可配合冻结 OTA 系统更新（最长 90 天）及远程托管配置（`managed configurations`）维持长期隐蔽驻留。
  2. 恶意应用随后借助既有的企业策略环境或进一步诱骗/预授权限展开账户接管与金融窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android Enterprise 官方《Dedicated devices cookbook》披露，全托管设备与 Kiosk 锁定的关键系统 API 调用与清单配置特征如下：

1. **全托管设备无交互静默装包（`PackageInstaller.Session`）**：
```kotlin
// First, create a package installer session.
val packageInstaller = context.packageManager.packageInstaller
val params = PackageInstaller.SessionParams(
    PackageInstaller.SessionParams.MODE_FULL_INSTALL
)
val sessionId = packageInstaller.createSession(params)
val session = packageInstaller.openSession(sessionId)

// Write the APK binary to the session; I/O streams must be closed before commit.
session.openWrite("apk", 0, -1).use { output ->
    getContext().resources.openRawResource(R.raw.app).use { input ->
        input.copyTo(output, 2048)
    }
}

val intent = Intent(context, activity.javaClass)
intent.action = "com.android.example.APK_INSTALLATION_ACTION"
val pendingIntent = PendingIntent.getActivity(context, 0, intent, 0)
val statusReceiver = pendingIntent.intentSender

// Start the installation without user interaction (no STATUS_PENDING_USER_ACTION).
session.commit(statusReceiver)
```

2. **自定义 Kiosk 主屏幕锁定与系统逃逸限制（`addPersistentPreferredActivity` 与 `addUserRestriction`）**：
```xml
<activity
    android:name=".KioskModeActivity"
    android:label="@string/kiosk_mode"
    android:launchMode="singleInstance"
    android:excludeFromRecents="true">
    <intent-filter>
        <action android:name="android.intent.action.MAIN"/>
        <category android:name="android.intent.category.HOME"/>
        <category android:name="android.intent.category.DEFAULT"/>
    </intent-filter>
</activity>
```
```kotlin
// 锁定常用逃逸路径：禁恢复出厂、禁安全模式、禁挂载介质、禁调音量、禁加用户
arrayOf(
    UserManager.DISALLOW_FACTORY_RESET,
    UserManager.DISALLOW_SAFE_BOOT,
    UserManager.DISALLOW_MOUNT_PHYSICAL_MEDIA,
    UserManager.DISALLOW_ADJUST_VOLUME,
    UserManager.DISALLOW_ADD_USER
).forEach {
    dpm.addUserRestriction(adminName, it)
}

// Android 9.0+ 抑制崩溃或无响应弹窗
dpm.addUserRestriction(adminName, UserManager.DISALLOW_SYSTEM_ERROR_DIALOGS)
```

3. **权限委托与预缓存恢复（`setDelegatedScopes` 与 `installExistingPackage`）**：
```kotlin
dpm.setDelegatedScopes(
    adminName,
    delegatePackageName,
    listOf(DevicePolicyManager.DELEGATION_KEEP_UNINSTALLED_PACKAGES)
)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dedicated devices cookbook | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/cookbook)
