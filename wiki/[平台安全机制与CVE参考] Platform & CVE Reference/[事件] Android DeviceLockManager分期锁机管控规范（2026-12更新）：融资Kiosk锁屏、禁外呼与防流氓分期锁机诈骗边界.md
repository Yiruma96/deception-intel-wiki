# [事件] Android DeviceLockManager分期锁机管控规范（2026-12更新）：融资Kiosk锁屏、禁外呼与防流氓分期锁机诈骗边界

* **攻击类型**：高危权限诱导 · 系统级分期锁机服务（`DeviceLockManager` / Kiosk 管控）能力边界与恶意滥用风险
* **活跃时间与地区**：Android Developers 官方 API 文档持续维护至 2026 年 12 月 4 日更新版本 · 面向全球支持 `PackageManager#FEATURE_DEVICE_LOCK` 特性的 Android 设备 · 属系统级金融分期设备锁管控规范，原文未披露具体欺诈案件感染量或涉案金额
* **涉事软件与样本**：Android 系统服务类 `android.devicelock.DeviceLockManager`（通过 `Context.getSystemService(Context.DEVICE_LOCK_SERVICE)` 获取）；涉关键系统权限 `Manifest.permission.MANAGE_DEVICE_LOCK_STATE`、角色常量 `DEVICE_LOCK_ROLE_FINANCING`（`0`）、策略限制项 `UserManager.DISALLOW_DEBUGGING_FEATURES`、`UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES` 与 `UserManager.DISALLOW_OUTGOING_CALLS`；未关联特定在野恶意样本包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：设备后端核验与 Kiosk 管控配网（Provisioning）

* **行为序列与强迫交互**：
  1. 在标准分期融资设备场景中，设备与 Device Lock 后端通信核验后确认纳入管理计划（如 `DEVICE_LOCK_ROLE_FINANCING` 角色），随即进入系统配网配置（Provisioning）流程并下载安装专用 Kiosk 应用。
  2. 系统向 Kiosk 配置 Activity 传递 `EXTRA_DEVICE_LOCK_VERSION`（区分传统 Device Owner 方案版本 1 与新版架构），完成安装配置后 Kiosk 应用调用 `notifyKioskSetupFinished()` 通知底层控制器结束设置锁定并使配置状态由 `kiosk_provisioned` 迁移至 `provision_success`。
  3. 风险边界提示：若用户在非正规融资渠道或欺诈诱导下将个人设备纳入非受信任的 Kiosk / Device Owner 管控流程，设备将直接进入高权限受限托管状态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统自动施加防调试与未知来源安装限制

* **行为序列与强迫交互**：
  1. 一旦设备成功纳入 Device Lock 管控计划并处于“受限（restricted）”状态，系统不仅赋予 Kiosk 应用锁机与解锁能力，还会同步施加底层用户限制。
  2. 根据官方文档说明，系统默认禁用调试功能（`UserManager.DISALLOW_DEBUGGING_FEATURES`），并在后端配置启用时禁止从未知来源安装应用（`UserManager.DISALLOW_INSTALL_UNKNOWN_SOURCES`），从而封堵常规侧载与调试自救路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程锁机（`lockDevice`）与禁外呼限制生效

* **行为序列与强迫交互**：
  1. 在设备处于受限期间（如分期场景出现逾期未付款，或恶意管控方滥用管控权），持有 `MANAGE_DEVICE_LOCK_STATE` 权限的 Kiosk 应用调用 `lockDevice(Executor, OutcomeReceiver)` 锁定整台设备。
  2. 设备锁定时仅允许极为有限的交互（例如拨打紧急呼叫电话），其余常规操作均被锁死；若后端配置了相关策略，系统在锁机状态下还会触发 `UserManager.DISALLOW_OUTGOING_CALLS` 禁止常规外呼电话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：解除管控边界与恶意锁机风险对照

* **行为序列与强迫交互**：
  1. 在合规分期场景下，待款项结清或项目完成后，Kiosk 应用调用 `unlockDevice()` 解锁设备，并调用 `clearDeviceRestrictions(Executor, OutcomeReceiver)` 正式解除前述调试、安装及外呼限制，同时交还并永久放弃其锁机权限（此后再次调用 `lockDevice` 将抛出 `IllegalStateException`）。
  2. 若恶意或流氓管控方拒不调用 `clearDeviceRestrictions()` 解除限制，受害用户将因调试封锁与外呼受限而长期丧失设备控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **核心管控 API 与权限校验边界（源自官方文档）**：
  * 系统特性前置检测：需设备具备 `PackageManager#FEATURE_DEVICE_LOCK`，业务方法调用统一要求声明系统特权 `Manifest.permission.MANAGE_DEVICE_LOCK_STATE`（缺失权限将通过 `OutcomeReceiver.onError` 返回 `SecurityException`，Binder 通信超时为 10 秒并返回 `TimeoutException`）。
  * 核心接口方法列表：
    * `getKioskApps(Executor, OutcomeReceiver<Map<Integer, String>, Exception>)`：查询当前设备锁角色（目前支持 `DEVICE_LOCK_ROLE_FINANCING = 0`）及对应 Kiosk 应用包名。
    * `notifyKioskSetupFinished(Executor, OutcomeReceiver<Void, Exception>)`：结束 Kiosk 初始化锁定状态并流转配网状态。
    * `lockDevice(Executor, OutcomeReceiver<Void, Exception>)` / `unlockDevice(...)` / `isDeviceLocked(...)`：执行与查询设备锁屏状态。
    * `clearDeviceRestrictions(Executor, OutcomeReceiver<Void, Exception>)`：结清后清除 `DISALLOW_DEBUGGING_FEATURES`、`DISALLOW_INSTALL_UNKNOWN_SOURCES` 与 `DISALLOW_OUTGOING_CALLS` 限制并放弃锁机权。
* **管控常量定义**：
  * `EXTRA_DEVICE_LOCK_VERSION` = `"android.devicelock.extra.DEVICE_LOCK_VERSION"`
  * `DEVICE_LOCK_ROLE_FINANCING` = `0` (`0x00000000`)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DeviceLockManager | API reference - Android Developers](https://developer.android.com/reference/android/devicelock/DeviceLockManager)
