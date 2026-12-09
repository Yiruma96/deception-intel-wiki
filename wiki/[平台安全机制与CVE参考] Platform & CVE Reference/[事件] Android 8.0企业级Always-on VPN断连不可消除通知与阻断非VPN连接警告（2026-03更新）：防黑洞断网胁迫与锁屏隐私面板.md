# [事件] Android 8.0企业级Always-on VPN断连不可消除通知与阻断非VPN连接警告（2026-03更新）：防黑洞断网胁迫与锁屏隐私面板

* **攻击类型**：高危权限诱导与系统防御基线 · 企业级 Always-on VPN 断连可视通知 / 阻断非 VPN 连接断网警告 / 锁定态工作资料最近任务纯色遮蔽 / 设备管理员密码与特权委托收紧
* **活跃时间与地区**：Android 8.0（API level 26）起引入，文档于 2026-03 更新 · 全球 Android Enterprise 托管与工作资料设备 · 定量指标：API level 26 平台级变更；涵盖 6 项 `DevicePolicyManager` 权限委托作用域（`DELEGATION_*`）及对应 12 个受托方法
* **涉事软件与样本**：涉事系统组件与管理接口包括 Android 系统设置（Settings）、`VpnService`、Device Policy Controller（DPC）、`DevicePolicyManager`、`DeviceAdminService`、`DeviceAdminReceiver`、`NotificationListenerService`、`UserManager`、`SystemUpdatePolicy`、`WifiConfiguration`、`JobScheduler`；关键权限/限制与标志包括 `DISALLOW_ADD_MANAGED_PROFILE`、`DISALLOW_REMOVE_MANAGED_PROFILE`、`DISALLOW_BLUETOOTH`、`DISALLOW_BLUETOOTH_SHARING`、`DISALLOW_REMOVE_USER`、`DISALLOW_FACTORY_RESET`、`ENSURE_VERIFY_APPS`、`FLAG_EVICT_CREDENTIAL_ENCRYPTION_KEY`、`EXTRA_PROVISIONING_SKIP_USER_CONSENT`；原文为 Android Enterprise 官方平台规范，无具体恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备预配与工作资料特权创建（Provisioning & Managed Profile Setup）

* **行为序列与强迫交互**：
  1. 在 Android 8.0（API level 26）中，全托管设备（fully managed devices）支持同时部署工作资料（work profiles）；现有设备所有者（device owner）或独立 DPC 可通过传入 `EXTRA_PROVISIONING_SKIP_USER_CONSENT` 在无需用户交互的情况下创建托管工作资料。
  2. DPC 可在设备预配流程中向用户展示自定义样式免责声明，使用 `EXTRA_PROVISIONING_DISCLAIMERS`、`EXTRA_PROVISIONING_DISCLAIMER_HEADER` 与 `EXTRA_PROVISIONING_DISCLAIMER_CONTENT`，相关条款将呈现在可折叠的「Terms」列表中。
  3. 针对全托管设备，系统默认启用 `DISALLOW_ADD_MANAGED_PROFILE` 阻止其他 DPC 擅自创建托管资料，并支持 `DISALLOW_REMOVE_MANAGED_PROFILE` 阻止用户自行移除现有工作资料；设备所有者可通过 `setAffiliationIds()` 绑定同一组织的关联次要用户与资料，从而开放安全日志（`setSecurityLoggingEnabled()`）、网络活动日志（`setNetworkLoggingEnabled()`，记录企业设备发起的 DNS 查询与 TCP 连接）、错误报告（`requestBugreport()`）以及关联用户的锁屏任务模式（`setLockTaskPackages()`）。
  4. 设备所有者和资料所有者还可通过 `DevicePolicyManager.setDelegatedScopes()` 将特定特权 API 委托给其他应用（且 Android 8.0 支持将同一作用域同时授予多个包）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本文档为 Android 8.0 企业级官方平台特性与交互安全规范）。

#### 阶段 2：Always-on VPN 启用阻断非 VPN 连接警告与断连不可消除通知（Always-on VPN Safeguards）

* **行为序列与强迫交互**：
  1. Android 8.0 对 Always-on VPN 的界面交互作出两项关键防呆与防断网黑洞保护：当设备用户开启「阻断任何不使用 VPN 的连接（block any network connections that don't use the VPN）」选项时，**系统设置（Settings）应用会弹出明确警告**，告知用户在 VPN 成功连接之前设备将无法访问互联网，并强制提示用户选择「继续（continue）」或「取消（cancel）」。
  2. 当 Always-on VPN 连接断开或无法建立连通时，Android 系统强制向用户展示一条**不可滑动消除的常驻通知（non-dismissible notification）**；用户点击该通知即可直达 VPN 配置设置界面查看或关闭异常 VPN；该通知仅在 VPN 重新连接或用户主动关闭 Always-on VPN 选项后才会消失。
  3. 在服务生命周期层面，VPN 应用的 `VpnService` 在由系统直接拉起后必须主动调用 `startForeground()` 转入前台；若 VPN 应用未将自身转为前台服务，Android 8.0 系统会直接将其终止关闭（shut down）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（原文所载为系统设置向用户发出的断网风险提示与常驻通知机制，非施害方诱骗话术）。

#### 阶段 3：锁定态工作资料通知隐藏与最近任务纯色遮蔽（Locked Work Profile UI Isolation）

