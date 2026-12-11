# [sample] Android_GoldDigger_2025VietnamETax_e5bf54c8（2025 GoldDigger 仿冒越南国家电子税务 `THUẾ ĐIỆN TỬ` 木马实样剖析）

* **攻击类型**：密码框诱导 · 仿冒国家级政务税务应用的 Android 银行覆盖与人脸生物核验窃密木马（DPT 加壳 + Manifest 节点属性污染）
* **活跃时间与地区**：2025 年（MalwareBazaar 捕获归档） · 面向越南移动政务与金融用户群体 · 关联定量指标为单包实样 `41,430,123` 字节（约 41.43 MB），声明 `50` 项系统权限
* **涉事软件与样本**：
  * **伪装标识与家族**：桌面显示名与无障碍服务标签均伪装为越南国家税务总局官方应用 `THUẾ ĐIỆN TỬ`（电子税务） · 所属家族 `GoldDigger-GoldFactory`
  * **包名与核心配置**：`com.dgzk.nrfy.hxn.ikl`（`targetSdk=32`，50 项权限）
  * **签名证书**：`META-INF/20C29936.RSA` · 证书主题 `Common Name: Th, Organizational Unit: 20c299364ae9411582991d83ff389974, Organization: 20c299364ae9411582991d83ff389974, Locality: 20c299364ae9411582991d83ff389974`
  * **高危权限与原生组件**：`BIND_ACCESSIBILITY_SERVICE`（无障碍服务 `FocusService`）、`SYSTEM_ALERT_WINDOW`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED`；内置 `libdpt.so` 加壳解密器、`libface_detector_v2_jni.so` 与 `libimage_processing_util_jni.so` 人脸识别及图像处理库、`models_bundled` 人脸模型，以及 `libgod`、`libASDFGHJ` 伴生库
  * **样本哈希**：SHA-256 `e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0`
  * **关联归档与本地路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒越南国家电子税务分发）

* **行为序列与强迫交互**：
  1. 攻击者面向越南纳税人与银行用户，将恶意安装包伪装为越南国家税务总局官方电子税务应用 `THUẾ ĐIỆN TỬ`（图标为红底黄星徽标样式）进行侧载分发，并补齐 GoldDigger 团伙在东南亚多国仿冒政务税务（越南 `THUẾ ĐIỆN TỬ`、印尼 `M-Pajak` / `CORETAX`、泰国 `Digital Pension`、菲律宾 `eGOVph`）的攻击链条。
  2. 应用以随机生成包名 `com.dgzk.nrfy.hxn.ikl` 安装至设备后，在桌面应用抽屉呈现 `THUẾ ĐIỆN TỬ` 图标。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与税务品牌伪装标签】**
> * `"THUẾ ĐIỆN TỬ"`（电子税务）

![阶段 1 实景（本样本实采）：应用抽屉中的仿冒“THUẾ ĐI...”图标与冷启动探测轨迹（画面实景：首两帧为桌面壁纸，第 3–8 帧展开应用抽屉图标网格，可见红底图标“THUẾ ĐI...”，其余记录静态跳转探针指向 CheckPermissionActivity、TransplentPermissionActivity 与 ui.SplashActivity）](../../../../assets/samples/android/e5bf54c84500_utg_storyboard.png)

#### 阶段 2：冷启动加壳解密与透明中转引导

* **行为序列与强迫交互**：
  1. 用户点击桌面 `THUẾ ĐIỆN TỬ` 图标拉起 `...ui.SplashActivity` 时，进程由壳入口 `com.nashsiqiu.shell.ProxyApplication#attachBaseContext` 接管，读取 `assets/app_name`（指向真实应用类 `c8754fc4...c0ac2d3f...App`）并调用 `JniBridge.loadShellLibs` / `ia()` / `cbde()` 加载 `libdpt.so`，从 `assets/OoooooOooo`（约 2.9 MB 加密载荷）在内存中解密释放真实业务 DEX。
  2. 按 Manifest 声明的界面流转链路，应用从 `SplashActivity` 依次流转至仿冒税务登录/业务页（`...ui.LoginActivity` 与同名混淆入口 `ngodanao.fdsnofdno.fdsnso.LoginActivity`），随后进入权限检查页 `...ui.CheckPermissionActivity`。
  3. 用户点击授权确认后，应用拉起具备 `noHistory` 与 `excludeFromRecents` 属性的透明中转页 `...ui.TransplentPermissionActivity` 静默跳转系统设置，避免在最近任务栏留下引导痕迹。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 因真实业务字节码经 `libdpt.so` 加密存放于 `assets/OoooooOooo` 内，静态层面未直接还原 `LoginActivity` 与 `CheckPermissionActivity` 的明文引导弹窗文本；结合组件声明与同家族机制，应用以电子税务登录与兼容/权限校验为名引导用户进入权限开启流程。

