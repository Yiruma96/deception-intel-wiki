# [sample] BrasDex 基于 Auto.js 引擎冷启动全屏无障碍遮罩与 `waitForEnabled(-1)` 死循环逼授无障碍逆向分析（com.ourselves.resort / 3b668051）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（Auto.js 二阶段脚本引擎冷启动全屏 `TYPE_ACCESSIBILITY_OVERLAY` 假进度遮罩 + 异或隐藏设置页跳转 + `waitForEnabled(-1)` 无限阻塞与拒权重跳死循环 + 获权后 `FLAG_SECURE` 探测与跨厂商防撤权）
* **活跃时间与地区**：2023 年 1 月 · 巴西（拉丁美洲地区，葡萄牙语与英文混杂诱导；归属事件参见同目录 `[事件] BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马.md`）
* **涉事软件与样本**：伪装应用名 `Revised Bonus Authenticator`（无桌面可见业务入口，服务标签为 `Bonus Authenticator Helper`） · 包名 `com.ourselves.resort`（`minSdk=21` → `targetSdk=28`） · 签名证书（随机英文词典生成：`CN=exclusively, OU=exit, O=war, L=inner, ST=outline, C=cube`） · 恶意家族 `BrasDex` · 无障碍服务类名 `com.price.sixty.cure`（运行于独立 `:dismiss` 进程，`android:exported="false"`，配置文件 `res/xml/config.xml` 声明 `typeAllMask`、`feedbackAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`flagRequestFilterKeyEvents`、`flagRetrieveInteractiveWindows`，`isAccessibilityTool="false"`，`android:description` 仅为 `'Certification required'` 且未限定 `packageNames`） · 伴随设备管理接收器 `com.price.sixty.lieutenant` 与通知监听服务 `chairman` · Manifest 声明 25 项权限（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`） · 内嵌 Auto.js 运行时 JS 脚本 34 份（含中文注释 `//重定向importClass使得其支持字符串参数`）及 HTML/JS 资产 15 份 · 含 2 个未加壳 DEX（共 `9,064,140` 字节，APK 总大小 `6,460,837` 字节） · SHA-256 `3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BrasDex_3b66805144a1_3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_3b66805144a14cb0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：无桌面入口冷启动与全屏 `TYPE_ACCESSIBILITY_OVERLAY` 假进度遮罩

* **行为序列与强迫交互**：
  1. 该样本与 `PixPirate`（`911fa473`）共享同一套 Auto.js 自动化打包构建工厂（均伪装为 `Revised Bonus Authenticator`、内嵌 34 份 Auto.js Rhino 运行时脚本、采用随机英文词典自签名并随机化包名与组件类名）。
  2. 进程冷启动后，无需任何用户点击，Auto.js 引擎通过 `com.stardust.autojs.execution.ScriptExecuteActivity` 加载 `assets/project.zip` 内的明文入口脚本 `main.js` → `common/initGlobal` → `startAcc()` → `permission/empower.js#powerUp`。
  3. `powerUp` 立即调用 `showLoading()` 与 `common/floatyDialog.js#showDlg`，创建全屏不可触摸的 `TYPE_ACCESSIBILITY_OVERLAY` 悬浮遮罩（`setSize(-1, -1)`、`setTouchable(false)`），画面展示“正在设置密钥”的葡萄牙语提示与绿色横向进度条，完全屏蔽触摸并剥夺取消按钮，制造正在后台配置服务的假象。
* **真实诱骗原话 / 界面文案**：

> **【冷启动全屏悬浮遮罩文案（巴西葡萄牙语，`permission/empower.js` 硬编码 `legacytext`）】**
> * `"Aguarde, a chave está sendo definida..."`（直译：“请稍候，密钥正在设置中……”）

#### 阶段 2：伪造“已激活” Toast 与拉起自身空壳引导页

* **行为序列与强迫交互**：
  1. `empower.powerUp` 随后通过 `isMerryChristmas(context)` 与 `isNotificationListener()` 检查无障碍服务与通知监听权限状态。
  2. 当检测到无障碍尚未启用时，脚本调用 `empowerCallback.returnMyActivity(auto.service)`，由 `com.ourselves.resort.fiction#returnMyActivity` 拉起带有 `LAUNCHER` 与 `FLAG_ACTIVITY_NEW_TASK` 的自身界面，同时 `fiction#stepAcc` 通过 `Messenger` 传回 `REPLY_LAUNCH_ACC` 指令并弹出伪造状态 Toast，欺骗用户以为“密钥助手”已下载并激活，仅缺最后一步认证。
* **真实诱骗原话 / 界面文案**：

> **【`Messenger` 伪造状态 Toast 提示（英文，`com.ourselves.resort.fiction#stepAcc`）】**
> * `"Downloaded -> Key Helper -> Active"`（直译：“已下载 -> 密钥助手 -> 已激活”）

#### 阶段 3：异或还原跳转系统无障碍列表与 `waitForEnabled(-1)` 拒权死循环

