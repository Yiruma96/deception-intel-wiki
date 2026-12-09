# [事件] Android工作资料（Work Profiles）容器隔离安全架构（2026-10更新）：阻断个人空间侧载木马跨容器窃取办公数据

* **攻击类型**：Android 跨容器横向越权与 WebView 凭据窃取风险（个人空间恶意应用 / 恶意第三方 SDK 越界访问企业数据与监听通知）
* **活跃时间与地区**：2026 年 10 月更新（机制自 Android 5.0 / API 21 引入，Android 6.0+ 与 Android 8.0 / API 26 持续增强） · 全球
* **涉事软件与样本**：Android Enterprise 工作资料（Managed Profiles / Work Profile）隔离机制；关联测试载体与 API：`TestDPC`（`com.afwsamples.testdpc/.DeviceAdminReceiver`）、`DevicePolicyManager`（`setPermittedCrossProfileNotificationListeners()`、`getApplicationRestrictions()`）、`FileProvider`、`NotificationListenerService`、`WebView` 与 Chrome Custom Tabs（Chrome 45+）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：个人设备混用与工作资料边界建立
* **行为序列与强迫交互**：
  1. 在 BYOD（个人设备办公）场景中，员工在同一台 Android 设备上同时运行个人应用与公司专用应用及机密数据（如企业电子邮件与联系人）。
  2. 组织在设备主用户账号（例如 `UserInfo{0:Drew:13}`）下部署受管理的 **工作资料（Work Profile）**（例如 `UserInfo{10:Work profile:30}`），由 IT 管理员通过设备政策控制器（DPC）与 `DevicePolicyManager` 对企业容器内的应用分发（Managed Google Play）、带徽章的工作应用及设备功能实施独立策略控制，同时保留个人空间由用户自主控制。
  3. 当开发者或用户通过 USB 等方式向已配备工作资料的设备侧载安装 APK 时，系统会将同一应用同时安装到个人资料与工作资料中；未正确适配或携带恶意模块的个人空间应用由此试图探测或跨越容器边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：跨容器 Intent 调用与文件 URI 越界探测
* **行为序列与强迫交互**：
  1. 个人资料或工作资料内运行的应用尝试发起跨资料 Intent 跳转，或试图直接通过基于设备绝对路径的 `file:` URI 访问另一容器存储区域中的文件。
  2. 由于个人资料与工作资料拥有各自独立的文件系统与存储区域，一个资料中有效的 `file:` URI 在另一资料中完全无效；如果 IT 管理员未许可该 Intent 跨越边界且当前资料中不存在可处理的组件，未调用 `Intent.resolveActivity()` 校验的请求将直接失败并导致应用意外关闭。
  3. 即使应用调用 `Context.grantUriPermission()` 授予文件访问权，该授权也仅对同一资料内的目标应用生效，无法跨越资料边界；正规跨资料文件共享必须通过 `FileProvider` 生成内容 URI（`content://`）并随 Intent 显式传递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：个人空间监听工作资料通知与 WebView 凭据窃取利用面
* **行为序列与强迫交互**：
  1. **通知监听侧向暴露**：尽管系统会直接忽略工作资料内部应用的 `NotificationListenerService`，但运行在**个人资料**中的应用在默认情况下可以接收到工作资料应用的通知回调，从而形成敏感通知信息外泄通道（直至 Android 8.0 / API 26 起，DPC 可通过 `DevicePolicyManager.setPermittedCrossProfileNotificationListeners()` 仅放行许可名单内的个人应用并阻断其余监听）。
  2. **WebView 单点登录劫持与恶意 SDK 窃密**：企业用户常在多个办公应用中通过应用内 `WebView` 登录工作账号；与系统浏览器隔离的 Custom Tabs 不同，`WebView` 环境允许恶意应用或宿主内嵌的恶意第三方 SDK 检查 Cookie 或向页面注入 JavaScript，直接读取并窃取用户的企业登录凭据。
  3. 若托管配置下发异常，`getApplicationRestrictions()` 返回包含 `KEY_RESTRICTIONS_PENDING` 为 `true` 的 Bundle，表明设备处于受管状态但 DPC 尚未完成正确配置，此时应用若未阻断访问并引导联系 IT 管理员，可能暴露未受策略保护的执行窗口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：容器隔离阻断与跨端隔离加固
* **行为序列与强迫交互**：
  1. 依托 Android 5.0+ 全盘加密、独立企业容器、受限跨资料 Intent 策略及隔离存储区，个人空间中被诱导安装的普通恶意软件无法通过文件系统路径直接读取工作资料中的企业文档与邮箱数据。
  2. 企业侧通过 DPC 禁用高危跨资料 Intent、收紧 `setPermittedCrossProfileNotificationListeners()` 许可名单、强制使用 Chrome Custom Tabs（API 15+ / Chrome 45+，共享 Cookie 且宿主无法窥探内容）替代 `WebView` 认证，并利用 `ACTION_APPLICATION_RESTRICTIONS_CHANGED` 动态广播在 `onStart()` / `onResume()` 实时同步最新管控策略，从而封堵侧向绕过路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨资料 Intent 可达性预检与隔离边界（Kotlin）**：
```kotlin
fun startTimer(message: String, seconds: Int) {
    val timerIntent = Intent(AlarmClock.ACTION_SET_TIMER).apply {
        putExtra(AlarmClock.EXTRA_MESSAGE, message)
        putExtra(AlarmClock.EXTRA_LENGTH, seconds)
        putExtra(AlarmClock.EXTRA_SKIP_UI, true)
    }
    if (timerIntent.resolveActivity(packageManager) == null) {
        // Can't resolve the intent! Fail this operation cleanly
    } else {
        startActivity(timerIntent)
    }
}
```

* **隔离存储下的内容 URI 安全共享（替代跨容器失效的 `file:` URI）**：
```kotlin
val fileToShare = File(fileUriToShare)
val contentUriToShare: Uri = FileProvider.getUriForFile(
    context,
    "com.example.myapp.fileprovider",
    fileToShare
)
```

* **TestDPC 与多用户容器隔离调试指令**：
```bash
# 查看设备上的主用户与工作资料用户 ID
$ adb shell pm list users
UserInfo{0:Drew:13} running
UserInfo{10:Work profile:30} running

# 在工作资料容器（User 10）中定向启动应用
$ adb shell am start --user 10 \
  -n "com.example.myapp/com.example.myapp.testactivity" \
  -a android.intent.action.MAIN -c android.intent.category.LAUNCHER

# 将 TestDPC 配置为完全受管设备的 Device Owner
adb shell dpm set-device-owner com.afwsamples.testdpc/.DeviceAdminReceiver
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [工作资料 | Android Enterprise](https://developer.android.com/work/managed-profiles?hl=zh-cn)
  * [Developer guide | Android Enterprise](https://developer.android.com/work/guide)
