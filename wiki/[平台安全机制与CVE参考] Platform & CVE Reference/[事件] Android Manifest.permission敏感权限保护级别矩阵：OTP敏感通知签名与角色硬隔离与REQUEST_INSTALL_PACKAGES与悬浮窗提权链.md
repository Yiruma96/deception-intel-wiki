# [事件] Android Manifest.permission敏感权限保护级别矩阵：OTP敏感通知签名与角色硬隔离与REQUEST_INSTALL_PACKAGES与悬浮窗提权链

* **攻击类型**：Android 高危权限保护级别边界与多阶段提权链规范基线（安装器释毒 `REQUEST_INSTALL_PACKAGES` → 悬浮窗覆盖 `SYSTEM_ALERT_WINDOW` → 通知/短信监听及无障碍权限 `BIND_ACCESSIBILITY_SERVICE` 分层隔离）
* **活跃时间与地区**：Android Developers 官方 API 参考规范持续生效（涵盖 API Level > 25 安装包请求限制及 API Level >= 23 悬浮窗显式授权机制；本条目整理收录于 2026-12） · 全球 Android 生态
* **涉事软件与样本**：规范载体为 Android 官方 `android.Manifest.permission` API 文档；涉及核心高危与隔离权限常量：`RECEIVE_SENSITIVE_NOTIFICATIONS`（`android.permission.RECEIVE_SENSITIVE_NOTIFICATIONS`）、`BIND_NOTIFICATION_LISTENER_SERVICE`（`android.permission.BIND_NOTIFICATION_LISTENER_SERVICE`）、`RECEIVE_SMS`（`android.permission.RECEIVE_SMS`）、`READ_SMS`（`android.permission.READ_SMS`）、`REQUEST_INSTALL_PACKAGES`（`android.permission.REQUEST_INSTALL_PACKAGES`）、`SYSTEM_ALERT_WINDOW`（`android.permission.SYSTEM_ALERT_WINDOW`）、`BIND_ACCESSIBILITY_SERVICE`（`android.permission.BIND_ACCESSIBILITY_SERVICE`）；涉及关键系统接口与动作：`Intent.ACTION_INSTALL_PACKAGE`、`Settings.ACTION_MANAGE_OVERLAY_PERMISSION`、`Settings.canDrawOverlays()`、`WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY`、`PackageInstaller.SessionParams.setWhitelistedRestrictedPermissions(java.util.Set)`（本文档为官方权限矩阵规范，无具体单一恶意家族哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：一阶段释放器借 `REQUEST_INSTALL_PACKAGES` 发起跨包安装请求

* **行为序列与强迫交互**：
  1. 根据 Android `Manifest.permission` 规范，任何面向 API Level > 25 的应用若要通过 `Intent.ACTION_INSTALL_PACKAGE` 请求安装其他软件包，必须声明 `android.permission.REQUEST_INSTALL_PACKAGES`。
  2. 在多阶段投毒链中，一阶段 Dropper 借该权限及对应“允许安装未知应用”系统授权入口引导用户批准安装二阶段载荷 APK（注：`Manifest.permission` API 文档中标注 `REQUEST_INSTALL_PACKAGES` 的保护级别字段为 `Protection level: signature`，实际面向第三方应用调用 `Intent.ACTION_INSTALL_PACKAGE` 时需经系统安装未知应用权限开关约束）。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方 API 参考文档，未披露具体黑产诱骗话术。

#### 阶段 2：常规短信与敏感 OTP 通知通道遭遇系统硬隔离

* **行为序列与强迫交互**：
  1. 二阶段载荷在尝试直接窃取短信与通知中的一次性密码（OTP）时，受到 Android 权限保护级别矩阵的多重限制：
     - **短信硬限制权限（Hard Restricted Permission）**：`READ_SMS` 与 `RECEIVE_SMS` 虽属于 `Protection level: dangerous`，但被定义为硬限制权限；除非记录在案的安装器（installer on record）通过 `PackageInstaller.SessionParams.setWhitelistedRestrictedPermissions(java.util.Set)` 显式将其加入白名单，否则应用根本无法持有该权限。
     - **普通通知监听与 OTP 敏感通知隔离**：即便恶意应用引导用户绑定 `NotificationListenerService`（服务本身必须声明 `BIND_NOTIFICATION_LISTENER_SERVICE`，`Protection level: signature` 以确保仅系统可绑定），若缺少 `RECEIVE_SENSITIVE_NOTIFICATIONS` 权限，仍无法查看通知中包含的特定敏感信息，也无法在持有短信权限的情况下查询或接收包含一次性密码（One Time Passwords）的短信广播。
     - **敏感 OTP 权限签名与角色锁定**：`RECEIVE_SENSITIVE_NOTIFICATIONS` 的保护级别被严格限定为 `signature|preinstalled|knownSigner|role`，将普通第三方侧载或商店下载的恶意应用隔离在受保护 OTP 通道之外。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方 API 参考文档，未披露具体黑产诱骗话术。

#### 阶段 3：转向申请 `SYSTEM_ALERT_WINDOW` 悬浮窗覆盖权限

