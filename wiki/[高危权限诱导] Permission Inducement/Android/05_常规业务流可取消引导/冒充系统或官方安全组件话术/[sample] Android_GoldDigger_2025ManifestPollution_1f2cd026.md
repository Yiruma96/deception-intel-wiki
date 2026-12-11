# [sample] Android GoldDigger 仿冒菲律宾政务平台 eGOVph 银行木马样本（1f2cd026：Manifest 属性污染与 DPT 壳多模态窃密）

* **攻击类型**：Android 银行覆盖层木马、政务 App 仿冒与无障碍服务滥用（`GoldDigger-GoldFactory` 家族 · 仿冒菲律宾数字政务平台 `eGOVph` + DPT Shell 整体加壳 + 透明无痕代理诱导无障碍与录屏摄麦/证件人脸窃密）
* **活跃时间与地区**：2025 年 · 外壳仿冒菲律宾官方数字政务平台 `eGOVph`，内部资源提示串含简繁体中文及伪造“ssoconnect 安全系统 / 社会保障办公室”话术，同时残留 `com.phkjscam.*` 仿冒模板包名（本档案为单体在野 APK 逆向与真机测试实样，原文未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`eGOVph`（仿冒菲律宾官方数字政务平台，内部引导文案则宣称“ssoconnect 安全系统”与“社会保障办公室”）
  * 包名与基础信息：`com.jrsx.dkeczy.okgpu.jie`（`targetSdkVersion` 32，体积 `17,491,665` 字节，采用 DPT Shell 整体加壳，含 `assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so`）
  * 恶意家族：`GoldDigger-GoldFactory`
  * 签名证书主体：`META-INF/F238A436.RSA`（证书主题 `Common Name: Th, Organizational Unit: f238a43607d64834b84e8d4c69bd814c, Organization: f238a43607d64834b84e8d4c69bd814c, Locality: f238a43607d64834b84e8d4c69bd814c`）
  * 无障碍服务组件：`ca9cf3f10446c430fbe61cf6de820068e.c73c7f0993a3c44bd88b29326e7a71647.cb539d474c5d74221b5e31468c590443a.service.FocusService`（`android:label="@7F10007B"` 与 `android:description` 均为 `eGOVph`，配置文件 `res/xml/touch_accessibility_service_config.xml` 声明 `canRetrieveWindowContent=true`、`canPerformGestures=true`、`isAccessibilityTool=true`，全局通配监听）
  * 高危权限与组件：`AndroidManifest.xml` 声明 49 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS`；壳外资源及字节串命中 `login`、`cvv`，包内无静态内置 HTML 覆盖文件
  * 样本哈希与本地归档：`SHA-256: 1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_1f2cd0269f8cde9f.apk`；原样本路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__1f2cd0269f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：政务平台 `eGOVph` 伪装投放与冷启动激活验证

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为菲律宾官方数字政务应用 `eGOVph`（包名 `com.jrsx.dkeczy.okgpu.jie`）诱骗用户侧载安装。
  2. 用户点击桌面图标冷启动入口 `...ui.SplashActivity`（`MAIN/LAUNCHER`、竖屏锁定）后，DPT Shell 壳入口 `com.nashsiqiu.shell.ProxyApplication` 与 `libdpt.so` 在运行期解密装载真正的业务 DEX。
  3. 随后流程进入 `...ui.ActivationActivity` 与 `...ui.LoginActivity`（包内同时残留 `com.phkjscam.activity.LoginActivity` 与 `RegisterFirst2Activity`），要求用户输入激活码并设置 6 位登录密码完成“首次验证”，并结合“社会保障办公室需要内部身份验证”话术制造政务合规压力（界面未见跳过入口）。
* **真实诱骗原话 / 界面文案**：

> **【激活与伪政府身份验证文案（`resources.arsc` 明文字符串）】**
> * 「请激活软件进行首次验证。」
> * 「请设置登录密码。」
> * 「请设置六位登录密码」
> * 「根据社会保障办公室规定 需要内部身份验证 设置日期和时间」

![阶段 1 实景（本样本实采）：真机 UTG 8 帧流转实录，第 3 帧应用抽屉可见伪装图标“eGOVph”，第 4-8 帧在桌面全局搜索框输入“sso”并尝试静态拉起 SplashActivity / CheckPermissionActivity / TransplentPermissionActivity（受 DPT 加壳保护及启动前序流转限制，未直接弹出权限框）](../../../../assets/samples/android/1f2cd0269f8c_utg_storyboard.png)

#### 阶段 2：权限清单页诱导与直跳系统/OEM 无障碍设置

* **行为序列与强迫交互**：
  1. 激活或登录后跳转至权限检查清单页 `...ui.CheckPermissionActivity`，逐项核验无障碍、屏幕录制、悬浮窗、短信等权限状态，以“如果没有开启权限 会影响部分功能的正常使用。”施压，并提示「检查权限 请不要触摸手机屏幕。」为后续自动化读取与点击做准备。
  2. 界面将系统无障碍服务包装为“ssoconnect 安全系统”的“辅助功能模式”，以编号步骤指导用户点击“请求可访问权限”/“请单击以启用辅助功能。”，随后跳转系统 `Settings.ACTION_ACCESSIBILITY_SETTINGS`，并硬编码针对三星等厂商的 OEM 无障碍子页面 `com.samsung.accessibility.core.winset.activity.subsettings`（另含 `com.oppo.launcher:id/btn_negative` 自动化点击线索）。
  3. 系统无障碍列表中服务 `FocusService` 的 `android:label` 与 `android:description` 均直接显示为 `eGOVph`，抹除权限用途说明，且 `touch_accessibility_service_config.xml` 声明 `isAccessibilityTool="true"` 以图隐藏系统高危隐私警告。
* **真实诱骗原话 / 界面文案**：

> **【`CheckPermissionActivity` 权限检查与无障碍引导文案（`resources.arsc` 明文字符串）】**
> * 「请求可访问权限」
> * 「请求屏幕录制权限」
> * 「如果没有开启权限 会影响部分功能的正常使用。」
> * 「检查权限 请不要触摸手机屏幕。」
> * 「1. 给出“ssoconnect 安全系统“辅助功能”辅助功能模式“启用访问”」
> * 「请单击以启用辅助功能。」
>
> **【系统无障碍列表展示名称与说明】**
> * 「eGOVph」（服务 `label` 与 `description` 均显示应用名，无功能说明）

#### 阶段 3：透明无痕代理、拒权循环校验与手动开权教学

* **行为序列与强迫交互**：
  1. 发起运行时权限请求时，木马压入透明无痕代理 `...ui.TransplentPermissionActivity`（配置 `Transplent` 透明主题、`noHistory=true`、`excludeFromRecents=true`、`launchMode="singleTask"`），避免在最近任务栏暴露独立权限窗口。
  2. 样本同时申请 `SYSTEM_ALERT_WINDOW` / `SYSTEM_OVERLAY_WINDOW` 悬浮窗权限并内置 `layout_float_window` 与 `round_float_bg` 资源，用于在设置页之上叠加引导提示（若未获悬浮窗权限则弹出「没有覆盖层权限」提示）。
  3. 当用户先前拒绝授权导致系统不再弹出权限请求框时，页面给出简体与繁体两套手把手教学文案，指导用户进入『设置 → 应用程序 → 当前App → 权限』手动勾选允许；当用户从系统无障碍设置返回时，应用交叉校验系统 `AccessibilityManager` 状态与应用内无状态服务对象（日志串 `系统检测无障碍是否开启: %s,app内无状态服务对象是否允许: %s` / `开启失败,reason:%s`），未开启即判定失败并循环拉回引导/设置页，无任何跳过或降级出口。
* **真实诱骗原话 / 界面文案**：

> **【拒权后分步手动开权教学（`resources.arsc` 明文字符串，含简体与繁体两版）】**
> * 「1.取得权限失败，无法执行操作。
> 2.若因先前拒绝了权限授予，而没有出现权限请求画面，请『设置 → 应用程序 → 当前App → 权限』，将「%s」勾选允许。」
>
> **【悬浮窗权限缺失提示】**
> * 「没有覆盖层权限」

#### 阶段 4：获权后开启“黑屏助手”、录屏摄麦、证件人脸及网银卡密窃密

* **行为序列与强迫交互**：
  1. `FocusService` 启用后，木马持续监控无障碍在线状态（若被关闭则上报 `发送黑屏助手数据时检测到无障碍状态为false`），并在接到远端指令（如第 `27` 号指令）时启动 `RemoteService`（action `com.action.myapp.need.switch`）、`ScreenRecordService` 及 `record.DisplayService` / `CameraService` / `AudioService` / `LiveKitService` 采集“黑屏助手”控制数据、屏幕画面及音视频流。
  2. 随后流程进一步触发 `UploadIDPhotosActivity` 与 `FaceActivity`，提示受害者上传身份证照片并完成人脸框对准采集；同时依托 `FocusService` 与 `SYSTEM_ALERT_WINDOW` 结合 `login`、`cvv` 等凭据表单能力窃取网银登录口令、银行卡信息及拦截短信（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`）与通讯录（`READ_CONTACTS`）。
