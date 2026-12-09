# [事件] Android 15兼容性定义文档（CDD）确立受限设置对浏览器与本地侧载来源应用（PACKAGE_DOWNLOADED_FILE）的强制提示边界

* **攻击类型**：高危权限诱导与平台兼容性合规防御边界（针对经浏览器、即时通讯应用下载或本地侧载安装的恶意应用直接索取无障碍、通知监听、设备管理器、悬浮窗、默认电话/短信等高危特权的强约束）
* **活跃时间与地区**：Android 15（2024 年起发布执行） · 全球 · 原文为 AOSP 官方兼容性定义规范（CDD Section 2.2.5 / 9.8），未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：涉事平台为全部兼容 Android 15 的手持设备实现（Handheld device implementations）及 AOSP 上游参考实现；受控来源标记为 `PackageManager` 识别的 `PACKAGE_DOWNLOADED_FILE` 与 `PACKAGE_SOURCE_LOCAL_FILE`；涉及核心管控接口与配置为 `EnhancedConfirmationManager` API 与 `config_enhancedConfirmationModeEnabled`，以及强制/推荐纳入受限设置（Restricted Settings）的 `AppOpsManager.OPSTR_*`、`RoleManager.ROLE_*` 与 `Manifest.permission*` 权限集合（原文未涉及具体恶意软件样本哈希或 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非商店渠道下载与本地侧载落地标记

* **行为序列与强迫交互**：
  1. 应用未通过 `PackageManager` 认定的“应用商店（app store）”应用安装，而是经以下两条路径进入 Android 15 设备：
     - 通过非应用商店类的第三方应用（例如浏览器 browser 或即时通讯应用 messaging application）下载后安装，被 `PackageManager` 标记为 `PACKAGE_DOWNLOADED_FILE`；
     - 直接从本地文件安装（例如侧载 sideloaded），被 `PackageManager` 标记为 `PACKAGE_SOURCE_LOCAL_FILE`。
  2. 上述两类应用若请求 CDD `[9.8/H-0-5]`/`[9.8/H-0-1]` 所列的受限强制权限（Enforced Permissions），即被统一界定为“受覆盖应用（Covered Applications）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：默认启用受限设置与禁止全局关闭防线

* **行为序列与强迫交互**：
  1. 根据 CDD `[9.8/H-0-2]` 强制要求，所有 Android 15 手持设备实现**必须（MUST）默认启用受限设置（Restricted Settings）**。
  2. CDD 同时**强烈建议（STRONGLY RECOMMENDED）设备厂商不得向用户提供可一次性对全部应用关闭受限设置的界面入口（user affordance）**，防止诱导话术直接引导用户全局“一键关闭受限保护”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：请求高危权限时的强制警告与 AppInfo 唯一解封路径

* **行为序列与强迫交互**：
  1. 当 Covered Application 试图获取任何一项强制管控权限（如无障碍服务、通知监听、设备管理器、悬浮窗、使用情况访问、默认电话/短信角色或短信运行时权限）时，系统必须触发**可见警告（visible warnings）**并先获取用户显式确认（`[9.8/H-0-3]`）。
  2. 根据 CDD `[9.8/H-0-1]`，必须强制纳入受限设置的权限清单包括：
     - **特殊权限（Special permissions）**：无障碍（`AppOpsManager.OPSTR_BIND_ACCESSIBILITY_SERVICE`）、通知监听（`AppOpsManager.OPSTR_ACCESS_NOTIFICATIONS`）、设备管理器应用（`Manifest.permission.BIND_DEVICE_ADMIN`）、在其他应用上层显示（`AppOpsManager.OPSTR_SYSTEM_ALERT_WINDOW`）、使用情况访问（`AppOpsManager.OPSTR_GET_USAGE_STATS`）。
     - **默认应用角色（Roles / Default apps）**：拨号器（`RoleManager.ROLE_DIALER`）、短信（`RoleManager.ROLE_SMS`）。
     - **运行时权限（Runtime permissions）**：短信运行时权限组（`Manifest.permission_group.SMS`）。
  3. 根据 CDD `[9.8/H-0-4]`，系统**必须仅允许（MUST only allow）在对应 Covered Application 的“应用信息（AppInfo）”页面中，通过调用 `EnhancedConfirmationManager` API 获取用户启用受限设置的确认**，从系统界面流层面封堵了在应用内弹窗或权限申请页“一键直开”的路径。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：扩展特殊权限的动态受限判定整合

