# [sample] Hydra 银行木马伪装 Chrome 与北京开发者证书重签四步无障碍及拆盾剖析（com.grand.thinpad / c565f4b9）

* **攻击类型**：高危权限诱导 · Android 银行木马伪装浏览器诱导无障碍权限 + 关闭 Play Protect 拆盾 + 同源重签迭代
* **活跃时间与地区**：2024 年 3 月 11 日捕获 · 面向英语区目标（采用英文引导文案与盗用/泄露中国北京个人开发者签名证书；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（隶属事件 `[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限`）
  * **伪装应用与包名**：包名 `com.grand.thinpad`，桌面显示 `Chrome`（含 `5` 个 Launcher 入口，备用名 `alternative_app_name="Settings"`），`minSdk=26` / `targetSdk=28`
  * **签名证书**：`CN=Zhengfa Dang, OU=Zhengfa, L=Beijing, ST=Beijing, C=CN`（疑似泄露/盗用个人证书）
  * **核心特权组件**：设备管理器直接复用早期 `com.grand.snail` 变体类名 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver`；无障碍服务 `label` 与名称均为空
  * **声明高危权限（Manifest 共 34 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 等三联服务及短信/未知来源安装/SOCKS5/录屏组件
  * **SHA-256**：`c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_c565f4b9b3c6_c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c565f4b9b3c6bb09.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与多入口伪装安装

* **行为序列与强迫交互**：
  1. 攻击团伙延续 `com.grand.*` 命名序列（继 2023 年 `com.grand.snail` 后于 2024 年 3 月重签投放 `com.grand.thinpad`），利用疑似泄露或盗用的个人证书签署 APK。
  2. 安装包在桌面伪装为 `Chrome` 图标并注册 `5` 个 Launcher 入口，同时内置备用名 `Settings` 混淆视觉识别。
* **真实诱骗原话 / 界面文案**：原文未披露外部引流下载页面话术。

#### 阶段 2：假冒 Chrome 四步无障碍教学与通知横幅施压

* **行为序列与强迫交互**：
  1. 应用启动后进入 `PermissionsActivity`，白底界面顶部展示 Chrome 彩色图标，声称“为了使最新版本的 Chrome 正常工作，必须启用无障碍功能”，列出 4 步开启流程并诱导点击蓝色 `GO TO SETTINGS` 按钮。
  2. 真机 UTG 实测显示，跳转至系统 `Accessibility` 设置页时，顶部同步挂起冒名 `Chrome` 的常驻通知横幅持续施压；`DOWNLOADED APPS` 列表中 `Chrome` 处于关闭状态，服务详情页显示 `No description provided.`（未提供服务描述）。
  3. 触发系统完全控制设备确认对话框后，若用户点击 `Deny` 拒绝并返回桌面，系统底部仍弹出提示引导前往 `"Downloaded Services"` 检查 `Chrome`，且顶部 `Chrome` 通知横幅持续驻留。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Chrome 四步无障碍引导页文案】**
> * `"In order for the latest version of Chrome to work, you will need to enable accessibility. Please follow the steps below:"`（为了使最新版本的 Chrome 正常工作，您需要启用无障碍功能。请按照以下步骤操作：）
> * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
> * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
> * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
> * `"Step 4 - Turn “Chrome” on"`（第 4 步 - 开启“Chrome”，资源模板为 `Step 4 - Turn "%s" on`）
> * `"GO TO SETTINGS"` / `"Go to settings"`（前往设置）
>
> **【常驻通知横幅与桌面引导提示文案】**
> * `"Please enable Portal service under Accessibility settings"`（请在无障碍设置下启用 Portal 服务，`acc_message`）
> * `"Check in 'Downloaded Services' list: Chrome"`（请在“已下载的服务”列表中检查：Chrome）

![阶段 2 实景（本机实拍）：假冒 Chrome 图标与四步无障碍引导页单帧实采画面](../../../../assets/samples/android/c565f4b9b3c6_raw_frame.png)

![阶段 2 实景（本机实拍）：8 帧真机 UTG 完整流转图，呈现引导页跳转系统无障碍列表、冒名 Chrome 通知横幅、服务详情页及拒权后提示驻留](../../../../assets/samples/android/c565f4b9b3c6_utg_storyboard.png)

#### 阶段 3：显式教唆关闭 Play Protect 拆盾、电池保活与设备管理器防卸载

* **行为序列与强迫交互**：
  1. 包内资源表 `resources.arsc` 携带完整英文拆盾与保活文案，引导用户禁用 Google Play Protect 的「扫描设备」功能，并在下一步窗口点击「激活（Activate）」开启电池控制白名单。
  2. 调用复用自 `com.grand.snail` 的 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver` 申请设备管理器权限，强化防卸载能力。
* **真实诱骗原话 / 界面文案**：

> **【关闭 Play Protect 拆盾与电池保活文案（`resources.arsc`）】**
> * `"To install Security update you must disable 'Scan device' option!"`（要安装安全更新，您必须禁用“扫描设备”选项！，`enablePlayProtect_message`）
> * `"Enable control over your battery usage. Press 'Activate' button in the next window"`（启用对电池使用情况的控制。请在下一个窗口中按“激活”按钮，`enable_control_battery_usage`）

#### 阶段 4：权限收割与远程控机载荷执行

* **行为序列与强迫交互**：
  1. 在获得无障碍、短信读取/接收、悬浮窗（`SYSTEM_ALERT_WINDOW`）、未知来源应用安装（`REQUEST_INSTALL_PACKAGES`）及通讯录权限后，结合 SOCKS5 代理与录屏组件实现对受害设备的远程操控、短信截流与后续载荷投递。
* **真实诱骗原话 / 界面文案**：原文未披露后续盗刷与覆盖层页面文本。

---

### 真实样本静态逆向与代码对抗特征

* **加密加壳与明文资源表反差**：APK 体积 `1,123,311` 字节，外层代码结合 DexProtector 加密壳对抗字节码分析，但应用资源表 `resources.arsc` 中完整保留 `26` 条英文四步教学、常驻通知及关闭 Play Protect 拆盾明文字符串；本地落盘单 DEX 实测体积为 `62,328` 字节（主壳加载器 DEX），`AndroidManifest.xml` 明文声明 `34` 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **同源家族代码复用铁证**：尽管包名变更为 `com.grand.thinpad` 且伪装主题从德国商业银行切换为 `Chrome`，其设备管理器组件仍硬编码复用 `com.grand.snail.bot.HelperAdmin$MyHomeReceiver`，明确证实 `com.grand.*` 为同一团伙持续重签投放的变体序列。
* **多入口与无描述隐匿**：在桌面注册 `5` 个 Launcher 入口并配置备用名 `Settings`，同时无障碍服务刻意留空服务名与 `label`，在系统服务详情页仅呈现 `"No description provided."`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本档案依据本地静态资源逆向、签名证书核验与真机 UTG 动态复现构建，关联事件 `[事件] Hydra安卓银行木马借应用商店文档扫描工具诱导无障碍权限`）
* **真实下载样本**：
  * SHA-256：`c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Hydra_c565f4b9b3c6_c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.zip`（密码 `infected`）与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hydra_c565f4b9b3c6bb09.apk`
  * 扩展落盘与 UTG 目录：`corpus/samples/unpacked/c565f4b9b3c6bb09/c565f4b9b3c6bb095c6ce62ab02c5cc8a84502231f4facdddb6f3d7af2321b5e.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Hydra__c565f4b9b3`
