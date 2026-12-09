# [事件] Android 10企业安全配网规范（2026-05更新）：二维码与零接触工作资料与全托管配置通道与防流氓QR扫码控机对照

* **攻击类型**：Android 企业设备配网机制（QR Code 二维码 / 零接触注册 Zero-touch / NFC）技术规范对照与流氓设备政策控制器（DPC）完全托管接管风险（正常企业 MDM/EMM 配置流程 vs. 黑灰产“高利租机贷 / 假企业测试员 / 假客服远程修复”诱导个人手机恢复出厂并扫码绑定 Device Owner 控机勒索）
* **活跃时间与地区**：Android 10 起引入并于 Android 10 及更高版本持续沿用（Android Enterprise 官方中文文档归档于 2026 年 5 月）· 覆盖全球 Android 企业设备部署体系及针对个人用户的黑灰产扫码控机诈骗场景。
* **涉事软件与样本**：
  * **官方配网机制与系统组件**：设备政策控制器（DPC）、工作资料模式（`PROVISIONING_MODE_MANAGED_PROFILE`）、完全托管设备模式（`PROVISIONING_MODE_FULLY_MANAGED_DEVICE`）、二维码（QR Code）与零接触注册（Zero-touch）、NFC 标签配网、EAP WLAN 自动配置（`EXTRA_PROVISIONING_WIFI_SECURITY_TYPE="EAP"`）、受委托管理接收器（`DelegatedAdminReceiver`）
  * **核心系统权限与 API**：`android.permission.BIND_DEVICE_ADMIN`、`android.permission.BIND_DELEGATED_ADMIN`、`android.app.action.GET_PROVISIONING_MODE`、`android.app.action.ADMIN_POLICY_COMPLIANCE`、`DevicePolicyManager`、`DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY`、`DISALLOW_CONFIG_PRIVATE_DNS`、`WIPE_SILENTLY`、`REQUEST_PASSWORD_COMPLEXITY`
  * **Android 10 弃用与保留的旧版设备管理员策略**：调用即抛出 `SecurityException` 的弃用策略（`USES_POLICY_DISABLE_CAMERA`、`USES_POLICY_DISABLE_KEYGUARD_FEATURES`、`USES_POLICY_EXPIRE_PASSWORD`、`USES_POLICY_LIMIT_PASSWORD`）；仍保留的锁机与擦除策略（`USES_POLICY_WIPE_DATA`、`USES_POLICY_FORCE_LOCK`、`USES_POLICY_RESET_PASSWORD`）
  * **黑灰产滥用对照载体（既有归档摘要）**：借高利租机贷、假企业测试员、假客服远程修复投递的流氓 DPC 应用与恶意企业配网 QR 二维码。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方企业配网场景与黑灰产接触引流对照

* **行为序列与强迫交互**：
  1. **官方合规场景**：企业 IT 管理员针对归公司所有的设备，在出厂初始化阶段通过二维码（QR Code）或零接触注册（Zero-touch）将企业 DPC 应用下发至 Android 10 及以上设备，用于自动区分并启动“工作资料（Work Profile）”或“完全托管设备（Fully Managed Device）”配置。
  2. **黑灰产滥用对照（既有归档摘要）**：诈骗分子面向个人手机用户，以“高利租机贷 / 申请低息贷款额度”、“假企业测试员兼职”或“假客服远程深度清毒修复”为由建立联系，准备利用系统原生的开机二维码配网通道获取个人手机的完全托管最高权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（既有归档摘要总结的黑灰产引流借口）**
> * 诈骗分子常以「兼职测试手机」「申请低息贷款额度」或「远程深度清毒」为借口，诱导个人用户配合后续手机重置与扫码操作。

#### 阶段 2：恢复出厂与开机欢迎屏隐藏 QR 扫码器唤起

