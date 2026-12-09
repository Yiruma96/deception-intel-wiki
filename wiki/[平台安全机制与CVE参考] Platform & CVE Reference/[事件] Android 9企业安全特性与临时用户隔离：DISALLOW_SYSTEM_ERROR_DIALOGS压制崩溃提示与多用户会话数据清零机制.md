# [事件] Android 9企业安全特性与临时用户隔离：DISALLOW_SYSTEM_ERROR_DIALOGS压制崩溃提示与多用户会话数据清零机制

* **攻击类型**：高危权限诱导与企业容器隔离 · `DISALLOW_SYSTEM_ERROR_DIALOGS` 系统错误/ANR 弹窗压制 / `LOCK_TASK_FEATURE_*` 细粒度锁定任务模式 / `MAKE_USER_EPHEMERAL` 临时用户会话隔离与退出清零 / 跨资料切换与硬件保护密钥
* **活跃时间与地区**：Android 9（API level 28）起引入 · 全球 Android Enterprise 共享专用设备（COSU）与工作资料部署场景 · 定量指标：API level 28 平台级变更；OTA 系统更新冻结窗口最长 **90 天**且两次冻结期之间强制 **60 天**缓冲期；安全日志记录缓冲区达 **90%** 容量时触发 `TAG_LOG_BUFFER_SIZE_CRITICAL` 告警事件，共定义 **25 项** `SecurityEvent` 事件标签（`TAG_*`）
* **涉事软件与样本**：涉事系统组件与管理接口包括 Device Policy Controller（DPC）、`DevicePolicyManager`、`DeviceAdminReceiver`、`UserManager`、`CrossProfileApps`、`SystemUpdatePolicy`、`AccountManager`、`PackageInstaller`、`SecurityEvent`、`DnsEvent`、`ConnectEvent`、`Android KeyChain`（TEE / SE 安全硬件）；关键权限、限制与标志包括 `DISALLOW_SYSTEM_ERROR_DIALOGS`、`MAKE_USER_EPHEMERAL`、`LOCK_TASK_FEATURE_NONE`、`LOCK_TASK_FEATURE_SYSTEM_INFO`、`LOCK_TASK_FEATURE_HOME`、`LOCK_TASK_FEATURE_NOTIFICATIONS`、`LOCK_TASK_FEATURE_KEYGUARD`、`LOCK_TASK_FEATURE_OVERVIEW`、`LOCK_TASK_FEATURE_GLOBAL_ACTIONS`、`DISALLOW_USER_SWITCH`、`DISALLOW_SHARE_INTO_MANAGED_PROFILE`、`DISALLOW_UNIFIED_PASSWORD`、`MANAGE_USERS`、`MODIFY_QUIET_MODE`、`WIPE_EUICC`；原文为 Android Enterprise 官方平台规范，无具体恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工作资料界面分离、跨资料切换与静默关闭（Work Profile UI & Quiet Mode）

* **行为序列与强迫交互**：
  1. Android 9（API level 28）在默认启动器中将个人应用与工作应用分置于独立的**个人标签页（Personal）与工作标签页（Work）**，并在工作标签页底部内置一键开启或关闭工作资料的开关（关闭后工作应用图标灰化且提示通知与应用已关闭）。
  2. 支持跨资料账号切换：应用可调用 `CrossProfileApps` 类的 `getTargetUserProfiles()`、`getProfileSwitchingIconDrawable()`、`getProfileSwitchingLabel()` 与 `startMainActivity()`，引导用户在个人资料与工作资料中的同一应用（如邮件客户端）间切换。
  3. 持有 `MANAGE_USERS` 或 `MODIFY_QUIET_MODE` 权限的默认启动器可通过 `UserManager.requestQuietModeEnabled()` 以编程方式开启或关闭工作资料，并监听 `ACTION_MANAGED_PROFILE_AVAILABLE` / `ACTION_MANAGED_PROFILE_UNAVAILABLE` 广播同步更新界面状态（若需用户确认凭据，变更不会立即生效）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本文档为 Android 9 Enterprise 官方安全与多用户隔离规范）。

![阶段 1 实景（报告原图）：Android 9 默认启动器的个人标签页（PERSONAL）、工作标签页（WORK）及工作资料开关开启与关闭对比界面](../assets/report_screenshots/p1_perm/developer-android-com-860a6e8c6a_66222e20.png)

#### 阶段 2：任意应用锁定屏幕与压制崩溃/ANR 错误弹窗（Lock Task Mode & `DISALLOW_SYSTEM_ERROR_DIALOGS`）

