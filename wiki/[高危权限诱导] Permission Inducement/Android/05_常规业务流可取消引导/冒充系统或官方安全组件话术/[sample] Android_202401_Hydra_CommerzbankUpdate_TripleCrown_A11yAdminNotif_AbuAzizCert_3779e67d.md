# [sample] Android 2024-01 Hydra 德国商业银行 Commerzbank Banking Update（无障碍 + 设备管理器 + 通知监听三冠王与分步教学实样）

* **攻击类型**：高危权限诱导 · 仿冒欧洲商业银行强制安全更新诱骗侧载与 Android 三冠王（无障碍 + 设备管理器 + 通知监听）银行木马
* **活跃时间与地区**：2024-01-11 捕获 · 瞄准德国商业银行（Commerzbank）用户群体
* **涉事软件与样本**：
  * **伪装应用名**：`Commerzbank Banking Update`（冒充德国商业银行升级客户端）
  * **恶意家族**：`Hydra`（`Hydra-Commerzbank-TripleCrown-APK`）
  * **原始样本文件名 / 大小**：`commerzbank.apk` / `1,125,650` bytes
  * **包名与核心组件**：`com.grand.oktest` · 设备管理器组件 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver` · 通知监听服务 `Commerzbank Banking Update` · 无障碍服务（刻意置空 `name`/`label` 以逃避关键字静态检测）
  * **自签证书主体**：`CN=Abu Aziz, L=Bekasi, ST=West Java, C=ID`（仿冒德国银行却使用印尼西爪哇个人自签证书）
  * **高危权限与能力**：`AndroidManifest.xml` 实测声明 34 项权限（早期统计 28 项），包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`CAPTURE_VIDEO_OUTPUT`、`DISABLE_KEYGUARD`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES` 及通知监听服务；DEX 命中 `dynamic_dex_loader`
  * **SHA-256**：`3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4`
  * **本地归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra-Commerzbank-TripleCrown-AP_3779e67d696b_3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra-Commerzbank-TripleCrown-AP_3779e67d696ba3ef.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行强制更新通知引流

* **行为序列与强迫交互**：
  1. 攻击者冒充德国商业银行（Commerzbank）发送强制安全更新提示，使用带有 Commerzbank 黄色三角标识的 `Commerzbank Banking Update` 诱饵，诱导用户下载安装恶意升级客户端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒充德国商业银行发送强制安全更新通知诱装 `commerzbank.apk`。

#### 阶段 2：诱导侧载高危三冠王安装包

* **行为序列与强迫交互**：
  1. 用户侧载并安装 `commerzbank.apk`（包名 `com.grand.oktest`，1.12 MB，印尼西爪哇个人自签证书 `CN=Abu Aziz`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：高仿四步图文教学诱导开启无障碍服务并叠加顶部提示条

* **行为序列与强迫交互**：
  1. 应用启动后展示印有 Commerzbank 黄色三角标志的 Web 页面，宣称新版 `Commerzbank Banking Update` 必须开启无障碍服务才能正常工作，并列出 `Step 1` 至 `Step 4` 极简分步引导及蓝色 `GO TO SETTINGS` 按钮，引导用户进入系统设置中的「已安装的服务」（`Installed Services`）开启无障碍权限。
  2. 随后在页面顶部同步叠加黑色提示条（`Commerzbank Banking Update`），强化引导并促使受害者依次授予无障碍服务、设备管理器（`com.grand.snail.bot.HelperAdmin$MyHomeReceiver`）与通知监听权（`Commerzbank Banking Update`）。
* **真实诱骗原话 / 界面文案**：

> **【本样本实机运行端内教程页原文】**
> * Heading: `"In order for the latest version of Commerzbank Banking Update to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Commerzbank Banking Update 正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * Step 1: `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
> * Step 2: `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
> * Step 3: `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
> * Step 4: `"Step 4 - Turn “Commerzbank Banking Update” on"`（第 4 步 - 开启“Commerzbank Banking Update”）
> * Button: `"GO TO SETTINGS"`（前往设置）
>
> **【本样本实机运行顶部黑色叠加提示条原文】**
> * Title: `"Commerzbank Banking Update"`
> * Body: `"In order for the latest version of Commerzbank Bankin.."`

![阶段 3 实景 1（本机实拍）：Hydra 实样显示 Commerzbank 标志与 Step 1–4 开启无障碍图文教学页及 GO TO SETTINGS 按钮](../../../../assets/samples/android/3779e67d696b_emu_step1.png)

![阶段 3 实景 2（本机实拍）：Hydra 实样在无障碍教程页顶部叠加黑色 Commerzbank Banking Update 提示条](../../../../assets/samples/android/3779e67d696b_emu_step2.png)

#### 阶段 4：防卸载驻留、银行覆盖层窃密与录屏盗刷

* **行为序列与强迫交互**：
  1. 激活设备管理器 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver` 阻止用户卸载，并利用 `DISABLE_KEYGUARD` 禁用锁屏、借助 `dynamic_dex_loader` 动态加载加密载荷。
  2. 利用 `ACTION_MANAGE_OVERLAY_PERMISSION` 投射银行登录覆盖层窃取网银凭据，通过通知监听服务静默截获 TAN/OTP 银行动态验证码，并调用 `CAPTURE_VIDEO_OUTPUT` 录屏能力配合远程实时盗刷；同时具备 `REQUEST_INSTALL_PACKAGES` 权限以备后续下载投递新载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳主 DEX 与三冠王组件**：
  * 磁盘实测 APK 含 1 个未加壳主 DEX（`62,328` 字节，`packer_hits` 为空），DEX 内命中 `dynamic_dex_loader`，用于在运行期拉取/加载核心木马载荷。
  * 无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）刻意将 `name` / `label` 属性置空，以躲避基于组件名关键字的静态特征扫描。
  * 设备管理器接收器类路径：`com.grand.snail.bot.HelperAdmin$MyHomeReceiver`（声明 `BIND_DEVICE_ADMIN`）。
  * 通知监听服务名称：`Commerzbank Banking Update`。
* **Manifest 权限清单与地理证书错配**：
  * `AndroidManifest.xml` 实测声明 34 项权限（核心提取统计 28 项），包含：`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`ACTION_MANAGE_OVERLAY_PERMISSION`、`CAPTURE_VIDEO_OUTPUT`、`DISABLE_KEYGUARD`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
  * 证书与目标品牌严重错配：应用仿冒德国商业银行（Commerzbank），但 APK 签名证书主体为印度尼西亚西爪哇勿加泗个人自签证书（`CN=Abu Aziz, L=Bekasi, ST=West Java, C=ID`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原存档未关联外部网页报告 URL（本档案依据本地捕获实样静态逆向与模拟器实拍取证整理）。
* **真实下载样本**：
  * MalwareBazaar 来源池（`live_malwarebazaar`）｜SHA-256：`3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4`
  * 本地样本总库原始归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra-Commerzbank-TripleCrown-AP_3779e67d696b_3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.zip`
  * 本地样本总库解包载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra-Commerzbank-TripleCrown-AP_3779e67d696ba3ef.apk`
  * 本地语料库索引：`C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3779e67d696ba3ef/3779e67d696ba3ef4ba4b38ba10e07301620a45f1d89f004da5ae64f050dfdb4.apk`
