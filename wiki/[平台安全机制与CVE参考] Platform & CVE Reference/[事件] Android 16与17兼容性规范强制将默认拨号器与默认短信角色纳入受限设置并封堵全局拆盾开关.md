# [事件] Android 16与17兼容性规范强制将默认拨号器与默认短信角色纳入受限设置并封堵全局拆盾开关

* **攻击类型**：高危权限诱导与系统默认角色劫持反制 · 针对侧载/非商店下载木马诱导切换默认拨号器（`RoleManager.ROLE_DIALER`）、默认短信应用（`RoleManager.ROLE_SMS`）、短信运行时权限组及“一键全局关闭受限设置”拆盾漏洞的 Android 16/17 强制兼容性防线
* **活跃时间与地区**：Android 16 与 Android 17 兼容性定义文档（CDD）发布与实施周期（本篇信源归档于 2026 年 12 月） · 全球 · 适用于所有遵循 Android 16 及 Android 17 兼容性定义的手持设备实现（Handheld device implementations）
* **涉事软件与样本**：涉及核心系统框架标识、角色与权限常量：`PackageManager.PACKAGE_DOWNLOADED_FILE`、`PackageManager.PACKAGE_SOURCE_LOCAL_FILE`、`RoleManager.ROLE_DIALER`、`RoleManager.ROLE_SMS`、`Manifest.permission_group.SMS`、`AppOpsManager.OPSTR_BIND_ACCESSIBILITY_SERVICE`、`AppOpsManager.OPSTR_ACCESS_NOTIFICATIONS`、`Manifest.permission.BIND_DEVICE_ADMIN`、`AppOpsManager.OPSTR_SYSTEM_ALERT_WINDOW`、`AppOpsManager.OPSTR_GET_USAGE_STATS`、`EnhancedConfirmationManager`、`config_enhancedConfirmationModeEnabled`；涉及 CDD 强制条目 `[9.8/H-0-1]`–`[9.8/H-0-5]` 及 `§9.8.2` `[C-0-1]`–`[C-0-7]`；官方兼容性规范未披露特定在野恶意应用包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：非商店渠道下载与本地侧载判定（界定“受覆盖应用”）

* **行为序列与强迫交互**：
  1. 语音钓鱼与社交工程诈骗常诱导受害者绕过官方应用商店，改用即时通讯工具、网页浏览器或本地文件管理器下载安装恶意 APK（如假冒银行或假冒客服应用）。
  2. 根据 Android 16 与 Android 17 CDD `§9.8`（Restricted settings）的明确界定，凡属于以下两类来源之一的应用均被标记为**受覆盖应用（Covered Applications）**：
     - 通过非“应用商店（app store）”类应用（例如通讯软件或浏览器）下载后安装，由 `PackageManager` 识别为 `PACKAGE_DOWNLOADED_FILE` 的应用；
     - 从本地文件安装（即侧载 / sideloaded），由 `PackageManager` 识别为 `PACKAGE_SOURCE_LOCAL_FILE` 的应用。
  3. 系统在安装来源判定阶段即对上述受覆盖应用施加“受限设置（Restricted Settings）”状态标记，在用户未完成显性警告阅读与确认前，阻断其一键获取高危系统控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：默认拨号器、默认短信角色与短信运行时权限纳入强管控笼子（`[9.8/H-0-1]`）

* **行为序列与强迫交互**：
  1. 随着早期版本受限设置对无障碍服务和通知监听的收紧，部分通话劫持与短信窃密木马转而诱导受害者在系统弹窗中将侧载应用设为默认电话或默认短信应用，或直接索取短信权限组，以此实现来电拦截、静默转移呼叫及盗取一次性验证码。
  2. Android 16 与 Android 17 CDD 条款 `[9.8/H-0-1]` 强制规定，设备必须对受覆盖应用实施包含可见警告与用户确认机制的受限设置，保护范围不仅包括传统五大高危特殊权限，更明确纳入系统默认角色与短信运行时权限：
     - **特殊权限（Special permissions）**：无障碍（`AppOpsManager.OPSTR_BIND_ACCESSIBILITY_SERVICE`）、通知监听（`AppOpsManager.OPSTR_ACCESS_NOTIFICATIONS`）、设备管理器应用（`Manifest.permission.BIND_DEVICE_ADMIN`）、显示在其他应用上层（`AppOpsManager.OPSTR_SYSTEM_ALERT_WINDOW`）、使用情况访问权限（`AppOpsManager.OPSTR_GET_USAGE_STATS`）；
     - **系统角色（Roles / Default apps）**：默认拨号器（`RoleManager.ROLE_DIALER`）、默认短信应用（`RoleManager.ROLE_SMS`）；
     - **运行时权限（Runtime permissions）**：短信运行时权限组（`Manifest.permission_group.SMS`）。
  3. 当侧载木马企图通过常规应用内弹窗引导用户一键切换为默认拨号/短信应用或直接申请短信权限时，系统将予以阻断并强制引入高摩擦保护流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：封堵“全局一键拆盾”开关并锁死逐包应用信息页确认路径（`[9.8/H-0-2]`、`[9.8/H-0-3]`、`[9.8/H-0-4]`）