* **行为序列与强迫交互**：
  1. **官方技术规范**：Android 10 扩展了二维码与 NFC 配置数据载荷能力，允许在二维码或 NFC 标签中直接携带 EAP WLAN 凭据与证书（如 `EXTRA_PROVISIONING_WIFI_EAP_METHOD`、`EXTRA_PROVISIONING_WIFI_IDENTITY` 等）；用户扫描二维码或轻触 NFC 标签后，设备即自动完成 EAP Wi-Fi 身份验证与连接并直接进入后续配网流程，无需手动输入网络信息。
  2. **黑灰产滥用对照（既有归档摘要）**：由于系统企业二维码配网仅在未初始化的开机欢迎界面触发，诈骗分子诱骗受害者先将个人手机恢复出厂设置，随后指示受害者在开机欢迎屏连续点击屏幕（如连点 6 次）唤起系统隐藏的企业配网 QR 扫码框，并扫描攻击者发来的包含流氓 DPC 下载链接的二维码，自动接入网络并拉起流氓 DPC 安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】（既有归档摘要总结的开机扫码指令）**
> * 指示受害者将个人手机恢复出厂设置，并在开机欢迎界面连续点击屏幕唤起二维码扫描框，扫描其发送的企业配网二维码。

#### 阶段 3：DPC 管理模式裁定与合规强制绑定

* **行为序列与强迫交互**：
  1. 设备下载并启动 DPC 后，系统触发其清单中声明了 `GET_PROVISIONING_MODE`（受 `BIND_DEVICE_ADMIN` 权限保护）的 Activity；该组件可调用 `getIntent()` 读取设备 `EXTRA_PROVISIONING_IMEI`、`EXTRA_PROVISIONING_SERIAL_NUMBER` 及 `EXTRA_PROVISIONING_ADMIN_EXTRAS_BUNDLE`。
  2. DPC 通过 `putExtra(DevicePolicyManager.EXTRA_PROVISIONING_MODE, desiredProvisioningMode)` 将设备模式设定为工作资料（`PROVISIONING_MODE_MANAGED_PROFILE`）或完全托管设备（`PROVISIONING_MODE_FULLY_MANAGED_DEVICE`），随后调用 `setResult(RESULT_OK, Intent)` 与 `finish()` 完成模式配置。
  3. 配置完成后，DPC 必须启动声明了 `ADMIN_POLICY_COMPLIANCE` 的政策合规性屏幕以强制执行初始策略（即使用户中途退出设置流程，DPC 仍须确保展示合规界面）；合规检查返回 `RESULT_OK` 后，完全托管设备直接进入受控桌面，工作资料设备则提示添加个人账号。
  4. 在恶意滥用对照中，流氓 DPC 选择 `PROVISIONING_MODE_FULLY_MANAGED_DEVICE` 将个人手机绑定为攻击者完全掌控的 Device Owner 托管设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（官方规范为系统标准配网 Intent 流转）。

#### 阶段 4：全托管权限接管、限制策略与高危控机对照

