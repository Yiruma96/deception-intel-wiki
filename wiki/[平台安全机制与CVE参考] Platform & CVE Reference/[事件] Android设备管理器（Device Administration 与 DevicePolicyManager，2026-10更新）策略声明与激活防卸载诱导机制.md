# [事件] Android设备管理器（Device Administration 与 DevicePolicyManager，2026-10更新）策略声明与激活防卸载诱导机制

* **攻击类型**：高危系统权限诱导与防卸载持久化（Device Administration / `BIND_DEVICE_ADMIN` 激活诱导 + 设备管理器取消激活与卸载阻断）
* **活跃时间与地区**：2026-10-23 文档更新（Android Enterprise 官方梳理自 Android 2.2 API 8 起引入的传统 Device Administration API 机制及传统管理策略废弃现状 `Device admin deprecation`） · 全球 Android 生态
* **涉事软件与样本**：核心系统机制与配置组件：`android.permission.BIND_DEVICE_ADMIN`、`android.app.action.DEVICE_ADMIN_ENABLED`、`android.app.device_admin`、`res/xml/device_admin.xml`（`<device-admin><uses-policies>` 下声明 `force-lock`、`limit-password` 等策略）；系统 API 与回调类：`DeviceAdminReceiver`（`onDisabled` 回调）、`DevicePolicyManager`（`ACTION_ADD_DEVICE_ADMIN`、`EXTRA_DEVICE_ADMIN`、`EXTRA_ADD_EXPLANATION`、`isAdminActive`、`setPasswordQuality`、`setPasswordMinimumLength`、`setPasswordMinimumUpperCase`、`isActivePasswordSufficient`、`ACTION_SET_NEW_PASSWORD`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：清单权限绑定与高危管理策略预声明

* **行为序列与强迫交互**：
  1. 恶意软件（如勒索软件或银行木马）仿照企业设备管理规范，在 `AndroidManifest.xml` 中注册继承自 `DeviceAdminReceiver` 的广播接收器，绑定权限 `android.permission.BIND_DEVICE_ADMIN`，并通过 `<meta-data android:name="android.app.device_admin" android:resource="@xml/device_admin"/>` 指向策略配置 XML，同时监听 `android.app.action.DEVICE_ADMIN_ENABLED` 动作。
  2. 在 `res/xml/device_admin.xml` 的 `<uses-policies>` 标签内声明所需管理能力（如 `force-lock` 强制锁屏、`limit-password` 限制密码强度等）；按 Android 框架约束，若未在 XML 中预先声明对应策略而直接调用 `DevicePolicyManager` 方法，运行时会抛出 `SecurityException`，因此恶意应用必然在安装前静态声明高危策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：循环拉起系统激活页并借助说明文案诱导激活

* **行为序列与强迫交互**：
  1. 应用启动后调用 `policy.isAdminActive()` 检测自身是否已激活为设备管理员；若尚未激活，即构造 `Intent(DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN)`，写入 `EXTRA_DEVICE_ADMIN` 组件标识及可选说明字段 `EXTRA_ADD_EXPLANATION`，通过 `startActivityForResult` 强制拉起系统级“激活设备管理应用”确认页面。
  2. 系统激活页面会将 `device_admin.xml` 中声明的全部策略清单与开发者传入的 `EXTRA_ADD_EXPLANATION` 说明文案同时展示给用户；恶意软件常在该说明文案中将高危管理权限包装为安全防护或防误删控件，诱使用户点击“Activate”（激活）。
  3. 依据 Android Enterprise 官方文档阐述的控制流设计，若用户点击取消（Cancel）、返回键（Back）或 Home 键放弃激活，恶意应用可在引导页 Activity 的 `onResume()` 生命周期回调中重新检查 `isAdminActive()` 状态并立即再次弹出系统激活请求，形成高频循环逼迫直至用户屈服点选激活。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 系统设备管理员激活确认界面会向用户展示 `device_admin.xml` 中声明的策略权限清单，并同步渲染应用通过 `EXTRA_ADD_EXPLANATION` 传入的自定义解释文案以说明为何请求成为设备管理员；若用户点击取消、返回键或 Home 键退出，应用可通过 `onResume()` 循环重新评估状态并再次弹出激活引导界面直至用户选择 "Activate"。

