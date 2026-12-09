# [事件] Android DeviceAdminReceiver撤权警告（EXTRA_DISABLE_WARNING）恐吓阻拦机制（2026-12更新）：木马在取消激活前夕注入“清除数据”假恐吓

* **攻击类型**：高危权限诱导 · 系统机制滥用 · 设备管理员取消激活前置回调（`onDisableRequested` / `EXTRA_DISABLE_WARNING`）注入自定义恐吓文案阻挠撤权
* **活跃时间与地区**：Android Developers 官方 API 文档持续维护至 2026 年 12 月 4 日更新版本 · 面向全球所有支持 `DeviceAdminReceiver` 的 Android 设备 · 属系统原生组件回调机制，原文未披露具体恶意样本感染数或涉案金额
* **涉事软件与样本**：Android 原生系统类 `android.app.admin.DeviceAdminReceiver`（继承自 `BroadcastReceiver`）；涉及系统权限 `android.permission.BIND_DEVICE_ADMIN`、广播动作 `ACTION_DEVICE_ADMIN_ENABLED` 与 `ACTION_DEVICE_ADMIN_DISABLE_REQUESTED`、附加字段 `EXTRA_DISABLE_WARNING`（常量值 `"android.app.extra.DISABLE_WARNING"`）及设备策略 XML（含 `wipe-data`、`force-lock`、`reset-password` 等策略声明）；未关联特定在野恶意家族包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备管理员组件声明与启用授权

* **行为序列与强迫交互**：
  1. 应用在 `AndroidManifest.xml` 中注册继承自 `DeviceAdminReceiver` 的广播接收器，声明 `android.permission.BIND_DEVICE_ADMIN` 权限与 `android.app.action.DEVICE_ADMIN_ENABLED` 动作，并通过 `android.app.device_admin` 元数据引用策略 XML 文件。
  2. 当用户启用该设备管理员后，系统发送 `ACTION_DEVICE_ADMIN_ENABLED` 广播并触发 `onEnabled(Context, Intent)` 回调，应用即可调用 `DevicePolicyManager` 接口执行所声明的策略（如锁屏 `force-lock`、重置密码 `reset-password` 或擦除数据 `wipe-data` 等）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户发起取消激活设备管理员操作

* **行为序列与强迫交互**：
  1. 当用户察觉异常或准备卸载该应用，进入系统设置尝试取消激活（Disable）对应的设备管理员时，系统并不会立即剥夺其管理员权限。
  2. 在真正执行禁用前，Android 系统先向该组件的 `DeviceAdminReceiver` 发送 `ACTION_DEVICE_ADMIN_DISABLE_REQUESTED`（`"android.app.action.DEVICE_ADMIN_DISABLE_REQUESTED"`）广播，并调用其 `onDisableRequested(Context, Intent)` 方法。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：应用借 `EXTRA_DISABLE_WARNING` 向系统确认窗注入自定义文本

* **行为序列与强迫交互**：
  1. 接收器在 `onDisableRequested(Context, Intent)` 中返回一个非空的 `CharSequence` 字符串，或在返回 Intent 中设置 `EXTRA_DISABLE_WARNING`（`"android.app.extra.DISABLE_WARNING"`）字段。
  2. 根据官方文档定义，若未设置（返回 `null`）则不显示警告；一旦设置了该文本，Android 系统将在用户最终确认停用设备管理员之前，把应用返回的这段自定义字符串展示在系统原生的确认对话框中。
  3. 当恶意应用（如勒索或防卸载木马）利用此机制时，可将虚构的严重后果（如假冒清除数据或锁机威吓）直接植入系统弹窗语境，利用系统对话框的视觉可信度诱导用户放弃停用。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方 API 参考文档，未披露具体恶意样本注入的逐字恐吓话术。

#### 阶段 4：恐吓阻挠撤权或最终完成禁用回收

* **行为序列与强迫交互**：
  1. 若受害者被自定义警告文案吓退并取消了停用操作，该应用将继续保留设备管理员激活状态，从而阻挠后续常规卸载流程。
  2. 仅当用户在警告展示后仍坚持确认停用，系统才会发送 `ACTION_DEVICE_ADMIN_DISABLED` 广播触发 `onDisabled(Context, Intent)`，在回调返回后彻底剥夺该应用对受保护 `DevicePolicyManager` API 的访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **典型 `AndroidManifest.xml` 设备管理员接收器声明（源自官方文档）**：

```xml
<receiver android:name=".app.DeviceAdminSample$DeviceAdminSampleReceiver"
        android:label="@string/sample_device_admin"
        android:description="@string/sample_device_admin_description"
        android:permission="android.permission.BIND_DEVICE_ADMIN">
    <meta-data android:name="android.app.device_admin"
               android:resource="@xml/device_admin_sample" />
    <intent-filter>
        <action android:name="android.app.action.DEVICE_ADMIN_ENABLED" />
    </intent-filter>
</receiver>
```

* **设备策略元数据声明示例（`device_admin_sample.xml`）**：

```xml
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-policies>
        <limit-password />
        <watch-login />
        <reset-password />
        <force-lock />
        <wipe-data />
        <expire-password />
        <encrypted-storage />
        <disable-camera />
        <disable-keyguard-features />
    </uses-policies>
</device-admin>
```

* **撤权前警告注入关键 API 接口与机制**：
  * 广播常量：`ACTION_DEVICE_ADMIN_DISABLE_REQUESTED` = `"android.app.action.DEVICE_ADMIN_DISABLE_REQUESTED"`
  * 警告文案字段：`EXTRA_DISABLE_WARNING` = `"android.app.extra.DISABLE_WARNING"`
  * 回调方法签名：`public CharSequence onDisableRequested(Context context, Intent intent)`（所有回调均运行在进程主线程，返回值直接决定系统停用确认框是否展示来自应用自身的警告文本）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeviceAdminReceiver | API reference - Android Developers](https://developer.android.com/reference/android/app/admin/DeviceAdminReceiver)
