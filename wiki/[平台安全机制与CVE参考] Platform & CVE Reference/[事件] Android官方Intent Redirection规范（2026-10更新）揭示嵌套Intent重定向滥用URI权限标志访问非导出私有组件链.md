# [事件] Android官方Intent Redirection规范（2026-10更新）揭示嵌套Intent重定向滥用URI权限标志访问非导出私有组件链

* **攻击类型**：平台组件交互越权（OWASP MASVS-PLATFORM: Platform Interaction）—— Intent 重定向（Intent Redirection）滥用嵌套 Intent 与 URI 权限标志访问非导出私有组件
* **活跃时间与地区**：2026-10 更新（官方规范涵盖 Android 12 / API 31 调试检测及 Android 16 默认安全加固机制） · 全球 · 适用于从外部输入提取并转发嵌套 Intent 的 Android 应用（原文未披露具体发案数、感染量或涉案金额）
* **涉事软件与样本**：直接转发外部 Intent 中序列化/字符串化嵌套 Intent 的脆弱 Android 应用、非导出（unexported）`ContentProvider` 组件；涉及系统机制与 API 包括 `getParcelableExtra()`、`startActivity()`、`startService()`、`bindService()`、`FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION`、`FLAG_GRANT_PERSISTABLE_URI_PERMISSION`、`FLAG_GRANT_PREFIX_URI_PERMISSION`、`IntentSanitizer`、`PendingIntent`、`resolveActivity()`、`removeLaunchSecurityProtection()`、`getCallingActivity()`、`checkCallingPermission()` 与 `StrictMode`；无特定恶意家族、包名、域名或哈希披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定位存在嵌套 Intent 转发缺陷的高信任应用

* **行为序列与强迫交互**：
  1. 攻击者分析同机目标高信任 Android 应用，寻找可将外部传入的序列化 Intent（例如嵌套在 `extras` 字段中的 `Intent` 对象，或经序列化为字符串后再解析的 Intent）直接用于启动新组件的导出入口。
  2. 目标脆弱应用常在权限校验环节存在常见错误（Common Mistakes）：例如仅检查 `getCallingActivity()` 是否非空（恶意应用可使该函数返回 `null`），或误以为 `checkCallingPermission()` 在所有上下文中均有效且会抛出异常（实际上该方法仅返回整数状态码）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构造受控嵌套 Intent 并投递至脆弱组件

* **行为序列与强迫交互**：
  1. 攻击者构造外部 Intent，并在其 `extras` 中嵌入一个完全或部分受攻击者控制的嵌套 Intent（或部分篡改目标跳转参数），同时可能附带 `FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION` 等 URI 授权标志。
  2. 攻击者向脆弱应用投递该外部 Intent；若脆弱应用未采用不可变 `PendingIntent`、未使用 `IntentSanitizer` 或未通过 `resolveActivity()` 校验目标包名与类名，亦未清除 URI 权限标志（或在 Android 16 上显式调用 `removeLaunchSecurityProtection()` 关闭了默认安全加固），系统便会将控制权转入转发流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：在脆弱应用上下文中触发组件重定向

* **行为序列与强迫交互**：
  1. 脆弱应用通过 `getParcelableExtra()` 等方式解包提取出受控的嵌套 Intent，并立即将其传入 `startActivity()`、`startService()` 或 `bindService()` 发起组件启动。
  2. 此次组件启动完全在脆弱应用的身份与权限上下文（Context of a Vulnerable App）中执行，从而绕过了原本针对外部调用者的组件导出隔离与权限边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：执行内部私有功能并越权访问非导出 ContentProvider

* **行为序列与强迫交互**：
  1. 攻击者借脆弱应用上下文执行原本仅限内部使用的特权功能（Internal Features）。
  2. 攻击者进一步利用重定向后的 Intent 及未清除的 URI 授权标志，越权访问受保护的私有组件，例如目标应用内部未导出（unexported）的 `ContentProvider` 对象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **漏洞成因与常见校验失误**：
  * 核心缺陷：从外部 `Intent` 的 `extras` 字段反序列化（`unparcels`）嵌套 `Intent` 或解析字符串化的 `Intent`，未清除 `FLAG_GRANT_READ_URI_PERMISSION`、`FLAG_GRANT_WRITE_URI_PERMISSION`、`FLAG_GRANT_PERSISTABLE_URI_PERMISSION`、`FLAG_GRANT_PREFIX_URI_PERMISSION` 标志即直接转发。
  * 常见开发误区：
    1. 依赖 `getCallingActivity()` 返回非空进行来源判定（恶意应用可提供 `null` 值）。
    2. 误假设 `checkCallingPermission()` 在所有上下文都生效，或误认为其校验失败会抛出异常（实际返回整型结果）。
  * 运行时检测（Android 12 / API 31+）：启用 `StrictMode` 调试特性后，若应用既从传入 Intent 的 extras 中解包嵌套 Intent、又立即将其传给 `startActivity()` / `startService()` / `bindService()`，系统会判定为不安全 Intent 启动（unsafe intent launch）并触发 `StrictMode` 违规告警。
* **官方推荐的目标组件白名单校验（`resolveActivity`）**：

```kotlin
val intent = getIntent()

// Get the component name of the nested intent.
val forward = intent.getParcelableExtra<Parcelable>("key") as Intent
val name: ComponentName = forward.resolveActivity(packageManager)

// Check that the package name and class name contain the expected values.
if (name.packagename == "safe_package" && name.className == "safe_class") {
    // Redirect the nested intent.
    startActivity(forward)
}
```

```java
Intent intent = getIntent();

// Get the component name of the nested intent.
Intent forward = (Intent) intent.getParcelableExtra("key");
ComponentName name = forward.resolveActivity(getPackageManager());

// Check that the package name and class name contain the expected values.
if (name.getPackageName().equals("safe_package") && name.getClassName().equals("safe_class")) {
    // Redirect the nested intent.
    startActivity(forward);
}
```

* **官方推荐的 `IntentSanitizer` 清洗机制**：

```kotlin
val intent = IntentSanitizer.Builder()
    .allowComponent("com.example.ActivityA")
    .allowData("com.example")
    .allowType("text/plain")
    .build()
    .sanitizeByThrowing(intent)
```

```java
Intent intent = new IntentSanitizer.Builder()
    .allowComponent("com.example.ActivityA")
    .allowData("com.example")
    .allowType("text/plain")
    .build()
    .sanitizeByThrowing(intent);
```

* **Android 16 默认加固与高危退出接口（慎用）**：
  * Android 16 默认内置针对 Intent 重定向利用的安全加固机制；若应用因合法业务兼容性需要退出该保护，需显式调用 `removeLaunchSecurityProtection()`（官方警示仅在绝对必要时谨慎使用）：

```kotlin
val i = intent
val iSublevel: Intent? = i.getParcelableExtra("sub_intent")
iSublevel?.removeLaunchSecurityProtection() // Opt out from hardening
iSublevel?.let {
    startActivity(it)
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Intent redirection | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/intent-redirection)