#### 阶段 3：设备管理器激活与防卸载、锁屏策略对抗

* **行为序列与强迫交互**：
  1. 用户点击确认激活后，应用正式成为活跃设备管理员（`isAdminActive()` 返回 `true`），获得通过 `DevicePolicyManager` 执行系统级管理策略的权限（尽管 Google 已在后续版本中将部分传统设备管理员高危策略标记为 `Device admin deprecation`）。
  2. 只要应用处于活跃设备管理员状态，Android 系统在常规应用设置与桌面长按卸载路径下均会禁止直接卸载该应用；受害者必须先进入系统设置找到并手动取消激活该设备管理员。
  3. 当用户尝试进入系统设置取消激活时，应用注册的 `DeviceAdminReceiver` 可通过 `onDisabled` 回调感知即将被停用的事件以触发清理或对抗逻辑；在勒索与银行木马实战场景中，攻击者还常调用 `force-lock` 强制锁屏或 `ACTION_SET_NEW_PASSWORD` 变更解锁策略，甚至配合无障碍服务拦截撤权窗口以拖延受害者卸载处置时间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **策略声明文件与 Manifest 广播接收器配置（`res/xml/device_admin.xml` & `AndroidManifest.xml`）**：

```xml
<!-- res/xml/device_admin.xml -->
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-policies>
        <limit-password />
        <!-- 恶意软件常同时声明 <force-lock /> 等高危策略 -->
    </uses-policies>
</device-admin>
```

```xml
<!-- AndroidManifest.xml -->
<receiver
    android:name=".Policy$PolicyAdmin"
    android:permission="android.permission.BIND_DEVICE_ADMIN">
    <meta-data
        android:name="android.app.device_admin"
        android:resource="@xml/device_admin" />
    <intent-filter>
        <action android:name="android.app.action.DEVICE_ADMIN_ENABLED" />
    </intent-filter>
</receiver>
```

* **触发系统激活页与 `EXTRA_ADD_EXPLANATION` 话术注入模式（Kotlin）**：

```kotlin
if (!policy.isAdminActive()) {
    val activateDeviceAdminIntent = Intent(DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN)
    activateDeviceAdminIntent.putExtra(
        DevicePolicyManager.EXTRA_DEVICE_ADMIN,
        policy.getPolicyAdmin()
    )
    // 系统会在激活确认页直接展示 EXTRA_ADD_EXPLANATION 文本
    activateDeviceAdminIntent.putExtra(
        DevicePolicyManager.EXTRA_ADD_EXPLANATION,
        resources.getString(R.string.device_admin_activation_message)
    )
    startActivityForResult(activateDeviceAdminIntent, REQ_ACTIVATE_DEVICE_ADMIN)
}
// 注：官方文档指出可在 onResume() 中重新检测激活状态，当用户按 Cancel/Back/Home 放弃时再次弹出激活页
```

* **停用监听回调（`DeviceAdminReceiver.onDisabled`）与 `DevicePolicyManager` 策略执行（Kotlin）**：

```kotlin
class PolicyAdmin : DeviceAdminReceiver() {
    override fun onDisabled(context: Context, intent: Intent) {
        // Called when the app is about to be deactivated as a device administrator.
        super.onDisabled(context, intent)
        context.getSharedPreferences(APP_PREF, Activity.MODE_PRIVATE).edit().apply {
            clear()
            apply()
        }
    }
}
```

```kotlin
val dpm = context.getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
val policyAdmin = ComponentName(context, PolicyAdmin::class.java)

dpm.apply {
    setPasswordQuality(policyAdmin, PASSWORD_QUALITY_VALUES[passwordQuality])
    setPasswordMinimumLength(policyAdmin, passwordLength)
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.HONEYCOMB) {
        setPasswordMinimumUpperCase(policyAdmin, passwordMinUpperCase)
    }
}

if (!dpm.isActivePasswordSufficient) {
    // 强制拉起系统密码修改页
    Intent(DevicePolicyManager.ACTION_SET_NEW_PASSWORD).also { intent ->
        startActivity(intent)
    }
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Enhancing security with device management policies | Android Enterprise](https://developer.android.com/work/device-management-policy)