* **真实诱骗原话 / 界面文案**：

> **【证件与人脸活体采集提示（`resources.arsc` 明文字符串）】**
> * 「请求屏幕录制权限」
> * 「请上传身份证照片」
> * 「请将您的脸放入框内」
>
> **【远端指令与无障碍状态监控日志串】**
> * 「客户端收到27指令开始获取黑屏助手数据,检测到无障碍状态为：%s」
> * 「发送黑屏助手数据时检测到无障碍状态为false」

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造登录表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应结合 login/cvv 字段的银行卡信息窃取形态）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **DPT Shell 整体加壳与静态可见边界**：
  * `classes.dex` 与 `assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so` 均命中 DPT Shell 保护（`arm64` 变体含 `syscall` 级 `anti_hook`），应用入口被替换为 `com.nashsiqiu.shell.ProxyApplication` 与 `ProxyComponentFactory`，visible DEX 仅剩 `com.nash.dpt.MainActivity` 与 `JniBridge` 壳桩。`FocusService`、`CheckPermissionActivity`、`TransplentPermissionActivity` 的方法实现均加密存放，需运行期由 `libdpt.so` 动态解密加载；静态层可完整观测到 `AndroidManifest.xml` 组件/权限声明、`resources.arsc` 明文提示串与 `res/xml/touch_accessibility_service_config.xml` 配置。
