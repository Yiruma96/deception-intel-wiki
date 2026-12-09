# [事件] Android Enterprise官方Always-on VPN与防卸载策略（DISALLOW_CONFIG_VPN与setUninstallBlocked）：企业常驻隧道无弹窗机制与恶意DPC锁机对照

* **攻击类型**：高危设备管理与 VPN 持久化控制 · 诱导激活恶意设备策略控制器（DPC / MDM）后静默部署免弹窗 Always-on VPN 并叠加 `DISALLOW_CONFIG_VPN` 与 `setUninstallBlocked` 实现全机流量劫持与不可卸载锁机
* **活跃时间与地区**：2026-10（Android Enterprise 官方《Networking and telephony》指南更新于 2026-10-23）· 全球 · 涉及企业托管设备（Company-owned device / Device Owner 模式）及个人设备工作资料（Profile Owner 模式）全版本管控机制对照（原文为官方技术规范与灰黑产恶意 DPC 锁机对抗模式对照档案，未披露特定单一事件发案统计）
* **涉事软件与样本**：官方测试参照实现为 **TestDPC**（`AlwaysOnVpnFragment.java`）；示例包名与组件包括 `com.example.vpnservice`、`myDeviceAdminReceiver`；核心系统 API 与限制策略包括 `android.net.VpnService`（`VpnService.SERVICE_INTERFACE`、`BIND_VPN_SERVICE`）、`DevicePolicyManager.setAlwaysOnVpnPackage()`、`DevicePolicyManager.getAlwaysOnVpnPackage()`、`DevicePolicyManager.setApplicationRestrictions()`、`DevicePolicyManager.setUninstallBlocked()`、`UserManager.DISALLOW_CONFIG_VPN`、`UserManager.DISALLOW_DEBUGGING_FEATURES`；灰黑产滥用载体为伪装分期购机/入职托管/远程监管的恶意 MDM/DPC 控制端与自建中继 VPN 服务端（原文未披露具体恶意样本哈希或真实涉诈域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借金融/入职/托管名义诱导设备进入 DPC 托管

* **行为序列与强迫交互**：
  1. 在灰黑产“贷款租机锁机”“假兼职企业入网”或“远程监管木马”场景中，攻击者物色需要办理手机分期、求职兼职或寻求账户托管服务的受害者。
  2. 攻击者要求受害者使用个人消费设备扫描二维码进入企业设备托管配置流程（Device Owner / Profile Owner），或下载安装指定的“企业管理/风控插件”APK 并激活设备策略控制器（DPC）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以办理低息分期、分期购机激活、高薪远程测试入职（入职测试需扫码加入企业安全管理）或安全账户托管为借口，诱导受害者安装恶意 DPC 应用或扫码加入企业托管配置。

#### 阶段 2：免弹窗静默部署 Always-on VPN 与锁定模式（Lockdown）

* **行为序列与强迫交互**：
  1. 依据 Android Enterprise 官方《Networking and telephony》机制，一旦 DPC 在企业托管设备（Company-owned device，即 Device Owner 模式）或工作资料（Profile Owner 模式）下取得管理权，即可为声明 `VpnService`（受 `BIND_VPN_SERVICE` 保护）的指定包名调用 `DevicePolicyManager.setAlwaysOnVpnPackage()`。
  2. 系统框架层会在**无需向用户弹出任何 VPN 同意确认对话框（consent dialog）**的情况下自动授予 VPN 连接权限；同时可借助 `setApplicationRestrictions()` 向 VPN 应用下发受管配置（目标中继地址、身份凭据、证书及 Denylist 排除列表）。
  3. 当参数 `lockdownEnabled` 设为 `true` 时，系统路由自动强制所有未豁免应用流量经由该 VPN 隧道出网，一旦 VPN 断开则直接阻断流量防止泄露至公网；且无论应用更新、Wi-Fi/蜂窝网络切换还是设备重启，系统框架均自动无感重连 VPN，实现全机（或全工作资料）流量的长期静默劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（企业托管设备上 Always-on VPN 连接对用户透明，不触发系统 VPN 授权确认弹窗）。

#### 阶段 3：叠加系统策略封死 VPN 开关、ADB 调试与卸载退路

* **行为序列与强迫交互**：
  1. 恶意 DPC 部署常驻 VPN 隧道后，随即调用 `DevicePolicyManager` 下发多项高危用户限制与策略锁：
     * 下发 **`DISALLOW_CONFIG_VPN`**（设为 `true`）：导致系统设置中的 VPN 配置与开关完全置灰锁定，受害者无法手动关闭或切换 VPN。
     * 下发 **`DISALLOW_DEBUGGING_FEATURES`**：封锁 USB 调试与 `adb` 命令行能力，阻断受害者或技术人员通过 `adb` 绕过 Always-on VPN 或卸载恶意组件。
     * 调用 **`DevicePolicyManager.setUninstallBlocked()`**：直接禁止卸载指定 VPN 应用及控制组件，使常规卸载入口失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：长期垄断网络入口与勒索/金融流量收割

