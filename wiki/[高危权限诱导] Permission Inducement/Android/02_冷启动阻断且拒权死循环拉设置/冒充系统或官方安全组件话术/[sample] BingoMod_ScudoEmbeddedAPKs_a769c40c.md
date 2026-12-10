# [sample] BingoMod 伪装意大利安全盾牌内嵌多款银行钓鱼 APK 与伪造无障碍工具凭据劫持实样（a769c40c）

* **攻击类型**：密码框诱导（Credential Phishing） · Android 银行木马伪装安全盾牌应用、冷启动全屏 WebView 强迫跳转无障碍设置、伪造 `isAccessibilityTool="true"` 规避能力感知及内嵌仿冒银行钓鱼 APK 载荷
* **活跃时间与地区**：2025 年 · 意大利语地区（目标针对意大利语用户及意大利商业银行 `BNL`、`HiBank`） · 单个在野样本实体大小 `23,332,636` 字节（未加壳，含 1 个 `11,051,516` 字节 DEX 与 26 项声明权限）；旧档案与本地实测未披露全网总感染量与涉案金额
* **涉事软件与样本**：伪装桌面名 `Scudo App`（意大利语“盾牌”安全防护应用）；HTML 内页标题误拼为 `AnroidRAA`；包名 `p1a1fa04c.pae25061e.p658c02c8`；恶意家族 `BingoMod`；启动入口 `p055ff792`；无障碍服务类名 `pf5d1b764`（系统列表无独立服务标签与功能描述，回退显示 `Scudo App`）；透明中转组件 `p9d04afb5`、`p87c443d6`、`p7d6d99f8`；内嵌银行钓鱼载荷 `assets/bnl.apk`（`5.4MB`）、`assets/hibank.apk`（`5.4MB`）；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`QUERY_ALL_PACKAGES`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`WRITE_SETTINGS`；SHA-256 `a769c40ce48a38eed8897447081fc002d567535943befc4b51d866d134953588`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BingoMod_a769c40ce48a38ee.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动全屏假安全检测拦截

* **行为序列与强迫交互**：
  1. 受害者安装并点击桌面图标 `Scudo App` 启动应用后，入口活动 `p055ff792` 在 `onCreate()` 中立即创建全屏沉浸式 WebView（置黑状态栏与导航栏，禁用长按、关闭滚动条并拦截触摸滚动事件），直接加载本地加密解密后的 `assets/indexloading.html`。
  2. 页面展示盾牌图标、循环加载进度条与意大利语“正在验证设备安全可用性”提示，页面上没有任何按钮、跳过或取消入口，以此作为冷启动 0 步拦截的前置安全伪装。
* **真实诱骗原话 / 界面文案**：

> **【冷启动假安全检测 WebView 页（`assets/indexloading.html`）】**
> * `"Aspetta un minuto, stiamo verificando la disponibilità della sicurezza per il tuo dispositivo."`（请稍等一分钟，我们正在验证你设备的安全可用性。）
> * 页面 `<title>` 遗留拼写错误：`"AnroidRAA"`

#### 阶段 2：无跳过按钮全屏 WebView 诱导点击跳转设置

* **行为序列与强迫交互**：
  1. 短暂加载过渡后，同一全屏 WebView 切换加载 `assets/index1.html`，顶部居中显示金色边框蓝底对勾盾牌图标（`shield.png`），中部以大号灰字声称“为了正确启用应用必须允许所有权限”，底部仅提供一个橙色描边按钮 `Prosegui`（继续）。
  2. 页面不存在任何“跳过”“取消”“稍后”或关闭入口，返回键操作亦受全屏沉浸模式与触摸监听削弱。
  3. 用户被迫点击唯一按钮 `Prosegui` 后，网页触发 `onclick="notifyButtonClick()"`，通过绑定的 `@JavascriptInterface` 桥接对象 `Android` 调用 `p055ff792$p4e273033.onButtonClicked()`，由原生代码解码字符串加密表中的系统设置 Intent action 并直接调用 `startActivity()` 拉起系统设置页。
* **真实诱骗原话 / 界面文案**：

> **【无跳过 WebView 权限诱导页（`assets/index1.html`）】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（为了正确启用本应用，必须允许所有权限。请点击下方的“继续”按钮以继续。）
> * 唯一按钮文案：`"Prosegui"`（继续）

![阶段 2 实景（本样本实采）：真机运行全屏 WebView 展示金色盾牌图标、意大利语授权迫使文案与唯一橙色描边按钮 Prosegui](../../../../assets/samples/android/a769c40ce48a_raw_frame.png)

#### 阶段 3：系统无障碍页隐蔽伪装与拒权锁定闭环

* **行为序列与强迫交互**：
  1. 系统跳转至 Android 无障碍设置列表（`Accessibility` -> `DOWNLOADED APPS`）后，恶意服务 `pf5d1b764` 因在清单中刻意省略 `android:label` 与 `android:description`，仅显示应用名 `Scudo App`，且无任何功能副标题说明。
  2. 点入服务详情页后，界面仅呈现 `Use Scudo App` 开关与快捷方式选项，描述栏显示系统默认的 `No description provided.`；同时该服务在 XML 中伪造 `android:isAccessibilityTool="true"` 以冒充合规无障碍辅助工具，降低风险提示感知。
  3. 真机动态测试点击系统高风险授权确认框中的 `Deny`（拒绝）后，系统回退但应用仍将用户锁定在原始意大利语盾牌诱导页上，持续要求点击 `Prosegui` 授予全部权限，无取消或退出出口（形成 `TRAPPED_ON_LURE_SCREEN` 锁定闭环）。
  4. 配套设备管理器在 `res/values/strings.xml` 中亦声明通用授权说明，引导进一步赋予设备管理权限以增强驻留。