* **二进制 Manifest 属性污染与资源打散**：
  * 在二进制 XML 中注入畸形污染属性名（如 `________manifest____android_name=false`、`________application____android_name=false`）干扰常规 AXML 解析器；业务组件包名采用三段长十六进制哈希（`ca9cf3f1...c73c7f09...cb539d47...` 与 `c9573131...` 双套壳命名），且字符串资源被重命名打散（`res/values/strings.xml/xxx.xml` 形式）以阻断按资源键名的定位；同时 Manifest 中仍残留 `com.phkjscam.activity.LoginActivity` 仿冒模板包名与 `CN=Th` 团伙签名模板（`META-INF/F238A436.RSA`）。
* **核心代码与配置锚点**：
  * `AndroidManifest.xml`：`FocusService`（`label=@7F10007B`、`BIND_ACCESSIBILITY_SERVICE`、`meta-data @7F13000F`）、`SplashActivity`、`ActivationActivity`、`LoginActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity`、`UploadIDPhotosActivity`、`FaceActivity`、`record.*`、`ScreenRecordService`、`RemoteService`（`com.action.myapp.need.switch`）。
  * `res/xml/touch_accessibility_service_config.xml`、`assets/app_name`（指向 `ca9cf3f1….App`）、`assets/vwwwwwvwww/*/libdpt.so`。
  * `resources.arsc`：包含 `"ssoconnect 安全系统"`、`"com.samsung.accessibility.core.winset.activity.subsettings"`、`"com.oppo.launcher:id/btn_negative"`、`"请激活软件进行首次验证。"` 等明文引导及控制串。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 关联事件档案：[[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] GoldDigger与GoldFactory印尼税务CORETAX及M-Pajak木马滥用不可见Unicode别名窃密.md)
* **真实下载样本**：
  * 来源池：`MalwareBazaar_2022_2026`
  * `SHA-256: 1f2cd0269f8cde9f431e19bbada71cbf7cb85998b1576b3a297ad9d03ee8a904`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger-GoldFactory_1f2cd0269f8cde9f.apk`
  * 原始样本与静态审计目录：[GoldDigger__1f2cd0269f.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/GoldDigger__1f2cd0269f.apk) ｜ [静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__1f2cd0269f/静态审计报告.md)