* **行为序列与强迫交互**：
  1. 设备所有者和次要用户的资料所有者可通过 `DevicePolicyManager.setLockTaskPackages()` 将指定应用列入许可名单，并调用 `ActivityOptions.setLockTaskEnabled()` 将**任意应用**锁定在设备屏幕上（不再要求应用开发者预先显式适配锁定任务模式）。
  2. 进入锁定任务模式后，DPC 可调用 `DevicePolicyManager.setLockTaskFeatures()` 精确裁剪系统界面可用能力，包括 `LOCK_TASK_FEATURE_NONE`（全部屏蔽）、`LOCK_TASK_FEATURE_SYSTEM_INFO`、`LOCK_TASK_FEATURE_HOME`、`LOCK_TASK_FEATURE_NOTIFICATIONS`（须结合 HOME）、`LOCK_TASK_FEATURE_KEYGUARD`、`LOCK_TASK_FEATURE_OVERVIEW`（须结合 HOME）及 `LOCK_TASK_FEATURE_GLOBAL_ACTIONS`；且以沉浸式全屏运行的应用在锁定任务模式下**不再向用户弹出如何退出沉浸模式的提醒气泡**。
  3. **压制系统错误对话框**：针对零售演示或公共信息亭等场景，DPC 可向 `UserManager` 添加 `DISALLOW_SYSTEM_ERROR_DIALOGS` 限制，禁止系统针对应用崩溃或无响应（ANR）弹出错误对话框——设备所有者施加该限制时屏蔽全设备所有错误对话框；资料所有者施加时仅阻止主/次用户显示的错误对话框（不影响工作资料）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：专用设备临时用户会话隔离与退出清零（Ephemeral Users）

* **行为序列与强迫交互**：
  1. 面向图书馆公共终端、酒店签到机、轮班员工共用设备等共享专用设备（COSU），设备所有者在调用 `DevicePolicyManager.createAndManageUser()` 时设置 `MAKE_USER_EPHEMERAL` 标志创建短期**临时用户（ephemeral user）**，并可调用 `startUserInBackground()` 在后台预启动。
  2. 管理员可通过 `setStartUserSessionMessage()` 与 `setEndUserSessionMessage()` 配置会话起止提示信息，通过 `setLogoutEnabled()` 允许次要用户注销退出，并通过 `DISALLOW_USER_SWITCH` 禁止用户随意切换其他账户；针对固定轮班组还可利用 `setKeepUninstalledPackages()` 与 `installExistingPackage()` 缓存 APK 加速配置。
  3. 当临时用户通过 `DevicePolicyManager.logoutUser()` 退出或被 `stopUser()` 停止后，系统自动销毁该次要用户及其关联应用和全部会话数据（`DeviceAdminReceiver` 依次接收 `onUserStarted()`、`onUserSwitched()`、`onUserStopped()` 与 `onUserRemoved()` 回调）；对于非临时用户场景，设备/资料所有者亦可显式调用 `clearApplicationUserData()` 清除特定包用户数据并调用 `removeAccount()` 移除账号。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：跨资料共享封锁、硬件密钥隔离、DPC 迁移与安全日志审计（Enterprise Hardening & Auditing）