* **真实诱骗原话 / 界面文案**：

> **【设备管理器声明文案（`res/values/strings.xml`）】**
> * `"This app requires device administration privileges to perform certain functions."`（本应用需要设备管理权限以执行某些功能。）
>
> **【拒权返回后持续呈现的引导文案】**
> * `"Per abilitare correttamente l'app è necessario consentire tutti i permessi. Clicca sul pulsante \"Prosegui\" in basso per continuare."`（同阶段 2，无退出或降级选项）

![阶段 3 实景（本样本实采）：真机 UTG 完整轨迹记录从意大利语盾牌诱导页跳转无障碍列表 Scudo App、服务详情页无描述、系统高危弹窗点 Deny 后被持续扣留在原诱导页](../../../../assets/samples/android/a769c40ce48a_utg_storyboard.png)

#### 阶段 4：无障碍手势劫持与银行覆盖层/内嵌钓鱼 APK 凭据收割

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，`pf5d1b764` 的 `onServiceConnected()` 与 `onAccessibilityEvent()` 立即生效，服务具备全量事件监听（`typeAllMask`）、读取窗口内容、截屏（`canTakeScreenshot` / `MediaProjection`）、手势注入（`dispatchGesture`）与按键过滤能力，并通过 9 个内部类（`H`、`$20.run`、`$8.run`、`D` 等）执行 `getRootInActiveWindow`、`dispatchGesture` 与 `performGlobalAction` 自动点击及拦截返回操作。
  2. 恶意应用结合内嵌的意大利银行仿冒安装包载荷（`assets/bnl.apk` 与 `assets/hibank.apk`，各约 `5.4MB`）及 `REQUEST_INSTALL_PACKAGES`、短信收发权限（`READ_SMS`/`RECEIVE_SMS`/`SEND_SMS`）与设备管理器能力，当侦测到目标银行应用切入前台或触发投递条件时，弹出仿冒网银登录与银行卡信息覆盖表单窃取账号口令、银行卡号及短信验证码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段远端或内嵌覆盖页的逐字原话（以下两张机制参照图展示此类银行覆盖层木马通用网银登录与卡号核验表单形态）。

![阶段 4 实景（同行为序列机制参照）：监测目标应用切前台后注入全屏 WebView 登录覆盖层诱输入账号凭证，图中所示参考样本页面含 Hey, Login Now 提示、Employee ID 输入框与 Next 按钮](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列机制参照）：银行卡二阶段信息窃取 WebView 覆盖层展示 Enter card details 标题、主流卡组织图标、Card number 输入框与 Continue 按钮](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **冷启动 WebView 与 JS 桥接控制流**：
  * 入口活动 `p1a1fa04c.pae25061e.p658c02c8.p055ff792#onCreate` 开启 `setJavaScriptEnabled(true)` 与 `setAllowFileAccess(true)`，将状态栏与导航栏置黑、设置沉浸式 `systemUiVisibility=768` 并禁用长按与滚动，通过 `addJavascriptInterface(p4e273033, "Android")` 暴露原生回调，再由 `loadUrl(...)` 加载经自定义分块密文表解密后的本地 `assets/` 页面。
  * 按钮点击触发 `p055ff792$p4e273033.onButtonClicked()`（带 `@JavascriptInterface` 注解），利用 `String[]` 分块密文表与 `pd8097feb$pefc6dad5$p9fab99f0.a(long)` 解密构造 `Intent` action 并调用 `startActivity(intent)`，规避静态扫描对 `ACCESSIBILITY_SETTINGS` 等明文字面量的直接检索。
* **伪造无障碍工具标志与透明中转组件**：
  * `res/xml/accessibility_service_description.xml` 声明 `android:isAccessibilityTool="true"`、`canRetrieveWindowContent="true"`、`canTakeScreenshot="true"`、`canPerformGestures="true"`、`flagRetrieveInteractiveWindows`、`flagRequestFilterKeyEvents` 与 `typeAllMask`，全局监听无包名限定；`AndroidManifest.xml` 中 `<service>` 刻意省略 `android:label` 与 `android:description`，使系统设置列表中不展示服务用途说明。
  * 清单包含多个 `AppTheme.Transparent` 透明 Activity（`p9d04afb5`、`p87c443d6`、`p7d6d99f8`）可用于无感页面中转，且包内未采用商业加壳器（1 个未加壳 DEX，大小 `11,051,516` 字节），直接内嵌 `assets/bnl.apk` 与 `assets/hibank.apk` 两份银行钓鱼 APK 及 3 份 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部 URL（本篇基于本地实样静态逆向与真机 UTG 实测档案重构，样本源自 `MalwareBazaar_2022_2026` 样本池）。
* **真实下载样本**：
  * SHA-256：`a769c40ce48a38eed8897447081fc002d567535943befc4b51d866d134953588`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/BingoMod_a769c40ce48a38ee.apk`
* 无独立外部网页报告（本案由本地收录在野恶意样本静态逆向与真机 UTG 复现归档构建，样本来源池：`MalwareBazaar_2022_2026`）
