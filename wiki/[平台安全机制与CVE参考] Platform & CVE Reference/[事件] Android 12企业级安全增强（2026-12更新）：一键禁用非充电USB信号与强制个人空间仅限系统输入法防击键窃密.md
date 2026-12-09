# [事件] Android 12企业级安全增强（2026-12更新）：一键禁用非充电USB信号与强制个人空间仅限系统输入法防击键窃密

* **攻击类型**：企业端侧高危交互与外设通道防御机制（针对物理 USB 线缆数据窃密/诱导开启调试与个人空间诱导切换第三方恶意输入法窃取击键凭据等风险，提供操作系统级硬性封堵与透明化授权约束）
* **活跃时间与地区**：全球范围（Android 12 / API 级别 31 起正式引入，Android Enterprise 官方文档最后更新于 `2026-12-04` UTC）。影响与适用范围：覆盖个人持有并启用工作资料的设备（BYOD）、完全托管设备（Fully Managed Device）、归公司所有的工作资料设备（COPE）以及支持证书管理的非受管设备。
* **涉事软件与样本**：
  * **核心企业管控 API（`DevicePolicyManager` / `WifiManager`）**：
    * 非充电 USB 信号停用：`setUsbDataSignalingEnabled(boolean)`、`canUsbDataSignalingBeDisabled()`、`isUsbDataSignalingEnabled()`（面向公司自有设备）。
    * 个人空间输入法限制：`setPermittedInputMethods(ComponentName, List<String>)`（面向具有工作资料的公司自有设备，限制个人资料仅允许使用系统输入法）。
    * 安全与网络日志委托审计：`setDelegatedScopes()` 搭配 `DELEGATION_SECURITY_LOGGING`、`setSecurityLoggingEnabled()`、`isSecurityLoggingEnabled()`、`retrieveSecurityLogs()`；工作资料网络日志 `setNetworkLoggingEnabled()`、`retrieveNetworkLogs()`、`DELEGATION_NETWORK_LOGGING`（不监控个人资料流量）。
    * 隐私与标识隔离：`setOrganizationId(String)`（替代硬件标识符 IMEI、MEID、序列号访问权）、`setRequiredPasswordComplexity(int)`（高/中/低/无预定义复杂存储分区）、`WifiManager.getCallerConfiguredNetworks()`（无需位置权限替代 `getConfiguredNetworks()`）、`grantKeyPairToWifiAuth(String)`、`WifiEnterpriseConfig.getClientKeyPairAlias()`、`isActivePasswordSufficientForDeviceRequirement()`、`hasKeyPair(String)`。
  * **自动共享个人/工作数据的预加载应用豁免清单（IT 管理员无法撤销）**：
    * Android 11+：预装辅助应用或预装默认 IME（取决于设备 OEM）、Google 应用（若已预加载）、Gboard 应用（若已预加载且为开箱默认 IME）。
    * Android 12+ 新增：Android Auto 应用（若已预加载）。
  * **弃用高危/静默管控接口**：`setPasswordQuality()` / `getPasswordQuality()`、`setOrganizationColor()` / `getOrganizationColor()`、`android.app.action.PROVISION_MANAGED_DEVICE`（改用 `ACTION_GET_PROVISIONING_MODE` 与 `ACTION_ADMIN_POLICY_COMPLIANCE`）、`setPermissionPolicy()` 与 `setPermissionGrantState()`（针对工作资料传感器相关权限）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：企业移动终端面临的外设接入与第三方输入法诱骗暴露面

* **行为序列与强迫交互**：
  1. 在同时承载企业工作资料与个人日常应用的 Android 设备上，攻击面主要集中在两类高危交互入口：其一是线下恶意 USB 线缆/充电桩的数据通信窃密及诱导用户开启 USB 调试（Juice Jacking 与线缆侧载灌装）；其二是在未受限的个人空间中，用户安装并被诱导切换至第三方输入法（IME），导致跨应用输入口令与敏感文本时面临击键窃密风险。
  2. 此外，旧版设备策略允许管理员借硬件标识符（IMEI、MEID、序列号）追踪设备，或通过 `setPermissionPolicy()` / `setPermissionGrantState()` 静默预授传感器权限，存在过度采集与用户感知缺失问题。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统策略下发阻断非充电 USB 通信与锁定仅限系统输入法