* **行为序列与强迫交互**：
  1. **数据共享与调试隔离**：资料所有者可添加 `DISALLOW_SHARE_INTO_MANAGED_PROFILE` 限制，禁止个人空间应用向工作资料分享数据/文件，并禁止工作应用从个人空间选择图片或文件（仅允许通过 `addCrossProfileIntentFilter()` 显式放行的跨资料 Intent）；同时 Android 调试桥（`adb`）被禁止访问工作资料中的目录和文件；资料所有者还可通过 `DISALLOW_UNIFIED_PASSWORD` 强制要求工作资料设置独立锁屏验证，并精细控制面部/虹膜/生物识别解锁（`KEYGUARD_DISABLE_FACE`、`KEYGUARD_DISABLE_IRIS`、`KEYGUARD_DISABLE_BIOMETRICS`）。
  2. **系统设置与网络/更新锁定**：DPC 新增 `DISALLOW_AIRPLANE_MODE`、`DISALLOW_AMBIENT_DISPLAY`、`DISALLOW_CONFIG_BRIGHTNESS`、`DISALLOW_CONFIG_DATE_TIME`、`DISALLOW_CONFIG_LOCATION`、`DISALLOW_CONFIG_SCREEN_TIMEOUT`、`DISALLOW_PRINTING` 等系统设置限制，支持覆盖 APN（`addOverrideApn()` 等）、强制设置时间时区（`setTime()`/`setTimeZone()`）、按包禁用按流量计费网络（`setMeteredDataDisabledPackages()`），并通过 `SystemUpdatePolicy.setFreezePeriods()` 最长冻结 OTA 更新 90 天（间隔强制 60 天缓冲期）。
  3. **硬件保护密钥与不可选择证书**：DPC 可在 TEE / SE 安全硬件中调用 `DevicePolicyManager.generateKeyPair()` 生成永不离端私钥并附加硬件 ID 认证（`ID_TYPE_BASE_INFO`、`ID_TYPE_SERIAL`、`ID_TYPE_IMEI`、`ID_TYPE_MEID`）；为防止设备用户在非企业任务中滥用企业密钥，可在 `setKeyPairCertificate()` 中将 `isUserSelectable` 设为 `false`（或在 `installKeyPair()` 中省略 `INSTALLKEY_SET_USER_SELECTABLE`），使证书不出现在选择器面板中而仅由 `onChoosePrivateKeyAlias()` 自动选定。
  4. **DPC 所有权迁移与安全审计**：支持源 DPC 在校验签名后通过 `transferOwnership()` 将管理权移交至声明 `<support-transfer-ownership />` 的目标 DPC（完全托管设备需先迁移关联工作资料再迁移设备所有者）；安全日志与网络活动日志为每条 `SecurityEvent`、`DnsEvent`、`ConnectEvent` 分配单调递增数字 ID 便于检测日志缺口，并按 `LEVEL_INFO` / `LEVEL_WARNING` / `LEVEL_ERROR` 分级记录根证书安装/移除、密钥损坏、密码尝试上限变更、用户限制增减及擦除失败等 25 类安全事件；擦除数据时支持 `wipeData(int, CharSequence)` 展示自定义说明并支持 `WIPE_EUICC` 清除嵌入式 eSIM 订阅数据；此外，弃用旧版设备管理员策略（`USES_POLICY_DISABLE_CAMERA`、`USES_POLICY_DISABLE_KEYGUARD_FEATURES`、`USES_POLICY_EXPIRE_PASSWORD`、`USES_POLICY_LIMIT_PASSWORD`），自 Android 10 起调用将抛出 `SecurityException`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DPC 迁移声明配置（源自官方 `<device-admin>` XML 示例）**：
```xml
<device-admin
    xmlns:android="http://schemas.android.com/apk/res/android">
    <support-transfer-ownership />
    <uses-policies>
        <limit-password />
        <watch-login />
        <reset-password />
    </uses-policies>
</device-admin>
```
* **Android 9 安全日志事件标签清单（`SecurityEvent.getTag()`）**：
  * 凭据与密钥：`TAG_CERT_AUTHORITY_INSTALLED`、`TAG_CERT_AUTHORITY_REMOVED`、`TAG_CERT_VALIDATION_FAILURE`、`TAG_CRYPTO_SELF_TEST_COMPLETED`、`TAG_KEY_DESTRUCTION`、`TAG_KEY_GENERATED`、`TAG_KEY_IMPORT`、`TAG_KEY_INTEGRITY_VIOLATION`
  * 策略与锁屏：`TAG_KEYGUARD_DISABLED_FEATURES_SET`、`TAG_MAX_PASSWORD_ATTEMPTS_SET`、`TAG_MAX_SCREEN_LOCK_TIMEOUT_SET`、`TAG_PASSWORD_COMPLEXITY_SET`、`TAG_PASSWORD_EXPIRATION_SET`、`TAG_PASSWORD_HISTORY_LENGTH_SET`、`TAG_REMOTE_LOCK`、`TAG_USER_RESTRICTION_ADDED`、`TAG_USER_RESTRICTION_REMOVED`、`TAG_WIPE_FAILURE`
  * 系统与审计生命周期：`TAG_LOGGING_STARTED`、`TAG_LOGGING_STOPPED`、`TAG_LOG_BUFFER_SIZE_CRITICAL`（缓冲区达 90%）、`TAG_MEDIA_MOUNT`、`TAG_MEDIA_UNMOUNT`、`TAG_OS_SHUTDOWN`、`TAG_OS_STARTUP`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 9 为企业应用提供的功能 | Android Enterprise](https://developer.android.com/work/versions/android-9.0?hl=zh-cn)
