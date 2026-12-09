# [事件] Android DevicePolicyManager权限治理基线：setPermittedAccessibilityServices、setPermittedInputMethods与全局禁未知来源防线

* **攻击类型**：系统级高危权限诱导防御基线（针对第三方恶意无障碍服务诱导、第三方恶意输入法击键窃密、未知来源 APK 侧载及调试通道诱导，通过 `DevicePolicyManager` 实施操作系统层白名单锁定与用户限制治理）
* **活跃时间与地区**：全球范围 · 覆盖 Android 设备管理体系（Android O 起废弃 `INSTALL_NON_MARKET_APPS` 改用 `DISALLOW_INSTALL_UNKNOWN_SOURCES`，Android Q 起新增全用户未知来源限制常量 `DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY`，Android Developers 官方 API 参考持续维护更新）。
* **涉事软件与样本**：
  * **系统核心管控类与策略主体**：`android.app.admin.DevicePolicyManager`、`DeviceAdminReceiver`、`UserManager`；策略调用主体涵盖设备所有者（Device Owner，仅存于 System/Main User）、配置文件所有者（Profile Owner，含组织所有设备的托管资料 `getParentProfileInstance(ComponentName)`）以及持有特定管理权限的调用方（如 `Manifest.permission.MANAGE_DEVICE_POLICY_INPUT_METHODS`）。
  * **关键治理 API 与限制常量**：
    * 无障碍服务白名单：`setPermittedAccessibilityServices(ComponentName, List<String>)`、`getPermittedAccessibilityServices(ComponentName)`。
    * 输入法白名单：`setPermittedInputMethods(ComponentName, List<String>)`、`getPermittedInputMethods(ComponentName)`。
    * 未知来源与调试限制：`addUserRestriction(ComponentName, String)`、`addUserRestrictionGlobally(String)` 配合 `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES`、`UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY`、`UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES_INCLUDING_REGISTERED_APP_STORES` 及 `UserManager.DISALLOW_DEBUGGING_FEATURES`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非受管终端面临的高危权限诱导暴露面

* **行为序列与强迫交互**：
  1. 在默认未受管状态下，用户可启用任意第三方无障碍服务（`AccessibilityService`）与任意第三方输入法（IME），并可通过系统设置开启未知来源应用安装或开发者调试功能。
  2. 恶意应用通常借仿冒金融安全控件、系统更新或文档查看等话术，诱导用户依次完成未知来源侧载安装、开启无障碍权限或切换第三方输入法，从而接管界面交互与击键输入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本篇为 Android 官方权限治理 API 参考基线）。

#### 阶段 2：建立设备策略控制器（Device/Profile Owner）管控基线

* **行为序列与强迫交互**：
  1. 设备管理员应用通过 `ACTION_ADD_DEVICE_ADMIN` 或配置为 Device Owner / Profile Owner 获取设备策略管理权，并关联 `DeviceAdminReceiver`（`ComponentName`）下发系统级策略；非授权调用方将触发 `SecurityException`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：白名单锁定无障碍服务与输入法启用范围

* **行为序列与强迫交互**：
  1. 调用 `setPermittedAccessibilityServices(admin, packageNames)` 设定允许启用的无障碍服务包名列表（作用于当前用户及其所有配置文件）：传入空列表时仅允许内置系统无障碍服务，非系统且不在白名单内的无障碍服务将无法被用户启用（当前已启用的非系统服务必须包含在列表中，否则返回 `false`；传入 `null` 则解除限制）。系统内置无障碍服务始终可用且无法通过该方法禁用。
  2. 调用 `setPermittedInputMethods(admin, packageNames)` 限制可启用的输入法包名：传入空列表时仅允许系统输入法，阻止用户启用非白名单第三方 IME；组织所有设备的 Profile Owner 还可通过 `getParentProfileInstance(admin)` 对个人资料下发限制，且父配置文件仅允许传入 `null`（允许全部）或空列表（仅限系统输入法），以防管理员借列表探测个人空间已装包名（否则抛出 `IllegalArgumentException`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全局禁未知来源安装并叠加调试通道封堵

* **行为序列与强迫交互**：
  1. 针对未知来源安装，Android O 起已废弃旧设置 `Settings.Secure.INSTALL_NON_MARKET_APPS`（目标 API O+ 应用调用将抛出 `UnsupportedOperationException`），改由 `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES` 控制；自 Android Q 起可通过 `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY` 对全设备所有用户统一封禁未知来源安装。
  2. 为防止攻击者绕过常规安装包安装路径转而诱导开启 ADB 调试进行线缆侧载，需同步使用 `UserManager.DISALLOW_DEBUGGING_FEATURES` 限制用户启用调试功能（替代已逐步废弃的 `Settings.Global.ADB_ENABLED` 直接配置思路）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心管控接口签名（摘自 Android Developers 官方 API 参考）**：

```java
public boolean setPermittedAccessibilityServices (
    ComponentName admin,
    List<String> packageNames)

public boolean setPermittedInputMethods (
    ComponentName admin,
    List<String> packageNames)

public void addUserRestrictionGlobally (String key)
```

* **治理策略约束对照**：

| 治理维度 | API / 限制常量 | 语义与权限约束 |
| :--- | :--- | :--- |
| 无障碍白名单 | `setPermittedAccessibilityServices(admin, list)` | 空列表仅允许系统服务；`null` 解除限制；已启用的非系统服务未入表则返回 `false`；非 Device/Profile Owner 抛 `SecurityException` |
| 输入法白名单 | `setPermittedInputMethods(admin, list)` | 需 Device/Profile Owner 或 `MANAGE_DEVICE_POLICY_INPUT_METHODS` 权限；父资料仅接受 `null` 或空列表，否则抛 `IllegalArgumentException` |
| 未知来源阻断 | `UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES`<br>`UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY` | 替代已废弃的 `Settings.Secure.INSTALL_NON_MARKET_APPS`；Android Q+ 支持跨全用户全局禁止未知来源安装 |
| 调试功能封禁 | `UserManager.DISALLOW_DEBUGGING_FEATURES` | 限制用户开启系统调试特性，阻断经调试通道进行的旁路侧载 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DevicePolicyManager | API reference - Android Developers](https://developer.android.com/reference/android/app/admin/DevicePolicyManager)
