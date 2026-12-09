# [事件] Android 15增强确认模式封堵会话式加载器后恶意软件转向伴侣设备关联与三点菜单话术绕过实证

* **攻击类型**：高危权限诱导与平台防御对抗演进（利用“两步安装”规避 Android 13/14 受限设置、滥用 `CompanionDeviceManager` 豁免通道拦截未脱敏 OTP 通知、以及伪装技术支持诱骗屏幕共享窃取凭据与财务信息）
* **活跃时间与地区**：2024 年 5 月（Google I/O 2024 公布 Android 15 Beta 2 / Vanilla Ice Cream 安全机制，计划于 2024 年第三季度正式发布） · 全球 · 原文为卡巴斯基安全分析与 Android Developers 官方文档，未披露具体发案数、感染量或涉案金额等定量指标
* **涉事软件与样本**：涉事平台为 Android 13 / 14 / 15（代号 Vanilla Ice Cream）；涉及核心系统安全与绕过机制包括受限设置（Restricted Settings）、增强确认模式（Enhanced Confirmation Mode，系统内置受信任安装源 XML 白名单）、通知监听服务（`NotificationListenerService`）与动态密码隐去（OTP Redaction）、配套设备管理器（`CompanionDeviceManager`）关联豁免、屏幕共享保护（`setPublicVersion()`、`setContentSensitivity`、状态栏条状标签）、Play Integrity API（屏幕录制/悬浮窗叠加/代操作检测、Google Play Protect 状态查询）、设备端 Google Play Protect 实时威胁检测（Live Threat Detection），以及 `targetSdkVersion >= 24` 安装限制（`INSTALL_FAILED_DEPRECATED_SDK_VERSION`、`adb install --bypass-low-target-sdk-block`）（原文未涉及具体恶意家族样本哈希或 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Android 13–14 受限设置的“两步安装”绕过与增强确认模式硬名单封堵

* **行为序列与强迫交互**：
  1. 自 Android 13 起，Google 引入“受限设置（Restricted Settings）”以防止非应用商店下载的应用滥用两项高危特权：**通知读取权（Access to Notifications）**与**无障碍服务（Accessibility services）**；用户尝试授权时会弹出标题为“Restricted Settings”的拦截提示。
  2. 然而在 Android 13 和 Android 14 中，系统仅依据**应用安装方式（method used to install it）**判定应用是否来自应用商店。恶意软件借此实施**两步安装绕过（two-step process）**：先通过任意非商店渠道（“错误”安装方式）落地第一阶段恶意应用，再由其采用“正确”的安装方式释放并安装第二个恶意应用，从而使第二阶段载荷摆脱受限限制，顺利索取并获取通知读取权与无障碍服务权限。
  3. 在 Android 15 中，Google 推出**增强确认模式（Enhanced Confirmation Mode）**：从用户界面视角来看交互逻辑保持不变，但底层机制由“检测安装方式”改为查询**操作系统内置的 XML 受信任安装源白名单文件（hardcoded list of safe sources）**；凡非白名单来源下载安装的应用，均会被自动阻断访问通知监听与无障碍服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：通知监听 OTP 隐去与配套设备管理器（CompanionDeviceManager）豁免风险

* **行为序列与强迫交互**：
  1. 除增强确认模式外，Android 15 新增**动态密码隐去（OTP Redaction）**机制：当应用请求访问通知时，操作系统会预先分析通知内容，阻止实现 `NotificationListenerService` 的不受信任应用读取已检测到 OTP 的通知未隐去明文。
  2. 但 Google 官方文档与卡巴斯基分析均明确指出一项关键例外：通过**配套设备管理器（Companion Device Manager）**关联的可穿戴设备应用等“受信任应用”**不受 OTP 隐去限制**，仍可获取完整的未脱敏通知内容。
  3. 卡巴斯基警示，恶意软件作者可能利用该豁免通道，转向诱导用户关联配套设备，从而继续在 Android 15 上截获短信或应用推送中的一次性动态密码（OTP）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：假冒技术支持诱骗屏幕共享与登录窃密（及 Android 15 端侧反制）

