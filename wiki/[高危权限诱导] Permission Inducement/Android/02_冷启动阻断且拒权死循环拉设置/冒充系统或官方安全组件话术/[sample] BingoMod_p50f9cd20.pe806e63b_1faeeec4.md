# [sample] BingoMod 伪装意大利设备安全工具冷启动单按钮强迫授权、自动手势勾选及盗转后恢复出厂设置毁证逆向分析（p50f9cd20.pe806e63b.pe1a3069b / 1faeeec4）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（假冒安全防护工具单按钮本地 HTML 阻断诱导 + 伪造 `isAccessibilityTool="true"` 规避受限警告 + 拒权死锁回退 + `dispatchGesture` 自动勾选授权与隐藏遮罩掩护 VNC 盗转及恢复出厂毁证）
* **活跃时间与地区**：2024–2025 年 · 意大利等欧洲地区（归属事件参见同目录 `[事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马.md`，关联案件披露单笔远程 VNC 盗转金额高达 1.5 万欧元）
* **涉事软件与样本**：伪装应用名 `Sicurezza Dispositivo`（意大利语“设备安全”，页面顶部另残留内部误拼字样 `AnroidRAA`，主主题名为 `Theme.ChromeUpdate`） · 包名 `p50f9cd20.pe806e63b.pe1a3069b` · 恶意家族 `BingoMod` · 无障碍服务类名 `p50f9cd20.pe806e63b.pe1a3069b.p01c5e02b`（配置文件 `res/xml/accessibility_service_description.xml`，未声明 `android:label` 与 `android:description`，伪造 `android:isAccessibilityTool="true"`，启用 `typeAllMask`、`flagRetrieveInteractiveWindows`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"` 且未限定 `packageNames`） · Manifest 声明 25 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`） · DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection` · 含 1 个未加壳 DEX（`10,925,120` 字节） · SHA-256 `1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BingoMod_1faeeec49012ef73.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假安全工具投递与多入口透明壳部署

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装成意大利语移动安全防护软件 `Sicurezza Dispositivo`（设备安全），通过短信钓鱼链接诱导受害者侧载安装。
  2. 安装包除主入口 `peb3e8c60` 外，还声明了三个导出（`exported`）且采用透明主题的 Activity（`p311ed7aa`、`p925bbf4f`、`p1d08eb3f`）作为多入口支点；其中 `p1d08eb3f.onCreate` 在启动时即通过 `createScreenCaptureIntent`（`requestCode=69`）申请媒体投影录屏权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动零步全屏本地 HTML 单按钮阻断

* **行为序列与强迫交互**：
  1. 受害者首次冷启动 `Sicurezza Dispositivo` 时，启动器 Activity `p50f9cd20.pe806e63b.pe1a3069b.peb3e8c60.onCreate` 不提供任何真实安全扫描业务，直接创建全屏 `WebView`（开启 `setJavaScriptEnabled`、`addJavascriptInterface` 与 `setAllowFileAccess`），通过解密后的 URL 加载本地 HTML 引导页 `assets/index1.html`。
  2. 页面中央展示蓝金配色勾选盾牌图标，以意大利语硬性要求用户必须同意全部权限，并仅在底部提供唯一的橙色描边按钮 `Prosegui`（继续），完全剥夺取消、跳过或返回正常界面的入口；页面还配套 `assets/indexloading.html` 与 `assets/loadingscreen.html` 作为假扫描过渡页，要求用户切勿操作设备。
  3. 同一页面的顶部调试残留中还直接泄露了恶意软件开发代号拼写错误字样 `AnroidRAA`。
* **真实诱骗原话 / 界面文案**：

> **【冷启动全屏本地 HTML 强迫授权页（意大利语，`assets/index1.html` 与真机实采）】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（直译：“要正确启用本应用，必须允许全部权限。请点击下方的‘继续’按钮以继续。”）
> * `"Prosegui"`（直译：“继续”，底部唯一按钮）
> * `"AnroidRAA"`（页面顶部暴露的恶意木马内部代号误拼字样）
>
> **【假安全扫描过渡页文案（意大利语，`assets/indexloading.html` 与 `assets/loadingscreen.html`）】**
> * `"Aspetta un minuto, stiamo verificando la disponibilità della sicurezza per il tuo dispositivo."`（直译：“请稍候一分钟，我们正在核查您设备的安全可用性。”）
> * `"ANALISI SICUREZZA / Scansione in corso... / Ti invitiamo a non interagire in alcun modo con il dispositivo per evitare disconnessioni."`（直译：“安全分析 / 扫描进行中… / 请勿以任何方式操作设备，以免连接中断。”）

![阶段 2 实景（本样本实采真机单帧画面）：冷启动全屏 WebView 展示蓝金盾牌图标、意大利语强迫授权文案及底部唯一 `Prosegui` 按钮，无任何取消或跳过控件](../../../../assets/samples/android/1faeeec49012_raw_frame.png)

#### 阶段 3：受限设置与无障碍列表跳转、伪造属性规避警告及拒权死锁回退

* **行为序列与强迫交互**：
  1. 用户点击 `Prosegui` 后，触发 `onclick="notifyButtonClick()"` → `peb3e8c60$p7234657f.onButtonClicked`（`@JavascriptInterface`），通过解密得到的 `Intent action` 跳转至系统“应用详情”页（携带 `data=package:<包名>` 与 `FLAG_ACTIVITY_NEW_TASK`），引导绕过 Android 13+“允许受限设置”限制，并进一步拉起系统无障碍服务列表（`com.android.settings.Settings$AccessibilitySettingsActivity`）。
  2. 在系统无障碍设置列表中，该服务未声明 `android:label` 与 `android:description`，因此列表项仅显示应用名 `Sicurezza Dispositivo`，详情页呈现 `"No description provided."`（未提供描述）；同时配置文件 `res/xml/accessibility_service_description.xml` 伪造声明 `android:isAccessibilityTool="true"`，企图规避系统针对非无障碍工具的强警告拦截，进入授权确认框 `"Allow Sicurezza Dispositivo to have full control of your device?"`。
  3. 真机动态 UTG 实测证实：当在系统完全控制确认框点击 `Deny` 拒绝并按返回键回退时，应用在 +2.0 秒与 +10.5 秒仍死锁停留/弹回同一 `Prosegui` 强迫引导页（无任何良性降级分支），持续逼迫用户授权。