* **行为序列与强迫交互**：
  1. 为隔离已锁定工作资料中的敏感画面与消息数据，Android 8.0 修改了通知栏与多任务界面的呈现方式：当工作资料处于锁定状态时，工作资料内应用的通知在通知抽屉（notification drawer）中将**隐藏其具体通知内容**（此前版本会直接展示锁定工作资料应用的通知内容）。
  2. 在系统**最近任务（Recents）屏幕**中，来自锁定工作资料的运行中应用或任务不再展示内容缩略图预览，而是统一渲染为**纯色配色空白面板（plain, color-keyed panel）**，面板上仅包含应用图标与名称，防止肩窥或普通屏幕截取获取后台画面。
  3. 资料所有者可调用 `setPermittedCrossProfileNotificationListeners()` 限定允许通过 `NotificationListenerService` 跨资料监听工作资料通知的主用户包名白名单（默认 `null` 为允许所有包；传入空 `Set` 则仅限系统包），用户亦可在 `Settings > Apps & notifications > Special app access > Notification access` 中核查被限制访问工作通知的应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：认证权限收紧、全局校验强制化与受限功能说明弹窗（Auth, Integrity & Admin Support Dialogs）

* **行为序列与强迫交互**：
  1. 在密码与认证控制方面，目标为 Android 8.0 的设备所有者或资料所有者 DPC 若继续调用旧版 `resetPassword()`，系统将直接抛出 `SecurityException`（仅目标 API 25 及以下或仅持普通设备管理员权限的 DPC 暂不受影响），必须改用基于令牌的 `resetPasswordWithToken()`；在支持基于文件加密（file-based encryption）的设备上，若设备重启后尚未首次解锁，调用 `isActivePasswordSufficient()` 会抛出异常；此外，DPC 可通过 `setRequiredStrongAuthTimeout()` 设定指纹等次级认证的有效超时，超时后强制要求输入密码/PIN/图案等强认证，并可在调用 `lockNow(FLAG_EVICT_CREDENTIAL_ENCRYPTION_KEY)` 或用户关闭工作资料时驱逐主加密密钥。
  2. 在设备完整性与强制管控方面，`ENSURE_VERIFY_APPS` 升级为全局用户限制——只要任一用户（例如工作资料所有者）开启该限制，应用安全验证就会强制覆盖全设备所有用户（含个人资料）；`SystemUpdatePolicy` 的推迟（postpone）策略不再允许推迟安全补丁；设备所有者即便在启用 `DISALLOW_REMOVE_USER` 或 `DISALLOW_FACTORY_RESET` 的情况下，仍可分别调用 `removeUser()` 移除次要用户/资料或调用 `wipeData()` 触发恢复出厂设置；新配置或升级至 8.0 的工作资料默认启用 `DISALLOW_BLUETOOTH_SHARING` 禁止通过蓝牙外发文件（设备所有者设定的全局禁止蓝牙则使用 `DISALLOW_BLUETOOTH`）。
  3. 当用户尝试操作被管理员禁用的功能（如禁用摄像头、禁用截屏及各类 `UserManager` 限制）时，任何应用均可调用 `createAdminSupportIntent()` 并传入 `startActivity(Intent)`，弹出经定制与本地化的管理员限制说明弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Android 8.0 企业级权限委托作用域与对应 `DevicePolicyManager` 方法清单（源自官方规范）**：
  * `DELEGATION_CERT_INSTALL`：`installKeyPair()`、`removeKeyPair()`、`installCaCert()`、`uninstallCaCert()`
  * `DELEGATION_APP_RESTRICTIONS`：`getApplicationRestrictionsManagingPackage()`、`setApplicationRestrictionsManagingPackage()`（替代已废弃的 `setCertInstallerPackage()` 与 `setApplicationRestrictionsManagingPackage()` 旧接口）
  * `DELEGATION_BLOCK_UNINSTALL`：`setUninstallBlocked()`
  * `DELEGATION_PERMISSION_GRANT`：`getPermissionPolicy()`、`setPermissionPolicy()`、`getPermissionGrantState()`
  * `DELEGATION_PACKAGE_ACCESS`：`isApplicationHidden()`、`setApplicationHidden()`、`isPackageSuspended()`、`setPackagesSuspended()`
  * `DELEGATION_ENABLE_SYSTEM_APP`：`enableSystemApp()`
* **关键生命周期与密码回调 API 变更**：
  * Always-on VPN 强制前台保活：`VpnService.startForeground()`
  * 后台保活与代理管控：DPC 可继承 `DeviceAdminService`（系统尝试在用户运行时保活，周期任务推荐 `JobScheduler`）；通过 `WifiConfiguration.setHttpProxy()` 配置 PAC 或手动代理；通过 `DevicePolicyManager.setBackupServiceEnabled()` 控制 Android Backup Service；通过 `getPendingSystemUpdate()` 查询待安装系统更新。
  * `DeviceAdminReceiver` 密码回调新增 `UserHandle` 参数以区分个人与工作资料：`onPasswordChanged(Context, Intent, UserHandle)`、`onPasswordExpiring(Context, Intent, UserHandle)`、`onPasswordFailed(Context, Intent, UserHandle)`、`onPasswordSucceeded(Context, Intent, UserHandle)`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's new in Android 8.0 | Android Enterprise](https://developer.android.com/work/versions/android-8.0)
