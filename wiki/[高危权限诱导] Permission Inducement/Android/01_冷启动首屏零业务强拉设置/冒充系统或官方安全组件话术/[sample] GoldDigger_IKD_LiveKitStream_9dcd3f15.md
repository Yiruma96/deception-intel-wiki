# [sample] GoldDigger伪装印尼电子身份证IKD并结合LiveKit实时推流窃密样本（9dcd3f15）

* **攻击类型**：Android 移动银行木马（Mobile Banking Trojan，`GoldDigger` 家族）· 仿冒印尼官方电子身份证应用，结合 DPT 加壳隐藏载荷、伪造 `isAccessibilityTool="true"` 压制 Android 13+ 系统警告、透明权限页诱导授权及后台音视频/屏幕采集与网银凭据覆盖窃密。
* **活跃时间与地区**：2025 年（捕获自 `MalwareBazaar_2022_2026` 样本池）· 针对印度尼西亚政务与移动金融用户（原档案及实样记录未披露该单包具体感染规模与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`GoldDigger`
  * **伪装应用与桌面名**：`Identitas Kependudukan Digital`（冒充印尼政府官方数字人口身份应用 IKD）
  * **包名**：`com.udadwn.dnfenu.jjmck.dismo`
  * **无障碍服务组件与列表显示名**：服务类名 `cb310a0da268140999ff21e12d8f2afef.c67f205dae8ec47999791d07a0b0def2d.c015e6446b3c348d695474a9ef074f2c6.service.FocusService`；系统无障碍列表服务名及描述均为 `Identitas Kependudukan Digital`
  * **核心伪装与业务组件**：`SplashActivity`、`CheckPermissionActivity`、`TransplentPermissionActivity`、`ActivationActivity`、`WaitCheckActivity`、`LoginActivity`、`FaceActivity`、`UploadIDPhotosActivity`、`SettingSafePwdActivity`；后台采集服务 `record.ScreenRecordService`、`record.CameraService`、`record.AudioService`、`record.DisplayService`、`record.LiveKitService`；守护组件 `asd.kkalive.com.daemon.*`（`DaemonService`、`PowerService`、`OnePxActivity`、`ScheduledService`）；入口别名 `AliasActivity`、`AliasGoogleActivity`、`AliasTmpActivity`
  * **加壳与解密载体**：`com.nashsiqiu.shell.ProxyApplication`、`JniBridge`、`ProxyComponentFactory`、加密载荷 `assets/OoooooOooo`、`assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so`、`assets/app_name`、`assets/app_acf`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **SHA-256**：`9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b`（`18,089,669` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_9dcd3f15b7212de5.apk`；本地实样实体 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__9dcd3f15b7.apk`；本地真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__9dcd3f15b7`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒政务身份应用投放与冷启动加壳装载

* **行为序列与强迫交互**：
  1. 样本以印尼官方电子身份证应用「Identitas Kependudukan Digital」名称与官方徽章风格图标诱导受害者侧载安装，底层采用随机化包名 `com.udadwn.dnfenu.jjmck.dismo` 并预置多个入口别名（`AliasActivity`、`AliasGoogleActivity`、`AliasTmpActivity`）。
  2. 用户点击桌面图标冷启动后，`ProxyApplication` 在 `Application.onCreate` 阶段优先调用 `libdpt.so` 解密装载 `assets/OoooooOooo` 中的二阶段载荷，随后进入 `SplashActivity`。在真机测试环境中，多次点击桌面图标及通过静态探针拉起 `CheckPermissionActivity`、混淆名 Activity 与 `TransplentPermissionActivity` 时，画面仍停留于启动器应用抽屉，未触发后续交互弹窗。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与系统清单标识（`resources.arsc` 实测）】**
> * 应用展示名称：`"Identitas Kependudukan Digital"`（印尼官方“数字人口身份”应用名）

![阶段 1 实景（本机实拍）：本样本（9dcd3f15b721）真机 8 帧 UTG 实测画面，展示应用抽屉中的 Identitas Kependudukan Digital 图标及探针拉起 CheckPermissionActivity、混淆 Activity 与 TransplentPermissionActivity 时界面仍停留于启动器的反沙箱/未触发状态](../../../../assets/samples/android/9dcd3f15b721_utg_storyboard.png)

#### 阶段 2：多权限核查、透明承接页与伪造 `isAccessibilityTool` 诱导开启无障碍

* **行为序列与强迫交互**：
  1. 根据 `AndroidManifest.xml` 组件骨架，二阶段载荷解密后由 `CheckPermissionActivity` 依次核查通讯录、短信、相机、录音、悬浮窗及无障碍权限状态。
  2. 引导用户跳转系统无障碍设置页（`Settings.ACTION_ACCESSIBILITY_SETTINGS`）后，应用在无障碍服务 `FocusService` 的配置文件 `res/values/arrays.xml/touch_accessibility_service_config.xml` 中将 `android:label` 与 `android:description` 均伪装为 `"Identitas Kependudukan Digital"`，并显式声明 `android:isAccessibilityTool="true"`，借合法辅助工具标记规避 Android 13+ 系统隐私风险警告与受限设置二次拦截。
  3. 同时声明 `SYSTEM_ALERT_WINDOW` / `SYSTEM_OVERLAY_WINDOW` 权限与透明无痕组件 `TransplentPermissionActivity`，在系统设置页返回或切换时提供透明承接与叠层引导条件（具体跳转触发与弹窗文案封装于加密载荷 `assets/OoooooOooo` 内，静态不可读取）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与预筛资源实测字串】**
> * 无障碍服务名与说明（`resources.arsc`）：`"Identitas Kependudukan Digital"` / `"Accessibility service description"`（无障碍服务说明）
> * 预筛权限拒绝提示字串（位于壳/加密资源上下文）：「获取权限失败，继续保存图片」 / 「获取系统相机权限被拒绝」 / 「获取系统录音权限被拒绝」

#### 阶段 3：假政务激活审核与证件/人脸生物特征采集

* **行为序列与强迫交互**：
  1. `AndroidManifest.xml` 揭示无障碍授权或前置权限流程完成后，组件链继续向 `ActivationActivity`、`WaitCheckActivity`、`LoginActivity`、`UploadIDPhotosActivity`、`FaceActivity` 与 `SettingSafePwdActivity` 推进。
  2. 该组组件对应“等待激活审核—登录—上传身份证照片—人脸采集—设置安全密码”的仿冒政务身份核验流程，诱使受害者主动提交证件照、人脸生物特征与个人口令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（相关 UI 文案位于加密资产 `assets/OoooooOooo` 内，静态不可读取）。

#### 阶段 4：网银覆盖层凭据窃取与后台音视频/录屏流式监控

* **行为序列与强迫交互**：
  1. 样本声明全局通配的无障碍服务 `FocusService`（未限定 `packageNames`，具备 `canRetrieveWindowContent=true` 与 `canPerformGestures=true`），结合设备管理器（`BIND_DEVICE_ADMIN`）、短信读写（`READ_SMS`、`SEND_SMS`）、应用列表读取（`QUERY_ALL_PACKAGES`）与驻留守护服务（`asd.kkalive.com.daemon.*`、`OnePxActivity`、`ScheduledService`），具备监测目标金融应用切前台并窃取凭据及拦截短信验证码的能力；静态字符串筛查亦命中 `login` 与 `cvv` 等凭据界面线索。
  2. 同时 Manifest 注册 `record.ScreenRecordService`、`record.DisplayService`、`record.CameraService`、`record.AudioService` 与 `record.LiveKitService` 服务链，具备调用实时音视频框架 LiveKit 回传屏幕画面、麦克风音频与摄像头视频流的结构能力（注：因受 `libdpt` 壳保护且本地提取清单元未完整展开全部二阶段库与 HTML 资产，运行期具体覆盖层注入与 LiveKit 外联行为需动态解壳后进一步实测闭环）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地静态扫描在字符串层命中 `login`、`cvv` 凭据相关提示词）。

![阶段 4 实景（同行为序列机制参照）：移动木马监测目标应用切前台后压栈的全屏 WebView 登录表单机制参照（图示为另一样本的 "Hey, Login Now" / "Employee ID" 输入框与 "Next"、"Forgot password?" 界面流转）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列机制参照）：串联二阶段银行卡信息核验 WebView 覆盖层参照（白底网页展示 "Enter card details" 标题、卡组织标识、"Card number" 输入框与蓝色 "Continue" 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **DPT Shell 加壳与组件工厂劫持**：
   * 样本 `classes.dex`（`5.2 MB`）仅保留 6 个壳桩类：`com.nashsiqiu.shell.ProxyApplication`、`JniBridge`、`ProxyComponentFactory`、`a.a`、`b.a` 及 `com.nash.dpt.MainActivity` 桩，无障碍服务及业务代码在明文 DEX 中零命中。
   * 真实代码封装于自定义加密资产 `assets/OoooooOooo`（`2.5 MB`，魔数 `01 00 02 00`，高熵密文），由 `assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so` 在运行期解密加载；`assets/app_name` 存放动态 `Application` 类名 `cb310a0d….App`，`assets/app_acf` 劫持 `androidx.core.app.CoreComponentFactory`。
2. **三段 32 位哈希类名混淆与多别名伪装**：
   * 业务包名及类名统一混淆为三段 32 位十六进制字符串（`cb310a0d…`、`c67f205d…`、`c015e644…`），与外层随机包名 `com.udadwn.dnfenu.jjmck.dismo` 及品牌名彻底脱钩。
   * 配置多个 `activity-alias`（`AliasActivity`、`AliasGoogleActivity`、`AliasTmpActivity`）以切换桌面入口与图标伪装，并附带 `asd.kkalive.com.daemon.*` 保活守护进程。
3. **无障碍配置属性滥用与静态分析边界**：
   * `res/values/arrays.xml/touch_accessibility_service_config.xml` 声明 `isAccessibilityTool="true"`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canRequestEnhancedWebAccessibility` 且监听范围全局通配。
   * **分析边界说明**：在无动态解壳条件下，Manifest 权限、组件名称、无障碍配置及部分资源串（含 `login`/`cvv` 线索）静态可读；二阶段引导弹窗文案、WebView 注入页面及 LiveKit 具体推流参数位于加密载荷 `assets/OoooooOooo` 内，尚待运行期解壳捕包补证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原档案未附外部网页报道 URL（本档案依据 `MalwareBazaar_2022_2026` 样本池入库样本静态逆向、本地真机 UTG 实测及既有事件档案整理）。
* **真实下载样本**：
  * **样本实体（`GoldDigger` · `Identitas Kependudukan Digital`）**：
    * 完整 SHA-256：`9dcd3f15b7212de5b1163404fee57ea292abd0bb5992c7ba2b054fe384a2b93b`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/GoldDigger_9dcd3f15b7212de5.apk`
    * 本地实样实体与实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\GoldDigger__9dcd3f15b7.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\GoldDigger__9dcd3f15b7`
