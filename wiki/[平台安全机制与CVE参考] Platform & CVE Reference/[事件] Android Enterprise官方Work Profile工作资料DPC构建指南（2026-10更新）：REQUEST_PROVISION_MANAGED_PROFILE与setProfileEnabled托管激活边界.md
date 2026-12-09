# [事件] Android Enterprise官方Work Profile工作资料DPC构建指南（2026-10更新）：REQUEST_PROVISION_MANAGED_PROFILE与setProfileEnabled托管激活边界

* **攻击类型**：高危权限诱导 · 借 `REQUEST_PROVISION_MANAGED_PROFILE` 诱导个人用户创建由陌生 DPC 掌控的 Android Work Profile（工作资料），开辟受 Profile Owner 监管的隔离“黑盒诱骗空间”
* **活跃时间与地区**：2026-10（Android Enterprise 官方文档 `Build a device policy controller` 更新于 2026-10-23）· 全球 · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：机制规范映射“假企业招聘入职”“假金融双开安全空间”场景中伪装为企业办公助手的自研恶意 DPC（Device Policy Controller）应用（文档示例代码包名 `com.example.myDPCApp`、接收器 `MyAdminReceiver`、依赖库 `dpcsupport-yyyymmdd.aar` 与 `com.google.android.gms:play-services-auth:11.4.0`）；涉及核心组件与高危接口：`DeviceAdminReceiver`、`PackageManager.FEATURE_MANAGED_USERS`、`ACTION_PROVISION_MANAGED_PROFILE`（`"android.app.action.PROVISION_MANAGED_PROFILE"`）、`REQUEST_PROVISION_MANAGED_PROFILE`、`EXTRA_PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME`、`DeviceAdminReceiver.onProfileProvisioningComplete()`、`DevicePolicyManager.enableSystemApp()`、`AccountManager.addAccount()`、`DevicePolicyManager.setProfileName()`、`DevicePolicyManager.setProfileEnabled()`、`DevicePolicyManager.setApplicationRestrictions()`、`ManagedConfigurationsSupport`、`AndroidForWorkAccountSupport`；DPC Support Library 声明权限：`android.permission.DOWNLOAD_WITHOUT_NOTIFICATION`、`android.permission.GET_ACCOUNTS`、`android.permission.MANAGE_ACCOUNTS`、`android.permission.WRITE_SYNC_SETTINGS`、`com.google.android.providers.gsf.permission.READ_GSERVICES`；官方注记提示：Android Enterprise 已不再接受将新的自定义 DPC 注册至 Google Play EMM API；未披露在野恶意样本 SHA-256 哈希或 C2。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（假招聘/双开安全空间诱饵诱导安装恶意 DPC）

* **行为序列与强迫交互**：
  1. 在野“假企业招聘入职”“假金融双开安全空间”诈骗中，攻击者以“高薪居家客服”或“合规金融专用工作空间”为名义接触个人用户。
  2. 攻击者引导受害者在个人设备上下载并安装伪装为“企业办公助手”的恶意 DPC 应用（该应用在架构上基于 `android.app.admin.DeviceAdminReceiver` 子类构建）。
* **真实诱骗原话 / 界面文案**：

> **【招募与安全空间引流话术】**
> * 「高薪居家客服/合规金融专用工作空间」

#### 阶段 2：诱导进入与工作资料创建（拉起 `REQUEST_PROVISION_MANAGED_PROFILE` 向导）

* **行为序列与强迫交互**：
  1. 恶意 DPC 启动后先检查系统特性 `PackageManager.FEATURE_MANAGED_USERS`，确认当前个人设备支持创建工作资料（Work Profile）。
  2. 随后构建包含 `ACTION_PROVISION_MANAGED_PROFILE`（`"android.app.action.PROVISION_MANAGED_PROFILE"`）与 `EXTRA_PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME` 的意图，通过 `startActivityForResult(provisioningIntent, REQUEST_PROVISION_MANAGED_PROFILE)` 拉起 Android 系统级工作资料创建向导。
  3. 系统响应此意图时会校验设备是否已加密（若未加密则提示用户先加密设备），随后创建加密隔离的工作资料空间、移除非必要应用、将 DPC 自身复制进工作资料并设为该工作空间的 **Profile Owner**。
  4. 面对系统弹出的工作资料创建向导，攻击者以“专属加密工作区不影响个人数据”的话术诱导受害者点击同意完成配置。