* **行为序列与强迫交互**：
  1. `AutoJs$AccessibilityBridgeImpl.waitForServiceEnabled` 调用 `O00OO0O0.__#waitForAccessibilityServiceEnabled`，后者在运行时将硬编码的 39 字节异或（XOR）数组静态还原为 `"android.settings.ACCESSIBILITY_SETTINGS"`，随即以 `FLAG_ACTIVITY_NEW_TASK` 强行跳转系统无障碍设置列表，且屏幕上方仍可叠加上述全屏遮罩。
  2. 在系统无障碍服务列表中，服务名显示为 `Bonus Authenticator Helper`，但 `android:description`（引用 `res/values/strings.xml#accessory_desc`）仅含 `"Certification required"`（部分配置串含 `Hamibot` 痕迹），完全隐瞒其 `typeAllMask`、`flagRequestFilterKeyEvents` 与全屏手势接管能力。
  3. 跳转的同时，脚本执行无超时无限阻塞调用 `waitForEnabled(-1L)`：只要受害者未开启开关而点击返回，立即触发 `ScriptInterruptedException`，在 `catch` 分支中将 `Config.accessibility.selfProtect` 置为 `true`，再次叠出遮罩并调用 `returnMyActivity` 反复重跳无障碍设置页，形成完全阻断正常使用的死循环。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表展示名称与极简说明（英文，`res/values/strings.xml`）】**
> * 服务名：`"Bonus Authenticator Helper"`（直译：“奖励认证助手”）
> * 服务说明：`"Certification required"`（直译：“需要认证”）

#### 阶段 4：多厂商防撤权对抗与 `FLAG_SECURE` 动态窃密切换

* **行为序列与强迫交互**：
  1. 一旦受害者被迫打开开关，独立进程 `:dismiss` 内的 `com.price.sixty.cure#onServiceConnected` 立即拉起 `guard/stickAccessibility.js` 与 `guard/antiRemove/antiSettingRemove.js`，跨品牌监听原生 `com.android.settings`、小米 `com.miui.securitycenter` 与三星 `com.samsung.accessibility` 窗口事件，在系统应用详情页或设置页拦截用户关闭开关或撤权操作；`main.js` 同步调用 `startAntiRemove` 加载 `antiForceStop`、`antiInstall`、`antiInstallerRemove` 阻断强停与卸载，并结合 `beQuiet.js` 自动勾选通知监听开关、`freeMalware.js` 自动关闭 Google Play 保护、`autoYes.js` 自动点确系统 `permission_allow_button`。
  2. 在实施金融窃密时，恶意代码通过 DEX 中的 `flag_secure_check` 能力探测目标银行 App 窗口是否设置了 `FLAG_SECURE` 防截屏标志，从而在直接无障碍控件节点读取（`a11y_find_by_id` / `a11y_find_by_text`）与 `MediaProjection` + `VirtualDisplay` 录屏控屏路线之间动态切换。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Auto.js 二阶段明文脚本宿主架构**：
  * DEX（2 个未加壳 DEX，共 `9,064,140` 字节）主要充当 Auto.js Rhino 运行时宿主与转发桥；真正引导、压屏与防撤权逻辑均位于 `assets/project.zip` 的 34 份 JS 脚本中（仅做 `_0x` 变量名与字符串数组混淆），关键脚本包括：
    * `assets/init.js`（内含中文注释 `//重定向importClass使得其支持字符串参数`）
    * `assets/modules/__RootAutomator__.js`、`__automator__.js`
    * `permission/empower.js`（`powerUp`、`showLoading`、`catch` 重跳分支）与 `common/floatyDialog.js`（`showDlg` 创建 `TYPE_ACCESSIBILITY_OVERLAY` 全屏遮罩）
    * `guard/stickAccessibility.js`、`guard/antiRemove/antiSettingRemove.js`、`beQuiet.js`、`freeMalware.js`、`autoYes.js`
* **DEX 异或加密跳转与 13 项高危能力**：
  * `O00OO0O0.__#waitForAccessibilityServiceEnabled` 使用 39 字节异或数组编码 `"android.settings.ACCESSIBILITY_SETTINGS"` 规避静态特征扫描，并调用 `waitForEnabled(-1L)` 阻塞；
  * DEX 明文命中 13 项高危能力：`a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`dynamic_dex_loader`、`flag_secure_check`、`keyguard_pin_check`、`mediaprojection_capture`、`package_installer_session`、`type_accessibility_overlay`、`virtual_display`、`webview_js_interface`。
* **无障碍配置与随机化构建指纹**：
  * `res/xml/config.xml` 声明 `typeAllMask`、`feedbackAllMask`、`canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`flagRequestFilterKeyEvents`、`flagRetrieveInteractiveWindows`，无包名限制；
  * 签名证书由随机英文词典自动生成（`CN=exclusively, OU=exit, O=war, L=inner, ST=outline, C=cube`），组件名随机化（`com.ourselves.resort.fiction`、`com.price.sixty.cure`、`com.price.sixty.lieutenant`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 审计的单包实证档案；归属事件参见同目录 `[事件] BrasDex巴西SIM围栏纯无障碍PIX自动化转账木马.md`）。
* **真实下载样本**：
  * SHA-256：`3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BrasDex_3b66805144a1_3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.zip`（解压密码 `infected`）与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BrasDex_3b66805144a14cb0.apk`
  * 原始落盘样本与审计目录：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3b66805144a14cb0\3b66805144a14cb00bb58f41690e529c9e75b265faecbdb594c6c9f0f74892ed.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\BrasDex__3b66805144`
