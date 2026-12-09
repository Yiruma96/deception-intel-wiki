# [sample] Hydra 银行木马伪装德国商业银行全屏禁返回四步教学与 Play Protect 拆盾剖析（com.grand.snail / c0e391e2）

* **攻击类型**：高危权限诱导 · Android 银行木马全屏禁返回四步图文教学 + 厂商差异化引导 + 关闭 Play Protect 拆盾与冒名设备管理器
* **活跃时间与地区**：2023 年捕获 · 面向德国及德语区银行用户（伪装为德国商业银行安全更新 `Commerzbank Sicherheitsupdate`；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（隶属事件 `[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限`）
  * **伪装应用与包名**：包名 `com.grand.snail`，主桌面名 `Commerzbank Sicherheitsupdate`（德国商业银行安全更新），第二别名 `Settings`（系统设置图标）
  * **核心特权组件**：无障碍服务 `com.grand.snail.bot.components.injects.system.InjAccessibilityService`（无 `label` 且无 `description`）；设备管理器 `HelperAdmin$MyHomeReceiver`（名称与描述伪造为 `"Google - do not disable this app"`）
  * **声明高危权限（Manifest 共 34 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS` 等，并索取 `MediaProjection` 录屏权限
  * **SHA-256**：`c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c0e391e254b74359.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与伪装驻留

* **行为序列与强迫交互**：
  1. 恶意安装包以 `Commerzbank Sicherheitsupdate`（德国商业银行安全更新，黄色三角徽标）安装至用户设备，同时注册第二图标别名 `Settings`（系统设置图标）隐藏于桌面。
  2. 应用冷启动后经透明全屏 `RootMainActivity` 直接拉起 `PermissionsActivity`，进入强制权限引导流程。
* **真实诱骗原话 / 界面文案**：原文未披露外部下载或投递页面话术。

#### 阶段 2：禁返回键全屏四步无障碍引导与厂商专属分支弹窗

* **行为序列与强迫交互**：
  1. `PermissionsActivity` 弹出全屏教学窗口 `InstructionDialog`，其重写 `onBackPressed` 为空实现以屏蔽系统返回键，并挂载 `OnCancelListener`，若弹窗被外部取消则立刻调用 `PermissionsActivity.start()` 强行重拉。
  2. 针对小米机型首启额外弹出 `XiaomiEnableBackgroundActivityDialog` 诱导放行后台弹窗权限；针对三星机型弹出 `SamsungShowTopDialog` 诱导开启“出现在顶部”悬浮权限。
  3. 用户点击底部 `GO TO SETTINGS` 后，样本挂起常驻通知横幅引导前往无障碍列表开启 `Portal` / `Commerzbank Sicherheitsupdate` 服务，同时注册 `AlarmManager` 每 `120` 秒唤醒一次 `MainReceiver` 定时复查授权状态。
  4. 真机 UTG 动态实测（`5` 节点 / `6` 边）复现了完整跳转链：点击 `GO TO SETTINGS` 进入系统 `Accessibility` 页面（`DOWNLOADED APPS` 中显示 `Commerzbank Sicherheitsupdate` 为关闭状态，服务详情页显示 `No description provided.`），随后弹出系统完全控制设备确认弹窗；当点击 `Deny` 拒绝并返回桌面后，系统底部继续弹出 Toast 提示并保持顶部常驻通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【全屏四步无障碍引导页文案（`InstructionDialog`）】**