#### 阶段 3：端内强迫交互与无描述无障碍授权

* **行为序列与强迫交互**：
  1. 透明中转页跳转至系统「无障碍 → 已下载的服务」列表后，目标服务 `FocusService` 在列表中显示的名称为与桌面应用完全相同的 `THUẾ ĐIỆN TỬ`。
  2. 该服务的 `android:description` 字段被刻意留空，系统无障碍设置列表不向用户展示任何读屏或模拟操作用途说明，同时 `touch_accessibility_service_config.xml` 中 `isAccessibilityTool` 未作如实声明，借助官方政务名称降低用户防备。
  3. 若用户未完成授权即返回，应用通过 `...ui.CheckPermissionActivity` 与等待检测页 `...ui.WaitCheckActivity` 在 `onResume` 阶段复查开关状态，并配合 `RemoteService`（action `com.action.myapp.need.switch`）及 `asd.kkdaemon` / `asd.kkalive` 进程守护组件维持后台常驻与重拉循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务列表项显示名称】**
> * `"THUẾ ĐIỆN TỬ"`（电子税务；`android:description` 字段完全为空，无任何用途披露）

#### 阶段 4：窃密、人脸核验采集与网银覆盖收割

* **行为序列与强迫交互**：
  1. 获权后，`FocusService` 结合 `SYSTEM_ALERT_WINDOW` 悬浮窗、`QUERY_ALL_PACKAGES` 应用列表枚举及 `READ_SMS` / `RECEIVE_SMS` / `SEND_SMS` 权限，在后台监测越南本地银行及支付应用切前台，并在加密载荷控制下动态压栈全屏覆盖层窃取网银登录凭据与银行卡敏感信息，同时截获短信 OTP 验证码。
  2. 样本同时声明 `CAMERA`、`RECORD_AUDIO` 与 `BIND_DEVICE_ADMIN` 权限，声明 `...record.DisplayService`、`CameraService`、`AudioService`、`LiveKitService` 等音视频/录屏服务，并携带 `libface_detector_v2_jni` 与 `libimage_processing_util_jni` 人脸及图像处理 JNI 库与 `models_bundled` 人脸模型，具备采集受害者人脸自拍视频以绕过东南亚银行生物特征活体校验的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体覆盖层网页明文话术（覆盖层及服务逻辑位于加密载荷内）。

![阶段 4 实景（同序列机制参照）：银行卡信息 WebView 覆盖层实景参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，属移动网银覆盖层木马常用的二阶段卡密核验采集页面样式）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **DPT 加壳与内存解密链**：包内未加密的 `classes.dex` 仅包含 `com.nashsiqiu.shell.*` 与 `com.nash.dpt.MainActivity` 共 6–7 个壳类；`<application>` 被 `com.nashsiqiu.shell.ProxyApplication` 及 `ProxyComponentFactory` 接管，`attachBaseContext` 读取明文 `assets/app_name` 并调用 `com.nashsiqiu.shell.JniBridge`（`loadShellLibs` / `ia()` / `cbde()`）加载 `assets/vwwwwwvwww/arm64/libdpt.so`，从 `assets/OoooooOooo`（约 2.9 MB 非标准 DEX 魔数载荷）解密还原核心业务代码。
* **Manifest 节点污染与入口混淆**：`AndroidManifest.xml` 各节点被注入畸形伪造属性（如 `________activity____android_name="false"`、`________manifest____android_name="false"`）干扰 AXML 解析；同时声明同名双套 `LoginActivity`（`ngodanao.fdsnofdno.fdsnso.LoginActivity` 与 `...ui.LoginActivity`）以及透明、无历史记录、排除最近任务的 `TransplentPermissionActivity`（`launchMode=2`、`noHistory="true"`、`excludeFromRecents="true"`、`exported="false"`）。
* **无障碍与自拍采集底层配置**：
  * 无障碍服务声明：`<service android:name="c8754fc4488ae4a67b20b3da743fb3062.cd258ff1093dd4f80a4274494ce4c66c6.c0ac2d3faa6774c83994ee667006450ef.service.FocusService" android:label="@7F100079" android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">`，指向 `kotlin/annotation/touch_accessibility_service_config.xml`，全局通配监听窗口且 `android:description` 为空。
  * 原生库清单：除 `libdpt.so` 外，包含 `libface_detector_v2_jni`、`libimage_processing_util_jni`、`libgod`、`libASDFGHJ` 与 `assets/models_bundled` 人脸模型资源，支撑生物核验视频流与自拍采集。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`
  * 完整 SHA-256：`e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0`
  * 本地归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_e5bf54c845007cd902c4523bd24c0089662d0bd041ac736bfdf870162ab097b0.apk`
