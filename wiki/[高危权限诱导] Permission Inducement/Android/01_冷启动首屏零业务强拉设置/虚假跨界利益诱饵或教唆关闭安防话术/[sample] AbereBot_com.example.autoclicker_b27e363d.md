# [sample] AbereBot（com.example.autoclicker / b27e363d）冷启动反代理与零铺垫裸跳系统无障碍叠加双 Toast 催权样本剖析

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（冷启动零铺垫直跳设置 + 跨页系统 Toast 催权 + 自动点击授权 + 银行钓鱼覆盖层窃密）
* **活跃时间与地区**：MalwareBazaar 2022 收录实测样本（本机分析日期 2026-12-06）· 地区化银行注入包按设备 Locale 动态下发，具体受害区域与感染量未在单包档案中披露
* **涉事软件与样本**：伪装桌面应用名 `Flash Player`（包名 `com.example.autoclicker`，`targetSdk=28`）；家族 `AbereBot`（`Escobar` 演进前体）；无障碍服务类 `com.example.autoclicker.AccessibilityService`（伪造配置页锚点 `com.example.android.accessibility.ServiceSettingsActivity`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`RECEIVE_SMS`（共声明 9 项权限）；SHA-256 `b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AbereBot_b27e363d2365ea2c.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用安装伪装与冷启动反代理检测

* **行为序列与强迫交互**：
  1. 样本以已淘汰的 `Flash Player` 为桌面与系统列表显示名，搭配无关占位包名 `com.example.autoclicker`，诱使受害者误以为需要启用该组件才能正常播放或运行应用。
  2. 用户首次点击图标启动后，`MainActivity#onCreate` 不加载任何业务界面布局（未调用 `setContentView`），而是先读取系统属性 `http.proxyHost` 与 `http.proxyPort` 执行反分析检测。
  3. 若命中分析代理环境，进程立即调用 `finishAndRemoveTask()` 静默销毁自身任务，不再进入后续无障碍诱导流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（冷启动为空布局界面）。

#### 阶段 2：零铺垫裸跳系统无障碍列表与双连发 Toast 跨页催权

* **行为序列与强迫交互**：
  1. 未检测到代理时，`MainActivity#onCreate` 读取 `Settings.Secure.enabled_accessibility_services` 校验自身无障碍服务是否已开启。
  2. 检测到未授权后，跳过一切应用内说明页、引导对话框与取消选项，直接调用 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 将受害者强制切换至系统「无障碍」总设置列表页（`com.android.settings/Settings$AccessibilitySettingsActivity`）。
  3. 紧随跳转语句连续触发两条系统级 `Toast`，在系统设置页底部叠加显示催权提示条，引导受害者在 `DOWNLOADED APPS` 栏目中寻找并点开处于关闭状态的 `Flash Player` 条目。
* **真实诱骗原话 / 界面文案**：

> **【跨页系统 Toast 连续催权文案（源码明文拼接）】**
> * `"Please enable Flash Player!"`（请启用 Flash Player！）

![阶段 2 实景（本机实拍）：系统无障碍列表页顶部显示已下载应用 Flash Player (Off)，底部正叠加恶意应用投射的 Toast 催权提示 Please enable Flash Player!](../../../../assets/samples/android/b27e363d2365_raw_frame.png)

#### 阶段 3：模糊服务描述掩盖与系统全权授权弹窗交互

* **行为序列与强迫交互**：
  1. 受害者点击列表中的 `Flash Player` 进入服务详情页后，页面显示 `Use Flash Player` 开关、快捷方式选项以及来自 `res/xml/accessibility_service_config.xml` 的服务说明文案。
  2. 该服务配置刻意回避任何辅助功能或读屏场景说明，仅将高危全权控制描述为「让应用正常运行」，企图降低受害者面对系统警告弹窗时的戒备。
  3. 打开 `Use Flash Player` 开关后，系统弹出无障碍完全控制警告框（提示可查看并控制屏幕、查看并执行操作，底部含 `Allow` 与 `Deny` 按钮）。
  4. 真机实测中若用户点击 `Deny` 拒权并返回，应用在 `+2.0s` / `+10.5s` 时停留在空白主界面且不崩溃；但只要用户再次打开应用或被 `AlarmReceiver` 每小时定时唤醒，便会立即重复「裸跳无障碍设置 + 双连发 Toast」流程，不提供合法降级或跳过路径。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述文案（`strings.xml#L30-L31`）】**