* **行为序列与强迫交互**：
  1. 在典型的**假冒技术支持（fake tech-support）**等社会工程学诈骗中，攻击者诱导受害者开启设备屏幕共享（或录制操作视频并回传），随后在通话/引导过程中指令受害者执行高风险操作（例如登录网银或个人账户），借此实时窃取登录凭据、财务数据及动态密码。
  2. Android 15 部署多层屏幕共享与投影防护予以反制：
     - **默认单应用共享**：屏幕共享默认仅投射当前交互的单个应用，隐藏状态栏与通知等系统界面（用户仍可按需手动切换全屏）；
     - **通知与敏感界面自动隐匿**：屏幕共享期间默认隐去通知内容（除非开发者实现 `setPublicVersion()` 公开替代版本）；自动向远程观看者隐藏密码、登录及银行卡输入字段，并允许开发者通过 `setContentSensitivity` 手动标注敏感区域；
     - **OTP 窗口自动黑屏/隐藏**：若屏幕共享期间收到含 OTP 的通知，系统会自动隐藏发布通知的应用 Activity，当用户打开短信（Messages）等含 OTP 窗口时，远程端无法看到窗口内容；
     - **QPR1 醒目状态栏提醒与锁屏自动断开**：Android 15 QPR1 起在状态栏显示大型醒目条状标签提示正在屏幕共享/投屏/录制，点击即可中止且锁屏自动停止。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒技术支持诈骗分子会要求受害者共享手机屏幕（或录制屏幕操作并发送视频），并指示受害者在共享画面下执行登录账户等危险操作（原文："Attackers might ask the user to share their screen (or record their actions and send a video) and instruct them to perform dangerous actions (such as logging in to an account)."）。

#### 阶段 4：应用侧实时风险感知（Play Integrity API）与设备端实时威胁检测

* **行为序列与强迫交互**：
  1. 针对恶意应用叠加覆盖层（overlay）、后台录屏或通过无障碍代操作窃取金融应用信息的行为，Android 15 增强了 **Play Integrity API**：金融等应用开发者可实时查询当前是否有其他应用正在同步录制屏幕、在自身界面上方显示悬浮窗口，或代表用户控制设备，并检查 Google Play Protect 是否正常运行及是否已检出已知恶意软件，从而动态隐藏敏感信息、警示用户或限制高敏操作。
  2. 同时，Google Play Protect 在 Android 15 上引入**设备端实时威胁检测（live threat detection）**：操作系统借助端侧 AI 分析应用对危险权限的调用及与其他应用/服务的交互行为，若发现潜在恶意行为会将该应用上报至 Google Cloud 复核并弹出“Unsafe app”警告。
  3. 同步落地低 API 版本安装阻断：禁止安装 `targetSdkVersion < 24` 的应用，防止恶意软件继续利用旧版目标 SDK（如 `targetSdkVersion` 22）规避 Android 6.0 引入的运行时权限模型。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **受限设置与增强确认模式判定机制演进（卡巴斯基技术分析）**：
  * **Android 13–14 漏洞根因**：系统以“安装方法（installation method）”区分应用商店来源与侧载来源，导致两阶段释放器（第一阶段非商店侧载应用使用受信任安装会话方法释放第二阶段 APK）可使第二阶段载荷获得豁免，进而请求 `NotificationListenerService` 与无障碍权限。
  * **Android 15 增强确认模式（Enhanced Confirmation Mode）**：改用内置于操作系统中的 **XML 受信任安装源白名单文件**硬编码判定安全下载源；非白名单来源应用直接被拦截。
* **OTP 隐去豁免与敏感界面标记接口（Android 15 官方文档）**：
  * 受阻接口：`NotificationListenerService`（检测到 OTP 的通知对不受信任应用自动隐去明文）。
  * 豁免通道：`CompanionDeviceManager`（配套设备管理器关联应用不被隐去 OTP，构成潜在绕过风险面）。
  * 屏幕共享防护接口：`setPublicVersion()`（提供非敏感替代通知）、`setContentSensitivity`（手动标记敏感 UI 区域对远程观看者隐身）、开发者选项 `Disable screen share protections`（调试豁免开关）。
* **低目标 SDK 拦截与调试绕过命令（Android 15 官方文档）**：
  * 安装 `targetSdkVersion < 24` 应用时 Logcat 报错：
    ```text
    INSTALL_FAILED_DEPRECATED_SDK_VERSION: App package must target at least SDK version 24, but found 7
    ```
  * ADB 调试绕过命令：
    ```bash
    adb install --bypass-low-target-sdk-block FILENAME.apk
    ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New security and privacy features in Android 15: Enhanced Confirmation Mode and OTP Redaction](https://www.kaspersky.com/blog/android-15-new-security-and-privacy-features/51311)
  * [Android 15 Behavior Changes: Enhanced Confirmation Mode and OTP Redaction](https://developer.android.com/about/versions/15/behavior-changes-all)