* **真实诱骗原话 / 界面文案**：

> **【设备管理员激活提示文案（英文，`res/values/strings.xml`）】**
> * `"This app requires device administration privileges to perform certain functions."`（直译：“本应用需要设备管理权限以执行某些功能。”）

![阶段 3 实景（本样本实采真机 9 帧 UTG 流转图）：记录点击 `Prosegui` 后仅 3 步即跳转系统 `Accessibility` 列表、`Sicurezza Dispositivo` 服务详情显示 `No description provided.`、弹出系统完全控制授权框并点击 `Deny` 后于 +2.0s 与 +10.5s 仍死锁在同一 `Prosegui` 诱导页的完整过程](../../../../assets/samples/android/1faeeec49012_utg_storyboard.png)

#### 阶段 4：无障碍手势自动勾选权限、隐藏遮罩掩护与后台 VNC 盗转

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，服务 `p01c5e02b.onServiceConnected` 立即创建隐藏 `WebView`（字段 `this.d`）、`WindowManager` 悬浮层（字段 `A/B/C`）与多个 `Timer`（`i~n`），并启动 `$7` 线程执行 `J()`。
  2. `J()` 自动跳回设置页并等待 `Thread.sleep(2000)`，随后调用 `getRootInActiveWindow()` 遍历页面节点，通过 `performAction(16)` 与 `A(left, top)` 触发 `dispatchGesture` 自动勾选剩余高敏权限，再频繁调用 `performGlobalAction`（返回/桌面动作）强制关闭系统设置窗口，阻止用户人工干预。
  3. 后台同步借助 `MediaProjection`（`p1d08eb3f` 触发 `createScreenCaptureIntent`）、`READ_SMS/RECEIVE_SMS/SEND_SMS`（最高优先级 `SMS_DELIVER`）与前端叠加 `loadingscreen.html` / `indexloading.html` 假扫描遮罩，掩护攻击者通过实时 VNC 控屏盗转受害者资金（关联案件单笔最高达 1.5 万欧元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增独立话术，前台沿用 `loadingscreen.html` 的 `"Ti invitiamo a non interagire in alcun modo con il dispositivo per evitare disconnessioni."` 阻止受害者触碰屏幕。

#### 阶段 5：盗转得手后激活设备管理员防卸载与自动恢复出厂设置毁证

* **行为序列与强迫交互**：
  1. 样本声明 `BIND_DEVICE_ADMIN`（`DEVICE_ADMIN_ENABLED`）并请求忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`），加固持久化驻留与抗卸载能力。
  2. 完成资金盗转后，攻击者远程操纵已获权的无障碍服务进入系统设置界面并自动触发恢复出厂设置流程，彻底抹除设备上的恶意软件痕迹、日志与取证数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳 APK 与 DEX 控制流/字符串混淆**：
  * 样本为未加壳标准 APK，含 1 个 DEX（共 `10,925,120` 字节）；本地 HTML 资源 `assets/index1.html`、`assets/indexloading.html`、`assets/loadingscreen.html` 明文可读。
  * DEX 代码实施了控制流平坦化与字符串表运行时解密（`pabd43f57$pcfbb0ac7$p7c2dd2fd.a(long)` 查表），导致 `WebView.loadUrl` 的目标地址、`JavascriptInterface` 名称及跳转设置页的 `Intent action` 在静态层面呈密文态。
* **无障碍配置与能力滥用指纹（`res/xml/accessibility_service_description.xml`）**：
  * 服务类名：`p50f9cd20.pe806e63b.pe1a3069b.p01c5e02b`
  * 故意省略 `android:label` 与 `android:description`，却声明 `android:isAccessibilityTool="true"` 以降低系统警示级别；能力位全开（`typeAllMask`、`flagRetrieveInteractiveWindows`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot="true"`），未配置 `packageNames` 白名单。
* **关键类与方法锚点**：
  * 冷启动全屏 WebView 入口：`p50f9cd20.pe806e63b.pe1a3069b.peb3e8c60#onCreate`
  * JS 桥点击跳转：`peb3e8c60$p7234657f#onButtonClicked`
  * 录屏请求入口：`p1d08eb3f#onCreate`（`createScreenCaptureIntent`，`requestCode=69`）
  * 无障碍自授权与手势点击引擎：`p01c5e02b#onServiceConnected`、`p01c5e02b$7#run` → `p01c5e02b#J()`、`p01c5e02b#A(int, int)`、`p01c5e02b#onAccessibilityEvent`（`performGlobalAction`）
* **Manifest 权限命中**：`AndroidManifest.xml` 声明 25 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`；DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 复现的单包实证档案；归属事件参见同目录 `[事件] BingoMod假杀毒软件VNC盗转1.5万欧元后自动恢复出厂设置毁证木马.md`）。
* **真实下载样本**：
  * SHA-256：`1faeeec49012ef73fbe7fabcb325b0b849f64a967c9d0d777c80da9870a34b70`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BingoMod_1faeeec49012ef73.apk`
  * 原始落盘样本与真机 UTG 取证目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\BingoMod__1faeeec490.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\BingoMod__1faeeec490`