> * `"In order for the latest version of Commerzbank Sicherheitsupdate to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Commerzbank Sicherheitsupdate 正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * `"Step 1 - Go to 'Settings'"`（第 1 步 - 前往“设置”）
> * `"Step 2 - Open 'Accessibility'"`（第 2 步 - 打开“无障碍”）
> * `"Step 3 - Open 'Installed Services'"`（第 3 步 - 打开“已安装的服务”）
> * `"Step 4 - Turn 'Commerzbank Sicherheitsupdate' on"`（第 4 步 - 开启“Commerzbank Sicherheitsupdate”）
> * `"GO TO SETTINGS"`（前往设置）
>
> **【小米 / 三星厂商专属弹窗引导文案】**
> * `"Step 2 - Allow to display pop-up windows from background mode"`（第 2 步 - 允许在后台模式下显示弹出窗口）
> * `"Give permission to 'Appear on top'"`（授予“出现在顶部”权限）
>
> **【常驻通知横幅与拒权后桌面引导提示】**
> * `"Please enable Portal service under Accessibility settings"`（请在无障碍设置下启用 Portal 服务）
> * `"Check in 'Downloaded Services' list: Commerzbank Sicherheitsupdate"`（请在“已下载的服务”列表中检查：Commerzbank Sicherheitsupdate）

![阶段 2 实景（本机实拍）：假冒 Commerzbank Sicherheitsupdate 全屏四步无障碍引导单帧画面](../../../../assets/samples/android/c0e391e254b7_raw_frame.png)

![阶段 2 实景（本机实拍）：8 帧真机 UTG 完整流转图，展示引导页跳转系统无障碍列表、服务详情、完全控制弹窗及拒权后通知横幅持续驻留](../../../../assets/samples/android/c0e391e254b7_utg_storyboard.png)

#### 阶段 3：闭环索权、教唆关闭 Play Protect 与冒名 Google 设备管理器

* **行为序列与强迫交互**：
  1. 在 `PermissionsActivity.checkAllPermissions` 调度下，木马顺次索取悬浮窗（`SYSTEM_ALERT_WINDOW`）、屏幕录制（`MediaProjection`）、通知监听、默认短信应用及电池优化白名单。
  2. 通过 `requestPlayProtect` 方法弹出指令，显式教唆受害者关闭 Google Play Protect 的「扫描设备（Scan device）」选项以拆除系统安全检测。
  3. 通过 `HelperAdmin$MyHomeReceiver` 申请激活设备管理器，并将激活页的应用标签与说明文字伪造为冒名 Google 的防停用提示。
* **真实诱骗原话 / 界面文案**：

> **【关闭 Play Protect 拆盾引导文案（`requestPlayProtect`）】**
> * `"To install Security update you must disable 'Scan device' option!"`（要安装安全更新，您必须禁用“扫描设备”选项！）
>
> **【冒名 Google 设备管理器标签与描述（`HelperAdmin$MyHomeReceiver`）】**
> * `"Google - do not disable this app"`（Google - 请勿禁用此应用）

#### 阶段 4：无障碍控屏、通信劫持与持续窃密

* **行为序列与强迫交互**：
  1. `InjAccessibilityService` 获得授权后，借助 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及全局通配事件监听接管屏幕内容读取与自动点击操作。
  2. 结合短信收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）、通讯录读取、电话拨打、`MediaProjection` 录屏及设备管理器防卸载机制实施持续监控与信息窃取。
* **真实诱骗原话 / 界面文案**：原文未披露后续银行覆盖层与窃密阶段具体弹窗话术。

---

### 真实样本静态逆向与代码对抗特征

* **包体与字节码实证**：APK 体积 `1,074,122` 字节，未加壳（无商用加壳特征），内含 `1` 个明文 `classes.dex`（`2,319,820` 字节），`AndroidManifest.xml` 明文声明 `34` 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN` 与 `MediaProjection`。
* **关键类与布局锚点**：
  * 核心权限调度：`com.grand.snail.bot.PermissionsActivity`（`onResume` / `requestServices` / `checkAllPermissions` / `startMonitor` / `requestPlayProtect`）
  * 禁返回全屏弹窗：`InstructionDialog`（`onCreate` / `onBackPressed` 空实现 / `OnCancelListener` 重拉 `PermissionsActivity.start()`），布局资源为 `res/layout/instruction_dialog.xml`
  * 厂商差异化引导：`XiaomiEnableBackgroundActivityDialog`、`SamsungShowTopDialog`
  * 保活与定时复检：`MainReceiver` 配合 `AlarmManager` 以 `120` 秒间隔唤醒检测权限状态
  * 隐蔽服务声明：`InjAccessibilityService` 在配置中刻意省略 `label` 与 `description`（系统详情页显示 `"No description provided."`），且应用注册 `Settings` 第二桌面别名进行混淆隐匿。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案依据本地静态字节逆向与真机 UTG 动态复现构建，关联事件 `[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限`）
* **真实下载样本**：
  * SHA-256：`c0e391e254b74359896d287069883652a4b8bfd9ce2fd20a3cd7b441e1cbd600`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c0e391e254b74359.apk`
  * 扩展落盘与 UTG 目录：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Hydra__c0e391e254.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__c0e391e254`