* **行为序列与强迫交互**：
  1. **官方企业管控能力（Android 10 新增与强化）**：
     * **硬件级设备 ID 证明**：零接触工作资料管理员可通过可信执行环境（TEE）或安全元件（SE）调用 `DevicePolicyManager.generateKeyPair()` 获取经过硬件认证的 `ID_TYPE_SERIAL`、`ID_TYPE_IMEI` 或 `ID_TYPE_MEID`。
     * **应用与系统控制**：工作资料管理员可通过 `DISALLOW_INSTALL_UNKNOWN_SOURCES_GLOBALLY` 全局禁止任何用户安装未知来源应用（仅保留 `adb`）、通过 `setPermittedInputMethods()` 限制工作资料输入法，或通过 `WIPE_SILENTLY` 标志在调用 `wipeData()` 擦除工作资料时不向用户发出通知。
     * **网络、更新与日志委派**：完全托管设备管理员可调用 `installSystemUpdate()` 手动安装系统更新；通过 `setGlobalPrivateDnsModeSpecifiedHost()` 与 `DISALLOW_CONFIG_PRIVATE_DNS` 锁定专用 DNS（DNS-over-TLS）；通过 `setAlwaysOnVpnPackage()` 控制始终开启 VPN 与锁定模式豁免；通过 `setDelegatedScopes()` 与 `DelegatedAdminReceiver` 将网络活动日志（TCP/DNS 查询记录）与证书选择委派给专用应用。
     * **锁屏复杂度检查**：目标平台为 Android 10 的应用可通过 `REQUEST_PASSWORD_COMPLEXITY` 权限调用 `getPasswordComplexity()` 检测锁屏强度，并通过 `ACTION_SET_NEW_PASSWORD` 附带 `EXTRA_PASSWORD_COMPLEXITY` 灰显低强度选项。
  2. **黑灰产滥用后果对照（既有归档摘要）**：一旦个人手机被注册为流氓 DPC 的完全托管设备，攻击者即可利用企业管理策略与仍保留的锁机/擦除能力（如锁定设置项、锁死 USB 调试、禁止卸载 DPC 及远程锁机/擦除）彻底控制受害者手机，进而实施锁机勒索或资金/隐私收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **官方配网模式选择与合规强制 `AndroidManifest.xml` 声明（Android 10 规范）**：
  ```xml
  <!-- 1. 配网模式选择 Activity（需 BIND_DEVICE_ADMIN 权限防任意应用拉起） -->
  <activity
      android:name=".GetProvisioningModeActivity"
      android:label="@string/app_name"
      android:permission="android.permission.BIND_DEVICE_ADMIN">
      <intent-filter>
          <action android:name="android.app.action.GET_PROVISIONING_MODE" />
          <category android:name="android.intent.category.DEFAULT"/>
      </intent-filter>
  </activity>

  <!-- 2. 政策合规性检查 Activity（替代旧版 ACTION_PROFILE_PROVISIONING_COMPLETE 广播） -->
  <activity
      android:name=".PolicyComplianceActivity"
      android:label="@string/app_name"
      android:permission="android.permission.BIND_DEVICE_ADMIN">
      <intent-filter>
          <action android:name="android.app.action.ADMIN_POLICY_COMPLIANCE" />
          <category android:name="android.intent.category.DEFAULT"/>
      </intent-filter>
  </activity>
  ```
* **受委托应用网络日志与证书选择接收器声明（`DelegatedAdminReceiver`）**：
  ```xml
  <receiver
      android:name=".app.DelegatedAdminReceiver"
      android:permission="android.permission.BIND_DELEGATED_ADMIN">
      <intent-filter>
          <action android:name="android.app.admin.action.NETWORK_LOGS_AVAILABLE" />
          <action android:name="android.app.action.CHOOSE_PRIVATE_KEY_ALIAS" />
      </intent-filter>
  </receiver>
  ```
* **关键策略API与配置字段对照**：
  * EAP WLAN 二维码/NFC 配网 Extras：`EXTRA_PROVISIONING_WIFI_SECURITY_TYPE="EAP"`、`EXTRA_PROVISIONING_WIFI_EAP_METHOD`、`EXTRA_PROVISIONING_WIFI_IDENTITY`、`EXTRA_PROVISIONING_WIFI_ANONYMOUS_IDENTITY`、`EXTRA_PROVISIONING_WIFI_DOMAIN`、`EXTRA_PROVISIONING_WIFI_PHASE2_AUTH`、`EXTRA_PROVISIONING_WIFI_USER_CERTIFICATE`、`EXTRA_PROVISIONING_WIFI_CA_CERTIFICATE`（受二维码容量限制较大证书可能无法直接写入）。
  * 防降级与安全检查要点：Android 10 禁止设备管理员调用 `USES_POLICY_DISABLE_CAMERA`、`USES_POLICY_DISABLE_KEYGUARD_FEATURES`、`USES_POLICY_EXPIRE_PASSWORD`、`USES_POLICY_LIMIT_PASSWORD`（触发 `SecurityException`），引导迁移至完全托管或工作资料架构；同时保留 `USES_POLICY_WIPE_DATA`、`USES_POLICY_FORCE_LOCK`、`USES_POLICY_RESET_PASSWORD` 供丢失设备锁定与擦除使用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 10 中的企业功能新变化 | Android Enterprise](https://developer.android.com/work/versions/android-10?hl=zh-cn)
