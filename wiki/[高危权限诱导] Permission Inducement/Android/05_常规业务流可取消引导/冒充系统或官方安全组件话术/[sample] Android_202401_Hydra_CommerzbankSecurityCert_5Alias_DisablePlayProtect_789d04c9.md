# [sample] Android 2024-01 Hydra 仿德国商业银行安全证书 Commerzbank Sicherheitszertifikat（5 图标别名与教唆关闭 Play Protect 实样）

* **攻击类型**：密码框诱导（Credential Phishing） · 冒充银行安全证书侧载、教唆手动关闭 Google Play Protect、无障碍服务与设备管理器权限劫持、5 启动别名动态换标与网银 WebView 覆盖层窃密
* **活跃时间与地区**：2024-01-15（MalwareBazaar 首次捕获） · 德国及欧洲（定向针对德国商业银行 Commerzbank 用户，标签 `apk, Hydra, signed`） · 原旧档案未披露具体感染数量与涉案金额
* **涉事软件与样本**：伪装应用名 `Commerzbank Sicherheitszertifikat`（德国商业银行安全证书）；包名 `com.grand.brothan`（原始文件名 `dl.apk`，`1,125,670` 字节，`targetSdk=28`，`minSdk=26`）；恶意家族 `Hydra`（`Hydra-Commerzbank`）；伪造签名证书主体 `CN=x, OU=y, O=z, L=x, ST=y, C=z`（SHA-256 `51 12 59 D7 A3 92 1E 17 D0 AE 2D 71 74 D3 2F 58 8F F1 30 90 72 93 87 E7 08 0A 27 59 64 26 5E 99`）；高危组件与权限：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`NotificationListener`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`dynamic_dex_loader`，以及 5 个桌面启动别名（`Launchers=5`）；SHA-256 `789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra-Commerzbank_789d04c93488_789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra-Commerzbank_789d04c93488adf8.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充德国商业银行安全证书短信引流与侧载安装

* **行为序列与强迫交互**：
  1. 攻击者向目标用户发送冒充德国商业银行（Commerzbank）的诱导短信，谎称必须安装新版银行安全证书才能继续安全使用手机银行服务。
  2. 受害者点击链接下载并侧载安装伪装名为 `Commerzbank Sicherheitszertifikat`（包名 `com.grand.brothan`）的恶意 APK `dl.apk`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 短信冒充德国商业银行通知受害者「必须安装新版安全证书」。

#### 阶段 2：内置图文教唆手动关闭 Google Play Protect

* **行为序列与强迫交互**：
  1. 应用启动后，通过内置在 ARSC 资源中的 `enablePlayProtect_message` 社工指引模块，图文教唆受害者前往系统设置手动关闭 Google Play Protect 防护，以防止恶意软件在后续动态加载或运行期间被安全机制拦截卸载。
* **真实诱骗原话 / 界面文案**：原文未披露 `enablePlayProtect_message` 条目的具体正文原文。

#### 阶段 3：四步强制引导开启无障碍服务、电池白名单与设备管理器

* **行为序列与强迫交互**：
  1. 应用展示带有德国商业银行黄黑三角标志的全屏引导界面（对应 ARSC `acc_message` 与 `instruction_button_activate`）及顶部悬浮通知横幅，声称必须开启无障碍服务才能使最新版本的银行安全证书生效。
  2. 页面分 4 步手把手指示用户进入 `Settings -> Accessibility -> Installed Services -> Turn "Commerzbank Sicherheitszertifikat" on`，并设置醒目的蓝色 `"GO TO SETTINGS"` 按钮直接拉起系统无障碍设置页。
  3. 取得无障碍后，木马进一步借 `enable_control_battery_usage` 诱导将自身加入电池优化白名单保活，同时激活设备管理器（`DeviceAdmin=1`）阻止卸载、启用通知监听（`NotificationListener=1`）截获通知，并利用注册的 5 个桌面启动别名（`Launchers=5` / `alternative_app_name`）在感染后动态切换应用图标与名称隐身躲避追查。
* **真实诱骗原话 / 界面文案**：

> **【伪造德国商业银行安全证书无障碍引导页与悬浮通知原话（提取自本样本实测运行画面）】**
> * 引导页正文：`"In order for the latest version of Commerzbank Sicherheitszertifikat to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Commerzbank 安全证书正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * 分步操作指示：
>   * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
>   * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
>   * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
>   * `"Step 4 - Turn “Commerzbank Sicherheitszertifikat” on"`（第 4 步 - 开启“Commerzbank Sicherheitszertifikat”）
> * 引导按钮：`"GO TO SETTINGS"`（前往设置）
> * 顶部悬浮通知横幅：`"Commerzbank Sicherheitszertifikat"` / `"In order for the latest version of Commerzbank Sicherh.."`（Commerzbank 安全证书 / 为了使最新版本的 Commerzbank 安全……）