* **行为序列与强迫交互**：
  1. 在公司自有设备（含完全托管设备与归公司所有的工作资料设备 `isOrganizationOwnedDeviceWithManagedProfile()`）上，IT 管理员通过设备政策控制器（DPC）先调用 `canUsbDataSignalingBeDisabled()` 探测硬件支持能力，随后调用 `setUsbDataSignalingEnabled(false)` 彻底停用除充电外的所有 USB 数据信号通信（并可通过 `isUsbDataSignalingEnabled()` 校验状态），从系统与硬件交互层阻断经 USB 线缆的数据读写与调试诱导通道。
  2. 在具有工作资料的公司自有设备上，管理员调用 `setPermittedInputMethods(admin, permittedList)` 强制限制个人资料中可使用的输入法，将其锁定为仅允许系统输入法，直接切断第三方恶意 IME 在个人空间接管键盘输入的路径。
  3. 在具有工作资料的个人设备上，系统移除对 IMEI、MEID 和序列号等硬件标识符的访问权，改以 `setOrganizationId()` 提供恢复出厂设置后仍稳定的注册特定 ID，并借 `setRequiredPasswordComplexity()` 结合设备密码与工作资料安全验证，降低用户频繁输入独立复杂密码的抵触。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：传感器权限明示授权与安全日志委托审计

* **行为序列与强迫交互**：
  1. Android 12 废弃面向工作资料设备目标 API 31+ 应用的传感器权限静默预授方法 `setPermissionPolicy()` 与 `setPermissionGrantState()`（从 Android 11 升级的已有授予保留，但禁止新增静默授予，仅保留拒绝权限能力）。
  2. 在完全托管设备上，若管理员在配置期间选择管理传感器权限，设置向导将向用户展示明确消息；若选择退出管理，首次打开应用时由系统在应用内弹窗提示用户自主允许或拒绝。在工作资料中，用户可对每个应用独立允许或拒绝「位置信息」「摄像头」「麦克风」「身体传感器」「身体活动」权限（除非被 IT 管理员拒绝）。
  3. 管理员可通过 `setDelegatedScopes()` 传入 `DELEGATION_SECURITY_LOGGING` 或 `DELEGATION_NETWORK_LOGGING`，将安全日志与工作资料网络日志检索权限委托给专用安全应用，以程序化解析方式审计异常与危险行为（网络日志严格隔离，无法监控个人资料流量）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：关联应用自动授予的残留边界与非受管证书隔离

* **行为序列与强迫交互**：
  1. 在非受管设备上，用户可向特定证书管理应用授予管理凭据（不含 CA 证书）的权限，利用设备端密钥生成功能并限定允许认证的应用与 URI 列表，同时通过 `WifiManager.getCallerConfiguredNetworks()` 替代需位置权限的 `getConfiguredNetworks()`。
  2. 需注意的系统特例是：预加载的辅助应用、默认 IME（如作为开箱默认 IME 的预装 Gboard）、Google 应用以及 Android 12+ 新增预装 Android Auto 应用，会被系统自动授予共享个人数据与工作数据的配置，且官方文档明确提示 **IT 管理员无法撤消这些自动授予的配置**，构成了企业数据边界审计中必须核查的预设信任面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键企业管控 API 与策略配置清单**：

| 防御/治理维度 | 关键 API / Intent / 常量 | 适用设备与安全约束 |
| :--- | :--- | :--- |
| USB 数据信号停用 | `DevicePolicyManager.setUsbDataSignalingEnabled(boolean)`<br>`canUsbDataSignalingBeDisabled()` / `isUsbDataSignalingEnabled()` | 公司自有设备（完全托管 & COPE）；停用除充电外全部 USB 数据信号 |
| 个人空间输入法锁定 | `DevicePolicyManager.setPermittedInputMethods(ComponentName, List<String>)` | 具有工作资料的公司自有设备；限制个人资料仅限系统输入法 |
| 安全日志审计委托 | `setDelegatedScopes(..., DELEGATION_SECURITY_LOGGING)`<br>`setSecurityLoggingEnabled()` / `retrieveSecurityLogs()` | 公司自有设备；将安全日志检索权委托给安全审计应用 |
| 工作资料网络日志 | `setNetworkLoggingEnabled()` / `retrieveNetworkLogs()`<br>`DELEGATION_NETWORK_LOGGING` | 仅记录工作资料网络流量，严禁监控个人资料流量 |
| Wi-Fi 无定位查询 | `WifiManager.getCallerConfiguredNetworks()` | 无需位置信息权限即可获取工作网络配置（替代 `getConfiguredNetworks()`） |
| 配置引导 Intent 迁移 | `ACTION_GET_PROVISIONING_MODE`、`ACTION_ADMIN_POLICY_COMPLIANCE` | 替代已废止的 `android.app.action.PROVISION_MANAGED_DEVICE` |
| 传感器静默授权废止 | 废止 `setPermissionPolicy()`、`setPermissionGrantState()` | 以 Android 12+ 为目标的工作资料应用不得再靠管理员静默授传感器权限 |

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 12 中的企业功能新变化 | Android Enterprise](https://developer.android.com/work/versions/android-12?hl=zh-cn)