* **行为序列与强迫交互**：
  1. 根据 CDD `[9.8/H-0-5]`，Android 15 强烈建议设备实现将全部特殊权限接入并调用 `EnhancedConfirmationManager`，在运行时动态判定其是否属于受限设置。
  2. 涵盖的 15 项特殊权限包括：闹钟和提醒、所有文件访问、悬浮窗、安装未知应用、媒体管理、修改系统设置、画中画、点亮屏幕、全屏通知、Wi-Fi 控制、无障碍、通知监听、使用情况访问、设备管理器及勿扰模式控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **CDD 9.8 受限设置覆盖来源标记（`PackageManager`）**：
  * `PACKAGE_DOWNLOADED_FILE`：经浏览器、即时通讯软件等非应用商店应用下载后安装的应用。
  * `PACKAGE_SOURCE_LOCAL_FILE`：从本地文件侧载安装的应用。
* **CDD `[9.8/H-0-1]` 强制受限权限标识符清单**：
  * 特殊权限：`AppOpsManager.OPSTR_BIND_ACCESSIBILITY_SERVICE`、`AppOpsManager.OPSTR_ACCESS_NOTIFICATIONS`、`Manifest.permission.BIND_DEVICE_ADMIN`、`AppOpsManager.OPSTR_SYSTEM_ALERT_WINDOW`、`AppOpsManager.OPSTR_GET_USAGE_STATS`。
  * 默认应用角色：`RoleManager.ROLE_DIALER`、`RoleManager.ROLE_SMS`。
  * 运行时权限：`Manifest.permission_group.SMS`。
* **CDD `[9.8/H-0-5]` 强烈建议接入 `EnhancedConfirmationManager` 的特殊权限标识符清单**：
  * `AppOpsManager.OPSTR_SCHEDULE_EXACT_ALARM`（闹钟和提醒）
  * `AppOpsManager.OPSTR_MANAGE_EXTERNAL_STORAGE`（所有文件访问）
  * `AppOpsManager.OPSTR_SYSTEM_ALERT_WINDOW`（在其他应用上层显示）
  * `AppOpsManager.OPSTR_REQUEST_INSTALL_PACKAGES`（安装未知应用）
  * `AppOpsManager.OPSTR_MANAGE_MEDIA`（媒体管理）
  * `AppOpsManager.OPSTR_WRITE_SETTINGS`（修改系统设置）
  * `AppOpsManager.OPSTR_PICTURE_IN_PICTURE`（画中画）
  * `AppOpsManager.OPSTR_TURN_SCREEN_ON`（点亮屏幕）
  * `AppOpsManager.OPSTR_USE_FULL_SCREEN_INTENT`（全屏通知）
  * `AppOpsManager.OPSTR_CHANGE_WIFI_STATE`（Wi-Fi 控制）
  * `AppOpsManager.OPSTR_BIND_ACCESSIBILITY_SERVICE`（无障碍）
  * `AppOpsManager.OPSTR_ACCESS_NOTIFICATIONS`（通知监听）
  * `AppOpsManager.OPSTR_GET_USAGE_STATS`（使用情况访问）
  * `Manifest.permission.BIND_DEVICE_ADMIN`（设备管理器）
  * `Manifest.permission.MANAGE_NOTIFICATIONS`（勿扰模式）
* **AOSP 上游参考实现配置**：
  * 在配置文件中将 `config_enhancedConfirmationModeEnabled` 设为 `true`，并全面集成 `EnhancedConfirmationManager` API 以完成仅限 AppInfo 页面的受限设置确认流。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 15 Compatibility Definition - Android Open Source Project](https://source.android.com/docs/compatibility/15/android-15-cdd)