![阶段 3 实景（本样本实测画面）：Commerzbank Sicherheitszertifikat 伪无障碍四步引导页及蓝色 GO TO SETTINGS 按钮](../../../../assets/samples/android/789d04c93488_emu_step1.png)

![阶段 3 实景（本样本实测画面）：顶部悬浮 Commerzbank Sicherheitszertifikat 通知横幅叠加伪无障碍引导页面](../../../../assets/samples/android/789d04c93488_emu_step2.png)

#### 阶段 4：覆盖德国商业银行真 App 窃取网银凭据与 TAN 码

* **行为序列与强迫交互**：
  1. 借助已取得的无障碍服务及 `QUERY_ALL_PACKAGES` 权限，木马持续监控设备前台应用切换状态，并在检测到德国商业银行官方 App 启动时瞬时触发覆盖攻击。
  2. 在真 App 上方压栈渲染高仿 WebView 网银登录覆盖层与银行卡信息核验页，诱骗受害者输入账号密码、银行卡号等凭据，同时配合 `READ_SMS`、`RECEIVE_SMS` 与通知监听截取交易确认短信与 TAN 码，完成网银盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本样本在覆盖层内下发的德文网银表单具体文案；同序列通用登录与绑卡覆盖层界面交互形态参见下方参照图。

![阶段 4 实景（同序列通用登录覆盖层参照）：监测目标银行 App 切前台后压栈的通用 WebView 登录表单流转参照（非本样本自身品牌 UI）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列通用绑卡覆盖层参照）：二阶段通用 Enter card details 银行卡信息填写覆盖层参照（非本样本自身品牌 UI）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与动态加载特征**：APK（`1,125,670` 字节）内含 1 个未加壳 DEX（`62,328` 字节，无商用加壳特征），DEX 中命中 `dynamic_dex_loader` 用于动态拉取后续恶意模块。
* **Manifest 高危三冠组件与权限**：
  * 包名 / 应用名：`com.grand.brothan` / `Commerzbank Sicherheitszertifikat`（`targetSdk=28`, `minSdk=26`）。
  * Manifest 全量声明 34 项权限（核心功能权限集 28 项），同时集齐 `Accessibility=1`（`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`）、`DeviceAdmin=1`（`BIND_DEVICE_ADMIN`）与 `NotificationListener=1`，并声明 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **ARSC 五步社工指令链与 5 别名隐匿**：
  * `enablePlayProtect_message`：图文教唆受害者手动关闭 Google Play Protect。
  * `acc_message` + `instruction_button_activate`：四步诱导启用无障碍服务。
  * `enable_control_battery_usage`：诱导加入电池优化白名单以防止后台进程被系统回收。
  * `alternative_app_name` + `Launchers=5`：注册 5 个桌面启动别名，支持感染后动态更换应用图标与显示名称。
* **极简占位符伪造签名证书**：
  ```text
  Common Name: x
  Organizational Unit: y
  Organization: z
  Locality: x
  State/Province: y
  Country: z
  SHA-256: 51 12 59 D7 A3 92 1E 17 D0 AE 2D 71 74 D3 2F 58 8F F1 30 90 72 93 87 E7 08 0A 27 59 64 26 5E 99
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部权威网页报告链接（本篇为基于本地真实归档样本整理的分析档案，原始样本来源标注为 MalwareBazaar `apk, Hydra, signed` 标签归档）。
* **真实下载样本**：
  * SHA-256：`789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra-Commerzbank_789d04c93488_789d04c93488adf85d8d7988c0d050648cd91ad469f9e63e04d290523dfb1d93.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra-Commerzbank_789d04c93488adf8.apk`