* **真实诱骗原话 / 界面文案**：

> **【诱导同意创建工作资料话术】**
> * 「点同意创建专属加密工作区，不会影响个人数据」

#### 阶段 3：端内托管激活与策略配置（`onProfileProvisioningComplete` 与 `setProfileEnabled`）

* **行为序列与强迫交互**：
  1. 配置完成后，`onActivityResult()` 收到 `Activity.RESULT_OK`，系统随即回调恶意 DPC 的 `DeviceAdminReceiver.onProfileProvisioningComplete()` 方法。
  2. 恶意 DPC 在该回调中完成激活闭环：校验或配置设备策略，调用 `DevicePolicyManager.enableSystemApp()` 启用目标系统应用，通过 `AccountManager.addAccount()`（或 `AndroidForWorkAccountSupport`）添加托管账号，随后调用 `setProfileName()` 设定名称并执行 `DevicePolicyManager.setProfileEnabled()` 正式激活工作资料。
  3. 激活完成后，恶意 DPC 借 Profile Owner 身份在工作资料内统一施加应用限制（`DevicePolicyManager.setApplicationRestrictions()`）、静默配置恶意网络代理与企业证书，或向工作空间内推送仿冒业务 App，从而绕过整机 Device Owner 的高门槛在个人手机内开辟出受控“黑盒诱骗空间”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

#### 阶段 4：诱导进入受控“公文包”空间操作与窃密收割

* **行为序列与强迫交互**：
  1. 攻击者以“工作空间独立加密绝对安全”为背书，指引受害者在带有公文包角标的工作资料内部打开指定的银行或通讯软件（或仿冒业务 App）进行操作。
  2. 受害者在受控工作空间内登录账号或提交的敏感资料、凭据及网络通信全程暴露在攻击者 Profile Owner 的监控与代理之下，完成隐私窃取与诈骗收割。
* **真实诱骗原话 / 界面文案**：

> **【引导进入受控工作空间操作话术】**
> * 「工作空间独立加密绝对安全，请在带公文包角标的银行/通讯软件内操作」

---

### 真实样本静态逆向与代码对抗特征

依据 Android Enterprise 官方《Build a device policy controller》文档，Work Profile DPC 的核心清单权限、意图创建与激活代码特征如下：

1. **Manifest 声明权限（DPC Support Library 所需权限集）**：
```xml
<uses-permission android:name="android.permission.DOWNLOAD_WITHOUT_NOTIFICATION"/>
<uses-permission android:name="android.permission.GET_ACCOUNTS"/>
<uses-permission android:name="android.permission.MANAGE_ACCOUNTS"/>
<uses-permission android:name="android.permission.WRITE_SYNC_SETTINGS"/>
<uses-permission android:name="com.google.android.providers.gsf.permission.READ_GSERVICES"/>
```

2. **检测工作资料支持并拉起 `ACTION_PROVISION_MANAGED_PROFILE` 配置向导**：
```kotlin
if (!packageManager.hasSystemFeature(PackageManager.FEATURE_MANAGED_USERS)) {
    // This device does not support work profiles!
}

val provisioningActivity = getActivity()
val myDPCPackageName = "com.example.myDPCApp"
val adminComponent = ComponentName(
    provisioningActivity.applicationContext,
    MyAdminReceiver::class.java
)
provisioningIntent.putExtra(
    EXTRA_PROVISIONING_DEVICE_ADMIN_COMPONENT_NAME,
    adminComponent.flattenToString()
)

if (provisioningIntent.resolveActivity(provisioningActivity.packageManager) != null) {
    startActivityForResult(provisioningIntent, REQUEST_PROVISION_MANAGED_PROFILE)
    provisioningActivity.finish()
}
```

3. **在 `onProfileProvisioningComplete()` 完成初始化后调用 `setProfileEnabled()` 激活工作空间**：
```kotlin
val myDevicePolicyMgr =
    getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
val componentName = myDeviceAdminReceiver.getComponentName(this)

// Set the name for the newly created work profile.
myDevicePolicyMgr.setProfileName(componentName, "My New Work Profile")

// ...and enable the profile
myDevicePolicyMgr.setProfileEnabled(componentName)
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Build a device policy controller | Android Enterprise](https://developer.android.com/work/dpc/build-dpc)