* **行为序列与强迫交互**：
  1. 由于难以直接突破硬限制短信权限与 `RECEIVE_SENSITIVE_NOTIFICATIONS` 的签名/预装/已知签名者/角色壁垒，恶意应用转而瞄准面向第三方开放显式审批的交互面权限 `android.permission.SYSTEM_ALERT_WINDOW`（`Protection level: signature|setup|appop|installer|pre23|development`）。
  2. 对于面向 API Level 23 及以上的应用，恶意应用通过发送携带 `Settings.ACTION_MANAGE_OVERLAY_PERMISSION` 动作的 Intent 将用户跳转至系统权限管理界面，诱导用户手动批准该权限；在运行期间，恶意应用可持续调用 `Settings.canDrawOverlays()` 轮询检测用户是否已完成授权。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方 API 参考文档，未披露具体黑产诱骗话术。

#### 阶段 4：顶层悬浮窗覆盖与系统绑定型辅助服务提权收割

* **行为序列与强迫交互**：
  1. 一旦获得 `SYSTEM_ALERT_WINDOW` 授权，恶意应用即可使用 `WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY` 窗口类型创建显示在所有其他应用最上层的悬浮界面（官方明确指出极少应用应使用此类系统级交互窗口）。
  2. 恶意应用借顶层窗口遮罩或伪装交互界面捕获用户输入的敏感凭据，并进一步配合声明 `BIND_ACCESSIBILITY_SERVICE`（`Protection level: signature`，确保仅系统进程可绑定 `AccessibilityService`）的无障碍服务实现界面内容读取与自动化交互劫持。
* **真实诱骗原话 / 界面文案**：原文为 Android 官方 API 参考文档，未披露具体黑产诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

依据 Android 官方 `Manifest.permission` API 参考文档，上述权限矩阵对应的核心常量定义、保护级别及系统校验机制如下：

1. **OTP 敏感通知与短信广播隔离权限（`RECEIVE_SENSITIVE_NOTIFICATIONS`）**
```java
public static final String RECEIVE_SENSITIVE_NOTIFICATIONS
// Protection level: signature|preinstalled|knownSigner|role
// Constant Value: "android.permission.RECEIVE_SENSITIVE_NOTIFICATIONS"
```
* **官方机制说明**：允许持有 `NotificationListenerService` 的应用接收含敏感信息的通知；未持有该权限的 `NotificationListenerService` 应用无法查看通知中的特定敏感信息。同时，该权限亦决定持有短信权限的应用能否查询并接收包含一次性密码（One Time Passwords）的短信广播。

2. **系统服务绑定与硬限制短信权限**
* **通知监听服务绑定权限（`BIND_NOTIFICATION_LISTENER_SERVICE`）**：
```java
public static final String BIND_NOTIFICATION_LISTENER_SERVICE
// Protection level: signature
// Constant Value: "android.permission.BIND_NOTIFICATION_LISTENER_SERVICE"
```
* **无障碍服务绑定权限（`BIND_ACCESSIBILITY_SERVICE`）**：
```java
public static final String BIND_ACCESSIBILITY_SERVICE
// Protection level: signature
// Constant Value: "android.permission.BIND_ACCESSIBILITY_SERVICE"
```
* **短信读取与接收硬限制权限（`READ_SMS` / `RECEIVE_SMS`）**：
```java
public static final String READ_SMS
// Protection level: dangerous (hard restricted permission)
// Constant Value: "android.permission.READ_SMS"

public static final String RECEIVE_SMS
// Protection level: dangerous (hard restricted permission)
// Constant Value: "android.permission.RECEIVE_SMS"
```
* **安装器白名单约束**：上述两条短信权限均为 *hard restricted permission*，在记录在案的安装器通过 `PackageInstaller.SessionParams.setWhitelistedRestrictedPermissions(java.util.Set)` 将其列入白名单前，应用无法持有该权限。

3. **两阶段安装与顶层悬浮窗权限**
* **安装请求权限（`REQUEST_INSTALL_PACKAGES`）**：
```java
public static final String REQUEST_INSTALL_PACKAGES
// Protection level: signature
// Constant Value: "android.permission.REQUEST_INSTALL_PACKAGES"
```
  * 目标 API 高于 25 的应用必须持有该权限方可使用 `Intent.ACTION_INSTALL_PACKAGE` 发起安装请求。
* **悬浮窗覆盖权限（`SYSTEM_ALERT_WINDOW`）**：
```java
public static final String SYSTEM_ALERT_WINDOW
// Protection level: signature|setup|appop|installer|pre23|development
// Constant Value: "android.permission.SYSTEM_ALERT_WINDOW"
```
  * 允许使用 `WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY` 在全部应用之上绘制窗口；目标 API >= 23 的应用需通过 `Settings.ACTION_MANAGE_OVERLAY_PERMISSION` 请求用户显式授权，并通过 `Settings.canDrawOverlays()` 检查授权状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Manifest.permission | API reference - Android Developers](https://developer.android.com/reference/android/Manifest.permission)
