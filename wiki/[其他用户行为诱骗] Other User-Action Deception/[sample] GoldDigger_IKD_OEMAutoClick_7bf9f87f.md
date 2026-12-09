# [sample] GoldDigger 仿冒印尼电子身份证 IKD 三段激活链与 OEM 控件自动点击木马案（`7bf9f87f`）

* **攻击类型**：其他用户行为诱骗 · 政务应用仿冒与无障碍窃密木马（`GoldDigger` 家族）
* **活跃时间与地区**：2025 年（MalwareBazaar 在野样本池捕获） · 面向印度尼西亚政务用户（桌面伪装印尼官方电子身份证应用 `Identitas Kependudukan Digital`，资源文案混用简繁体中文并自称 `ssoconnect 安全系统`） · 单包体积 `16,531,153` 字节（内嵌 `2.2 MB` 加密业务载荷）
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger`
  * **伪装应用与包名**：桌面显示名 `Identitas Kependudukan Digital`，外层包名 `com.yqpmd.duxkj.kezuz.pxq`；另声明多组组件别名（`AliasActivity`、`AliasTmpActivity`、`AliasGoogleActivity`）
  * **加固壳与业务组件**：根 DEX 为 `libdpt` 壳（`com.nashsiqiu.shell.ProxyApplication`、`JniBridge`、`com.nash.dpt.MainActivity`），加密载荷 `assets/OoooooOooo`；Manifest 声明 32 位十六进制随机路径组件（`ActivationActivity`、`CheckPermissionActivity`、`WaitCheckActivity`、`TransplentPermissionActivity`）及无障碍服务 `FocusService`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`
  * **完整 SHA-256**：`7bf9f87f01106f544b17c60d9356746917aeb69387a3c03e2bed55a9c485cd4d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger_7bf9f87f01106f54.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒印尼电子身份证侧载与加壳冷启动

* **行为序列与强迫交互**：
  1. 攻击者以印尼政府官方电子身份证应用 `Identitas Kependudukan Digital` 为桌面伪装名投放随机包名样本 `com.yqpmd.duxkj.kezuz.pxq`。
  2. 冷启动后，`ProxyApplication` 从 `assets/app_name` 读取真实业务入口并调用 `libdpt.so` 解密加载 `2.2 MB` 加密载荷 `assets/OoooooOooo`，随后进入解密后的启动页 `SplashActivity` 与激活前置页 `ActivationActivity`。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装应用名称（`resources.arsc` / `AndroidManifest.xml`）】**
> * `"Identitas Kependudukan Digital"`（印度尼西亚语：“数字居民身份”）

#### 阶段 2：功能受损施压与无障碍设置分步诱导

* **行为序列与强迫交互**：
  1. 样本通过 `CheckPermissionActivity` 校验无障碍权限状态；若未开启，则结合 `resources.arsc` 内置的授权提示与功能受损施压文案，引导用户点击跳转至系统无障碍设置。
  2. 其无障碍服务 `FocusService` 将自身名称与 `android:description` 均伪装为 `"Identitas Kependudukan Digital"` 而不披露真实用途，并在引导文案中以 `"ssoconnect 安全系统"` 名义给出逐级开启指引。
* **真实诱骗原话 / 界面文案**：

> **【应用内无障碍引导与施压文案（`resources.arsc`）】**
> * `请单击以启用辅助功能。`
> * `请求可访问权`
> * `如果没有开启权限 会影响部分功能的正常使用。`
> * `1. 给出“ssoconnect 安全系统”“辅助功能”“辅助功能模式”“启用访问”`

#### 阶段 3：拒权等待校验循环与权限设置引导

* **行为序列与强迫交互**：
  1. 当用户未完成授权直接返回时，Manifest 声明的 `WaitCheckActivity`（及透明组件 `TransplentPermissionActivity`）结合拒权反馈文案阻滞操作，提示权限获取失败并指示用户进入系统应用权限页手动勾选允许。
  2. 样本同时注册 `asd.kkdaemon` / `asd.kkalive` 等守护组件与多进程（`:daemon` / `:assist1` / `:sync`）维持存活（注：页面具体跳转与弹窗代码位于加密载荷内，需动态运行进一步确认）。
* **真实诱骗原话 / 界面文案**：

> **【拒权后二次引导文案（`resources.arsc`，另含繁体版本）】**
> * `1.取得权限失败，无法执行操作。 2.若因先前拒绝了权限授予，而没有出现权限请求画面，请『设置 → 应用程序 → 当前App → 权限』，将「%s」勾选允许。`

#### 阶段 4：无障碍接管、OEM 控件定向点击与凭据窃密边界

* **行为序列与强迫交互**：
  1. 获权后，`FocusService` 具备 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及伪 `isAccessibilityTool=True` 能力，资源中预置 Samsung 与 OPPO/ColorOS 等厂商设置页及授权弹窗控件 ID，用于在系统设置与授权提示出现时实现自动点击确认。
  2. Manifest 还声明了 `ScreenRecordService`、`DisplayService`、`SettingSafePwdActivity`、`LoginActivity`、`FaceActivity` 与 `UploadIDPhotosActivity` 等组件，指向后续录屏、短信/通讯录读取及密码/证件采集意图。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称与说明（`AndroidManifest.xml`）】**
> * `"Identitas Kependudukan Digital"`（印度尼西亚语：“数字居民身份”）

---

### 真实样本静态逆向与代码对抗特征

* **`libdpt` 整体加壳与 32 位哈希混淆**：根 `classes.dex` 仅含 6 个壳引导类，真实业务 DEX 加密存放于 `assets/OoooooOooo`；业务包名与类名整体替换为 32 位十六进制随机串（如 `cc77874c9e1d94b9e8e054c66ff383450...service.FocusService`），结合多个 `activity-alias` 遮蔽真实入口。
* **OEM 控件定向适配与持久化特征**：资源明文硬编码 `com.samsung.accessibility.core.winset.activity.subsettings`、`com.oplus.screenrecorder.FloatView` 及 `com.oplus.launcher:id/btn_negative` 等厂商组件标识；并存 `asd.fgh.*` 与 `asd.kkdaemon/kkalive.*` 保活及设备管理器声明。
* **静态边界说明**：由于业务 DEX 受 `libdpt.so` 保护且 `html_assets` 为空，纯静态字节层面仅能验证权限清单、组件拓扑与 `resources.arsc` 明文文案，具体页面跳转调用点与假输入表单交互需脱壳或动态沙箱观测确认。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇基于本地捕获实样及历史静态审计档案整理）
* **真实下载样本**：
  * **完整 SHA-256**：`7bf9f87f01106f544b17c60d9356746917aeb69387a3c03e2bed55a9c485cd4d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/GoldDigger_7bf9f87f01106f54.apk`
  * **关联归档与 UTG 目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__7bf9f87f01.apk`；真机 UTG 审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__7bf9f87f01`
