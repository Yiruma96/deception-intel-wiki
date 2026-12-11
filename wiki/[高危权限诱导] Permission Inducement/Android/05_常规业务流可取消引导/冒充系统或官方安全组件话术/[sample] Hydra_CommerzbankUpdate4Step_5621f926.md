# [sample] Hydra_CommerzbankUpdate4Step_5621f926：DexProtector 加壳仿德国商业银行更新及五类权限与关盾打包诱导木马

* **攻击类型**：Android 银行覆盖层木马（Banking Overlay Trojan）· 仿冒德国商业银行（Commerzbank）官方安全/版本更新包，通过多语种四步图文向导与悬浮遮罩一揽子诱开无障碍服务、悬浮窗、电池白名单与默认短信应用，并教唆关闭 Google Play Protect 设备扫描
* **活跃时间与地区**：2023 年在野捕获（`dexpro-build.properties` 记录构建于 `2023-12-23`；来源池：`MalwareBazaar_2022_2026`） · 主要针对德语区及多国移动网银用户（`resources.arsc` 内置 `en` / `es` / `fr` / `de` / `pt` / `it` / `pl` / `tr` / `ms` 九语种引导文案，桌面伪装德国商业银行 `Commerzbank Update`） · 定量指标：本档案为单包实样静态逆向与真机 UTG 复现记录（原文未披露全网统一发案数与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Hydra`（内部构造残余包名 `com.grand.snail`）
  * **仿冒应用与多重身份**：桌面显示名 `Commerzbank Update`（德国商业银行官方更新）；无障碍引导另自称 `Portal service`；系统防护劝阻与保护提示冒用 `Google - do not disable this app` 与 `Protected System component. Can't be viewed`；预埋休眠别名 `MainActivity2`（`enabled="false"`、`label=@7F070001` `alternative_app_name`、图标 `@7F020003`）及 `HOME` category `LockerActivity`
  * **涉案包名与体积**：宿主包名 `com.grand.yoypop`（APK 体积 `1,125,582` 字节；外层 `classes.dex` 仅含 `xyz.magicph.dexpro.ProxyApplication` 与 `adrt.ADRTLogSender` 共 3 个类，核心加密业务载荷 `dp/a.a` 体积 `987,685` 字节）
  * **高危权限与系统组件**：`AndroidManifest.xml` 声明 `34` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`com.grand.snail.bot.components.injects.system.InjAccessibilityService`，配置 `res/PT.xml`）、`FullscreenOverlayService`（搭配 `res/zL.xml` 全屏透明视图 `pablo.team.viewer.MyView`）、`WebViewActivity`（独立 `taskAffinity` `.webViewTask`，`res/tR.xml`）、`BIND_DEVICE_ADMIN`（`HelperAdmin$MyHomeReceiver`）、`LockerActivity`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`
  * **完整 SHA-256**：`5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7`
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_5621f9263ad2d69b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行更新包投递与冷启动假更新掩护

* **行为序列与强迫交互**：
  1. 样本以 `Commerzbank Update` 桌面名称与黄黑三角银行标识诱导用户侧载安装。
  2. Manifest 注册了 `MainActivity`（`excludeFromRecents="true"`）、休眠的 `MainActivity2` 及带 `LAUNCHER` 入口的 `WebViewActivity`；冷启动时入口 `xyz.magicph.dexpro.ProxyApplication` 先解密加载 `dp/a.a`，并可展示无任何按钮或取消选项的假更新等待界面（布局 `res/8C.xml`），以“正在安装更新”掩护后台初始化并过渡至权限诱导页。
* **真实诱骗原话 / 界面文案**：

> **【假更新等待页原话（`res/8C.xml`）】**
> * `"Installing updates..."`（“正在安装更新……”）
> * `"It can takes a few moments"`（“可能需要几分钟”）

#### 阶段 2：冷启动多语种四步图文教学与悬浮指引跳转

* **行为序列与强迫交互**：
  1. 应用进入原生图文教学界面（布局 `res/02.xml` / `res/dD.xml`，含 `ScrollView`、示意图 `ImageView`、`Step 1` 至 `Step 4` 分步文字及底部唯一蓝色 **`GO TO SETTINGS`** 按钮 `bt_goto_settings`），以“最新版 Commerzbank Update 必须启用无障碍才能正常工作”为由单向推进用户操作，无取消或跳过控件。
  2. 点击 **`GO TO SETTINGS`** 后拉起系统无障碍设置页，并可在设置页上方叠加 `FullscreenOverlayService`（`pablo.team.viewer.MyView`）半透明悬浮层与顶部常驻通知横幅，同时在资源池中预备了针对三星、小米机型的“允许后台弹出窗口”与“`Appear on top`”定制步骤。
* **真实诱骗原话 / 界面文案**：

> **【四步无障碍引导页原话（`resources.arsc` 及真机实拍）】**
> * 引导主语：`"In order for the latest version of Commerzbank Update to work, you will need to enable accessibility. Please follow the steps below:"`（“为了让最新版本 Commerzbank Update 正常工作，您需要开启无障碍功能。请按以下步骤操作：”）
> * 四步指引（`instruction_step_1..4`）：
>   * `"Step 1 - Go to “Settings”"`（“第 1 步 - 打开‘设置’”）
>   * `"Step 2 - Open “Accessibility”"`（“第 2 步 - 打开‘无障碍’”）
>   * `"Step 3 - Open “Installed Services”"`（“第 3 步 - 打开‘已安装的服务’”）
>   * `"Step 4 - Turn “Commerzbank Update” on"`（“第 4 步 - 打开‘Commerzbank Update’”）
>   * （西语同构变体：`"Paso 1 - Vaya a Configuraci... / Paso 2 - Abra Accesibilidad / Paso 3 - Abra Servicios instalados / Paso 4 - Active %s"`）
> * 底部唯一按钮：`"GO TO SETTINGS"`（“前往设置”）
> * 悬浮指引与列表查找提示（`acc_message` / `check_in_services_message`）：`"Please enable Portal service under Accessibility settings"`（“请在‘无障碍’设置中启用 Portal 服务”） / `"Check in 'Downloaded Services' list: Commerzbank Update"`（“请在‘已下载的服务’列表中查找：Commerzbank Update”）
> * 悬浮窗授权引导：`"Allow pop-up windows for the correct application work:"`（“请允许弹出窗口以便应用正常工作：”） / `"Step 2 - Give permission to \"Appear on top\""`（“第 2 步 - 授予‘显示在其他应用上层’权限”）

![阶段 2 实景（本机实拍）：Hydra 仿 Commerzbank Update 样本 5621f926 冷启动四步引导原帧画面，展示银行标识、Step 1–4 路径教学及单一 GO TO SETTINGS 按钮](../../../../assets/samples/android/5621f9263ad2_raw_frame.png)

#### 阶段 3：系统无障碍零描述裸开关欺骗与拒权残留诱导

* **行为序列与强迫交互**：
  1. 在系统无障碍服务列表（`DOWNLOADED APPS`）中，因 `res/PT.xml` 刻意省略 `android:label` 与 `android:description`，系统仅显示 `Commerzbank Update`，详情页下方显示 **`No description provided.`**（未提供描述），隐匿其手势注入、窗口读取与按键拦截能力。
  2. 真机 UTG 实测中，在系统弹出高危完全控制提示框（`"Allow Commerzbank Update to have full control of your device?"`）并点击 **`Deny`** 拒绝授权返回桌面后，样本仍在顶部保留常驻诱导通知横幅，并在桌面底部弹出 Toast 提示检查「已下载的服务」列表；资源池内还配备恐吓弹窗文案（`Attention! Without permission app may not work properly`）用于未获权时持续施压。
* **真实诱骗原话 / 界面文案**：

> **【拒权残留提示与恐吓弹窗原话（`resources.arsc` 及真机实拍）】**
> * 顶部常驻通知横幅：`"Commerzbank Update / In order for the latest version of Commerzbank Update.."`
> * 桌面底部 Toast 提示：`"Check in 'Downloaded Services' list: Commerzbank Update"`（“请在‘已下载的服务’列表中查看：Commerzbank Update”）
> * 权限缺失恐吓弹窗（`dialogErrorTitle` 配套）：`"Attention! Without permission app may not work properly"`（“注意！没有该权限应用可能无法正常工作”）

![阶段 3 实景（本机实拍）：Hydra 样本 5621f926 真机 UTG 8 帧流转图，完整呈现 PermissionsActivity 跳转系统深色模式无障碍列表、No description provided. 详情页、系统完全控制弹窗点击 Deny 至返回桌面保留常驻通知与 Toast 的全过程](../../../../assets/samples/android/5621f9263ad2_utg_storyboard.png)

#### 阶段 4：一站式收割默认短信/电池白名单与教唆关闭 Play Protect

* **行为序列与强迫交互**：
  1. 样本在权限引导资源中将五类高危授权与“拆盾”操作打包串联：除无障碍与悬浮窗外，还配套引导用户将应用设为默认短信应用（`enableSmsApp_message`）、激活忽略电池优化白名单（`enable_control_battery_usage`），并弹出假 Play Protect 引导要求关闭设备扫描（`Scan device`）。
  2. 获权后，木马借助 `HelperAdmin$MyHomeReceiver`（`"Google - do not disable this app"`）、系统组件伪装串（`protect_system_component`）、识别系统应用详情页“强行停止/卸载”按钮的资源键（`servicesButton_ForceStop` / `servicesButton_Uninstall`）以及休眠的 `MainActivity2` / `LockerActivity` 维持抗卸载驻留，并通过 `WebViewActivity` 从远端下发银行覆盖层页面实施凭据与短信验证码窃取。
* **真实诱骗原话 / 界面文案**：

> **【关盾诱导、电池白名单与伪系统组件保护原话（`resources.arsc`）】**
> * 关盾恐吓话术（`enablePlayProtect_message` / `services_playProtectDisableText`）：`"To install Security update you must disable 'Scan device' option!"`（“要安装安全更新，您必须关闭‘扫描设备’选项！”）
> * 电池白名单引导（`enable_control_battery_usage`）：`"Enable control over your battery usage. Press 'Activate' button in the next window"`（“请启用电池使用控制，在下一个窗口点击‘激活’按钮”）
> * 防停用与伪系统组件提示（`do_not_disable` / `protect_system_component`）：`"Google - do not disable this app"`（“Google - 请不要禁用此应用”） / `"Protected System component. Can't be viewed"`（“受保护的系统组件，无法查看”）

---

### 真实样本静态逆向与代码对抗特征

* **`DexProtector` 整体加壳与二次修改特征**：
  * 外层 `classes.dex` 仅含 `xyz.magicph.dexpro.ProxyApplication` 与 `adrt.ADRTLogSender` 共 3 个类；真实业务逻辑位于高熵加密载荷 `dp/a.a`（`987,685` 字节）；`assets/classes.dex.dat` 包含 37 字节水印 `"Secured by dexprotector of magicph :)"`；`dexpro-build.properties` 记录构建日期 `2023-12-23`、`build.package_name=com.grand.snail`、`app_name=Commerzbank Update` 及修改者标记 `Modded by 👽🅐︎🅝︎🅘︎🅚︎555`。
* **布局、无障碍配置与多入口别名清单**：
  * 无障碍服务 `com.grand.snail.bot.components.injects.system.InjAccessibilityService` 绑定 `res/PT.xml`（开启 `canPerformGestures`、`canRetrieveWindowContent`、`canRequestFilterKeyEvents` 与 `settingsActivity`，无 `android:label` 与 `android:description`）。
  * 布局锚点：`res/02.xml` / `res/dD.xml`（四步教学 + `bt_goto_settings`）、`res/8C.xml`（`Installing updates...` 假更新页）、`res/tR.xml`（`WebViewActivity` 远端页面容器，本地无 HTML 资产）、`res/zL.xml`（`pablo.team.viewer.MyView` 全屏透明叠层视图，配合 `FullscreenOverlayService`）。
  * 多别名入口：`MainActivity`（`excludeFromRecents="true"`）、`MainActivity2`（`enabled="false"`、`label=@7F070001` `alternative_app_name`、图标 `@7F020003`）、`WebViewActivity`（独立 `taskAffinity` `.webViewTask`）与 `LockerActivity`（注册 `HOME` category）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本档案依据本地在野实样静态取证与真机 UTG 复现整理（原归档无外部公开网页报告 URL；关联主事件档案见 `[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * **样本实体（`Hydra` 仿 `Commerzbank Update`）**：完整 SHA-256 `5621f9263ad2d69b2b2a8bbf1aa3268ba83fd8c3bb2443005072d2c0f2fe11e7`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_5621f9263ad2d69b.apk`
  * **本地实验落盘路径**：[Hydra__5621f9263a.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Hydra__5621f9263a.apk)
  * **本地真机 UTG 复现目录**：[Hydra__5621f9263a](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Hydra__5621f9263a)
