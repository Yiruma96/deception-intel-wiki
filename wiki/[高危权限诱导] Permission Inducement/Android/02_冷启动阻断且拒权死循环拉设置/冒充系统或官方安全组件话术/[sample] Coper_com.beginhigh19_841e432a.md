# [sample] Coper / com.beginhigh19 伪装 Chrome 诱导开启无障碍服务并循环重弹强迫交互实测样本（841e432a）

* **攻击类型**：密码框诱导 / 高危权限诱导（Android `Coper / Octo` 家族银行木马，借仿冒 `Chrome` 引导开启无障碍服务，并具备监听前台银行应用注入 WebView 覆盖层及 `MediaProjection` 屏幕窃取能力）
* **活跃时间与地区**：首次捕获 `2026-04-06 06:09:24`（实测分析日期 `2026-12-03`）· 土耳其语系导向（界面提示含土耳其语 `"Servisi etkinleştirin"` 等，原文未披露具体发案总量与涉案金额）
* **涉事软件与样本**：伪装应用名 `Chrome`；包名 `com.beginhigh19`；归属家族 `Coper / Octo`；APK 体积 `189,275` B（3 个 DEX 文件，`minSdk=21` / `targetSdk=28`）；高危权限共 26 项（含 `CALL_PHONE`、`FOREGROUND_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`）；核心组件含 `com.beginhigh19.p016j` 等 Activities 及 `com.beginhigh19.p042w` 等 Services；SHA-256 `841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_841e432a41b9_841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_841e432a41b96250.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 启动与前置 WebView 无障碍诱导

* **行为序列与强迫交互**：
  1. 样本以 `Chrome` 为应用显示名侧载安装至受害者设备，内置混淆类名 `com.beginhigh19.p016j` 等组件。
  2. 首次启动后，应用通过内置页面展示“启用无障碍服务”分步引导（要求在系统设置中找到 `Chrome` 并打开开关），同时顶部弹出高优先级通知横幅（`"Servisi etkinleştirin / Chrome"`）与底部悬浮提示条（`"Lütfen Chrome ayarını etkinleştirin"`），多通道催促受害者点击蓝色 `"Open Settings"` 按钮进入系统无障碍设置页。
* **真实诱骗原话 / 界面文案**：

> **【端内 WebView 引导页与通知横幅文案（本样本真机实采）】**
> * 顶部通知横幅：`"Servisi etkinleştirin"` / `"Chrome"`（土耳其语：“请启用服务 / Chrome”）
> * 主页面标题：`"Enable Accessibility Service"`（“启用无障碍服务”）
> * 分步操作指引：`"• Find 'Chrome'"`（“• 找到 'Chrome'”）、`"• Set switch ON"`（“• 将开关设为开启”）
> * 引导按钮：`"Open Settings"`（“打开设置”）
> * 底部提示条（Toast）：`"Lütfen Chrome ayarını etkinleştirin"`（土耳其语：“请启用 Chrome 设置”）

![阶段 1 实景（本样本真机实采）：仿冒 Chrome 展示 Enable Accessibility Service 分步引导页并叠加土耳其语通知横幅与底部提示](../../../../assets/samples/android/841e432a41b9_raw_frame.png)

#### 阶段 2：跳转系统无障碍设置与拒权后循环重弹强迫授权

* **行为序列与强迫交互**：
  1. 在真机 UTG 自动化跑测中（共 9 帧、0 截断），点击 `com.beginhigh19.p016j` 页面上的 `"Open Settings"` 后，应用跳转至 Android 系统无障碍设置列表（`DOWNLOADED APPS` 下可见状态为 `Off` 的 `Chrome`）并进一步进入 `Chrome` 无障碍服务详情页（可见 `Use Chrome`、`Chrome shortcut / Hold volume keys` 及土耳其语说明 `"Erişebilirlik Hizmetini Etkinleştirin."`）。
  2. 当测试探针在系统无障碍确认警告弹窗点击 `Deny`（拒绝）并返回后，该恶意应用在 **`+2.0s` 和 `+10.5s`** 连续检测到未获授权状态，立即在屏幕上方**再次拉起同一英文无障碍诱导对话框**（伴随持续保留的顶部通知横幅与 `"Open Settings"` 入口），通过拒权回弹持续向受害者施压直至开启权限。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页描述文案（本样本真机实采）】**
> * 服务说明文本：`"Erişebilirlik Hizmetini Etkinleştirin."`（土耳其语：“请启用无障碍服务。”）

![阶段 2 实景（本样本真机 UTG 实采）：9 帧完整记录点击 Open Settings 跳转无障碍列表、进入服务详情页及拒权返回后 +2.0s/+10.5s 反复重弹诱导窗的全过程](../../../../assets/samples/android/841e432a41b9_utg_storyboard.png)

#### 阶段 3：目标银行应用前台监测与网银/卡密凭据窃密能力面

* **行为序列与强迫交互**：
  1. 静态与字节取证显示，该样本虽未在 `AndroidManifest.xml` 中明文声明常规无障碍服务 XML 配置，但在代码层命中无障碍节点遍历与手势注入 API（`AccessibilityNodeInfo`、`dispatchGesture`）以及屏幕录制捕获 API（`MediaProjection` / `createVirtualDisplay`），同时包含 `password`、`login`、`webview`、`pin`、`overlay` 等诱骗语义字符串及短信收发（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）与通话控制（`CALL_PHONE`）权限。
  2. 结合 `Coper / Octo` 家族机制与上述代码特征，一旦获取关键权限并与远端 C2 建联，木马即具备监控前台目标应用、渲染 WebView 钓鱼登录/卡密覆盖层以及截取屏幕与短信验证码（OTP）完成盗刷的能力（注：本样本静态包内未包含预置 HTML 资产与明文 URL，具体覆盖层页面及 C2 地址需待运行期下发或解密原生载荷后获取）。
* **真实诱骗原话 / 界面文案**：本样本静态包体未内置具体钓鱼 HTML 表单与明文外联 URL，原文未披露本阶段具体动态下发话术。

---

### 真实样本静态逆向与代码对抗特征

* **精简包体与极简资源对抗**：
  * APK 体积仅 `189,275` B（约 185 KB），包含 3 个 DEX 文件，未启用 Flutter（`libapp.so=False`）或 UniApp，包内无预置 HTML 资产（`内置 WebView 资产=False`）及明文外联 URL（可能加密或由后续下发/原生层处理），属于典型的轻量化投放体。
* **混淆组件拓扑（`com.beginhigh19`）**：
  * **Activities（前 12 个）**：`com.beginhigh19.p049p`、`com.beginhigh19.p059j`、`com.beginhigh19.p059u`、`com.beginhigh19.p025p`、`com.beginhigh19.p085x`、`com.beginhigh19.p057t`、`com.beginhigh19.p079j`、`com.beginhigh19.p036n`、`com.beginhigh19.p025i`、`com.beginhigh19.p016j`（实测承载无障碍诱导界面）、`com.beginhigh19.p036o`、`com.beginhigh19.p075b`。
  * **Services（前 10 个）**：`com.beginhigh19.p042w`、`com.beginhigh19.p044i`、`com.beginhigh19.p073f`、`com.beginhigh19.p095e`、`com.beginhigh19.p041i`、`com.beginhigh19.p027d`、`com.beginhigh19.p054v`、`com.beginhigh19.p071p`、`com.beginhigh19.p025n`、`com.beginhigh19.p067x`。
* **权限与 DEX API 命中特征**：
  * **清单高危权限（共 26 项中的关键项）**：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.SEND_SMS`。
  * **DEX 敏感行为接口**：命中 `dispatchGesture`、`AccessibilityNodeInfo`、`MediaProjection` / `createVirtualDisplay`，无静态声明的 `<accessibility-service>` XML 配置文件。
  * **语义关键词命中**：`accessibility`、`update`、`password`、`pin`、`install`、`overlay`、`chrome`、`security`、`verify`、`login`、`webview`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（841e432a41b9）](https://bazaar.abuse.ch/sample/841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04)
* **真实下载样本**：
  * SHA-256：`841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_841e432a41b9_841e432a41b9625040704fd636d4fc3814a6d4193fa315cd78cfed9aa3991c04.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_841e432a41b96250.apk`