* **行为序列与强迫交互**：
  1. 恶意 DPC 借“不可关闭、不可卸载、不可调试”的组合策略彻底锁死终端控制权与网络出口，攻击者借由中继 VPN 长期监听并劫持受害者明文/可降级金融流量或拦截验证通信。
  2. 在“贷款租机锁机”等场景中，攻击者进一步以无法退出托管与网络阻断作为筹码，向受害者实施高额赎金勒索解锁或持续控制受害设备资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Always-on VPN 免弹窗强制绑定与锁定配置（源自 Android Enterprise 官方 `TestDPC` / `AlwaysOnVpnFragment.java` 规范实现）**：
  * 首先在目标 VPN 应用的 `AndroidManifest.xml` 中声明实现 `VpnService`、匹配 `VpnService.SERVICE_INTERFACE` Intent Filter 并受 `BIND_VPN_SERVICE` 权限保护（由系统直接拉起而非自行监听开机广播）。
  * DPC 随后通过 `setApplicationRestrictions()` 写入服务器地址、认证凭据及 `DENYLIST` 排除包名，再调用 `setAlwaysOnVpnPackage(admin, vpnPackageName, true)` 开启全时锁定模式（`lockdownEnabled = true`）：
  ```kotlin
  // Set VPN's managed configurations
  val config = Bundle().apply {
      putString(Extras.VpnApp.ADDRESS, "192.0.2.0")
      putString(Extras.VpnApp.IDENTITY, "vpn.account1")
      putString(Extras.VpnApp.CERTIFICATE, "keystore://auth_certificate")
      putStringArray(Extras.VpnApp.DENYLIST, arrayOf("com.android.packageinstaller"))
  }

  val dpm = getSystemService(Context.DEVICE_POLICY_SERVICE) as DevicePolicyManager
  val admin = myDeviceAdminReceiver.getComponentName(this)
  val vpnPackageName = "com.example.vpnservice"

  // Associate managed configurations with DeviceAdminReceiver
  dpm.setApplicationRestrictions(admin, vpnPackageName, config)

  // Enable always-on VPN connection through VPN package
  try {
      val lockdownEnabled = true
      dpm.setAlwaysOnVpnPackage(admin, vpnPackageName, lockdownEnabled)
  } catch (ex: Exception) {
      throw PolicyException()
  }
  ```
  ```java
  // Set VPN's managed configurations
  final Bundle config = new Bundle();
  config.putString(Extras.VpnApp.ADDRESS, "192.0.2.0");
  config.putString(Extras.VpnApp.IDENTITY, "vpn.account1");
  config.putString(Extras.VpnApp.CERTIFICATE, "keystore://auth_certificate");
  config.putStringArray(Extras.VpnApp.DENYLIST, new String[]{"com.android.packageinstaller"});

  DevicePolicyManager dpm = (DevicePolicyManager) getSystemService(Context.DEVICE_POLICY_SERVICE);
  ComponentName admin = myDeviceAdminReceiver.getComponentName(this);
  final String vpnPackageName = "com.example.vpnservice";

  // Associate managed configurations with DeviceAdminReceiver
  dpm.setApplicationRestrictions(admin, vpnPackageName, config);

  // Enable always-on VPN connection through VPN package
  try {
      boolean lockdownEnabled = true;
      dpm.setAlwaysOnVpnPackage(admin, vpnPackageName, lockdownEnabled);
  } catch (Exception ex) {
      throw new PolicyException(...);
  }
  ```
* **持久化锁死与状态审计 API 对照**：
  * `DevicePolicyManager.getAlwaysOnVpnPackage()`：查询当前用户正在执行 Always-on VPN 管控的包名（若非 DPC 配置或系用户在系统设置中手动创建则返回 `null`）。
  * `UserManager.DISALLOW_CONFIG_VPN`：禁用用户修改/关闭 VPN 设置。
  * `UserManager.DISALLOW_DEBUGGING_FEATURES`：禁用 `adb` 调试以防止命令行解除或覆盖 Always-on VPN。
  * `DevicePolicyManager.setUninstallBlocked()`：阻止用户卸载指定的 VPN/DPC 软件包。
  * **同文档关联企业网络与通话集成接口**：文档同时记录了 `WifiEnterpriseConfig.setCaCertificates()`（跨区域同 SSID 关联多张 X.509 CA 证书，隐含企业根证书与 Wi-Fi 认证注入能力）、`DevicePolicyManager.setCrossProfileContactsSearchDisabled()`（跨工作/个人资料联系人检索控制）及 `ConnectionService` + `TelecomManager`（通过 `PROPERTY_ENTERPRISE_CALL` 标志区分企业 VoIP 通话）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Networking and telephony | Android Enterprise](https://developer.android.com/work/dpc/network-telephony)