* **行为序列与强迫交互**：
  1. 针对此前部分终端环境存在允许用户一次性放行所有外部应用受限权限的设置项、或第三方跳转绕过限制的隐患，Android 16 与 Android 17 CDD 从设备兼容合规层面作出了三项刚性约束：
  2. **默认强制开启且严禁全局放行入口（`[9.8/H-0-2]`）**：设备必须默认启用受限设置，且强烈建议**不提供任何允许用户为全部应用一次性关闭受限设置的界面入口（user affordance）**。
  3. **必须逐个应用单独确认（`[9.8/H-0-3]`）**：在授予任何受强制保护的权限或角色之前，系统必须确保针对**每一个受覆盖应用**单独获取用户明确确认，防止“一次拆盾、全盘失守”。
  4. **限定仅可通过“应用信息页 + `EnhancedConfirmationManager`”解除限制（`[9.8/H-0-4]`）**：规范强制要求，开启受限设置的用户确认动作**只能**在目标受覆盖应用的“应用信息（AppInfo）”页面内完成，且底层必须调用 `EnhancedConfirmationManager` API（上游 AOSP 通过在配置文件中将 `config_enhancedConfirmationModeEnabled` 设为 `true` 并集成该 API 实现此要求）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全量特殊权限动态核验与敏感内容防录屏兜底（`[9.8/H-0-5]` 与 `§9.8.2`）

* **行为序列与强迫交互**：
  1. 在 `[9.8/H-0-5]` 中，CDD 进一步强烈建议设备针对全部 15 项特殊权限集成并调用 `EnhancedConfirmationManager` 动态判定是否属于受限设置，除前述五项外还覆盖：闹钟和提醒（`OPSTR_SCHEDULE_EXACT_ALARM`）、所有文件访问（`OPSTR_MANAGE_EXTERNAL_STORAGE`）、安装未知应用（`OPSTR_REQUEST_INSTALL_PACKAGES`）、管理媒体（`OPSTR_MANAGE_MEDIA`）、修改系统设置（`OPSTR_WRITE_SETTINGS`）、画中画（`OPSTR_PICTURE_IN_PICTURE`）、点亮屏幕（`OPSTR_TURN_SCREEN_ON`）、全屏通知（`OPSTR_USE_FULL_SCREEN_INTENT`）、Wi-Fi 控制（`OPSTR_CHANGE_WIFI_STATE`）以及勿扰模式管理（`Manifest.permission.MANAGE_NOTIFICATIONS`）。
  2. 在 `§9.8.2 Recording` 隐私约束中，Android 16 与 Android 17 CDD 规定：每次通过 `MediaProjection.createVirtualDisplay()`、`VirtualDeviceManager.createVirtualDisplay()` 或专有 API 启动投屏或录屏会话时，系统必须展示用户警告并获取明确同意（`[C-0-2]`），且在录屏/投屏期间持续保留状态栏图标等显性通知（`[C-0-3]`）；Android 16 移除了旧版允许豁免后续提示的 `[C-0-4]` 条款。
  3. 同时，条款 `[9.8.2/C-0-7]` 明确禁止设备录制、投影或投屏敏感信息，包括：`§3.8.3.4` 所列敏感通知内容、包含一次性密码（OTP）的应用 Activity 窗口，以及用户名、密码和信用卡信息等敏感内容，进一步压缩远控与屏幕共享木马的收割空间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 17 Compatibility Definition Document (§9.8 Restricted Settings for ROLE_DIALER & ROLE_SMS) - AOSP](https://source.android.com/docs/compatibility/17/android-17-cdd)
  * [Android 16 Compatibility Definition Document (§9.8 Privacy & Restricted Settings Mandates) - AOSP](https://source.android.com/docs/compatibility/16/android-16-cdd)