> * `"Please allow the app to make it working right."`（请允许该应用以使其正常运行。）
>
> **【系统无障碍全权警告弹窗实录（真机 UTG 实采）】**
> * `"Allow Flash Player to have full control of your device?"`（允许 Flash Player 完全控制您的设备吗？）

![阶段 3 实景（本机实拍）：真机 UTG 7 帧全链路实采，依次记录裸跳无障碍列表与 Toast 催权、+0.8s/+2.0s 驻留、Flash Player 服务详情页、全权控制警告弹窗及拒权后返回黑屏主界面](../../../../assets/samples/android/b27e363d2365_utg_storyboard.png)

#### 阶段 4：自动点击提权、银行覆盖层注入与防卸载阻断

* **行为序列与强迫交互**：
  1. 一旦受害者点击 `Allow`，`AccessibilityService#onServiceConnected` 立即反向拉起 `MainActivity`。
  2. 恶意服务随后遍历系统权限弹窗中的混淆资源 ID，自动点击 `ALLOW` 按钮以静默获取 `READ_CONTACTS`、`RECEIVE_SMS` 等核心窃密权限。
  3. 样本从远端下载与设备地区匹配的 `<locale>.zip` 银行钓鱼 HTML 注入包并解压至 `.injections/` 目录，在目标银行应用前台运行时覆盖弹出钓鱼登录页窃取凭据与短信验证码，同时借助无障碍服务持续拦截系统卸载页面以维持驻留。
* **真实诱骗原话 / 界面文案**：原文未披露银行覆盖层 HTML 具体钓鱼文案。

---

### 真实样本静态逆向与代码对抗特征

* **容器与明文可读性**：未加壳标准 APK，仅含 1 个未加密 DEX 文件（共 `1,616,384` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 9 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`READ_CONTACTS`、`RECEIVE_SMS`。
* **反分析与裸跳控制流**：
  * `com.example.autoclicker.MainActivity#onCreate` 无 `setContentView` 布局调用，启动即读取 `System.getProperty("http.proxyHost")` 与 `"http.proxyPort"`，命中即调用 `finishAndRemoveTask()` 退出。
  * 通过读取 `Settings.Secure.enabled_accessibility_services` 判定权限状态，未开启则直接 `startActivity(Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 并连发两次 `Toast`（`"Please enable " + getString(0x7f0e001c) + "!"`）。
  * 配合 `AlarmReceiver` 每小时周期唤醒，强制重复引导至无障碍授权流程。
* **无障碍 XML 配置与伪造锚点**：
  * 服务类 `com.example.autoclicker.AccessibilityService` 读取 `res/xml/accessibility_service_config.xml`，能力位配置为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配。
  * `android:settingsActivity` 指向虚构官方示例类名 `com.example.android.accessibility.ServiceSettingsActivity`。
* **自动授权与注入目录**：获权后在 `AccessibilityService#onServiceConnected` 中拉起 `MainActivity`，自动检索系统权限确认按钮并点击，远端拉取 `<locale>.zip` 落地至 `.injections/` 目录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地样本库单包实测逆向归档）
* **真实下载样本**：
  * `AbereBot` APK（SHA-256：`b27e363d2365ea2cc02ce83fd92f62d0035b676b1a5b6d0a4ae91b07840fc4f9`）：
    * 样本总库归档：[AbereBot_b27e363d2365ea2c.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/AbereBot_b27e363d2365ea2c.apk)
    * 原始样本文件：[AbereBot__b27e363d23.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/AbereBot__b27e363d23.apk)
    * 真机 UTG 实测目录：[AbereBot__b27e363d23](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/AbereBot__b27e363d23)
