# [sample] Android Copybara 仿冒意大利联合圣保罗银行令牌（ISP Token）动态换标覆盖木马实样（f717e944）

* **攻击类型**：移动网银覆盖层钓鱼与无障碍滥用（冷启动全屏本地 HTML 假更新引导 + 运行期动态换标 + 3 秒 Toast 循环催促 + 加密二阶段载荷网银覆盖注入）
* **活跃时间与地区**：2025 年 · 意大利（瞄准意大利联合圣保罗银行 Intesa Sanpaolo 用户） · 单包实样取证
* **涉事软件与样本**：伪装应用「`ISP Token`」（仿冒意大利 Intesa Sanpaolo 银行动态令牌及 Google Chrome 浏览器更新） · 包名 `com.dohpgfr.qarthpc` · 目标版本 `SDK 33` · 恶意家族 `Copybara` · 签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`（泄露 AOSP 测试密钥） · 声明 46 项（Manifest 实测 35 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` · 无障碍服务类 `.backgroundservice` · 体积 `12,150,664` 字节 · SHA-256 `f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f` · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_f717e9449835314b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行动态令牌诱装与冷启动入口

* **行为序列与强迫交互**：
  1. 恶意 APK 以意大利最大零售银行 Intesa Sanpaolo 令牌工具名义伪装为「`ISP Token`」（包名 `com.dohpgfr.qarthpc`，`targetSdk 33`，泄露 AOSP 测试密钥签名）。
  2. 冷启动直接执行 `com.dohpgfr.qarthpc.main._activity_create` → `_create_act_data`：先调用 `_isemulator` / `_isemulator2` 检测运行环境，若判定为模拟器则弹出 Toast `"App can't work on Emulators"` 并退出以规避动态沙箱。
  3. 真机冷启动 0 步即依据 `_intdesignver` 渲染无障碍引导页，同时弹出硬编码拼接的 Toast 催促用户前往「已安装的服务」开启权限。
* **真实诱骗原话 / 界面文案**：

> **【反模拟器退出提示与冷启动 Toast 催促文案】**
> * `"App can't work on Emulators"`（应用无法在模拟器上运行——仅模拟器分支触发）
> * `"Open Installed Services, Enable <应用名> service"`（打开「已安装的服务」，启用 <应用名> 服务）

#### 阶段 2：全屏动态换标 HTML 假更新教程与原生备用引导页

* **行为序列与强迫交互**：
  1. `_intdesignver == 0` 时，`_create_ui2()` 创建全屏 `WebViewWrapper`（`PerX 100%` / `PerY 100%`、`BringToFront`、禁用缩放）并注册 `B4A` JS 接口，按系统语言加载 `assets/pg-{de,en,es,fl,gr,it,pt,se}.html`（缺省回落 `pg-en.html`）。
  2. HTML 模板原文写死 `"Chrome Update"`、`"Update your Google Chrome."`、`"Google Chrome"` 及图标占位符 `appiconhere`；`LoadHtml` 前代码执行 `String.replace` 将品牌名统一替换为 `B4AApplication.getLabelName()`（即 `ISP Token`）并注入自身图标 base64，保留“更新/安装步骤”话术将页面伪装为 `ISP Token` 升级指导。
  3. `_intdesignver != 0` 时改走 `_create_ui3()` 原生备用页，从 `assets/design.txt` 与 `assets/designxiaomi.txt` 读取 5 段式文案（替换 `<app>` 为应用名）配深蓝按钮 `lblsettings`（`"Open Settings"`）。
  4. HTML 内的 `Continue` 按钮与整个 `.els` 容器均绑定 `B4A.CallSub('check_data', false, '1', '2')`，全页无任何取消或跳过按钮；无网络时弹出 `"No internet"` 对话框强制联网后继续。
* **真实诱骗原话 / 界面文案**：

> **【全屏本地 HTML 假更新与分步教学文案（`assets/pg-en.html` 与 `assets/pg-it.html`）】**
> * `"Chrome Update"`（Chrome 更新——运行期替换为 `ISP Token`）
> * `"Update your Google Chrome."`（请更新你的 Google Chrome。）
> * `"Click the \"Continue\" button and follow the installation steps."`（点击「继续」按钮并按照安装步骤操作。）
> * `"1 Open settings"` / `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."` / `"3 Activate the \"Google Chrome\" option."` / `"Continue"`（1 打开设置；2 在无障碍中打开「已下载的服务」或「已安装的服务」分区；3 启用「Google Chrome（运行期替换为 ISP Token）」选项；继续）
> * `"Aggiorna il tuo Google Chrome. Fare clic sul pulsante \"Continua\" e seguire i passaggi di installazione. / In Accessibilità, apri la sezione \"Servizi scaricati\" o \"Servizi installati\". / Attiva l'opzione \"Google Chrome\"."`（意大利语版模板：请更新你的 Google Chrome。点击「继续」按钮并按安装步骤操作。/ 在无障碍中打开「已下载的服务」或「已安装的服务」。/ 启用「Google Chrome」选项。）
>
> **【原生备用引导页文案（`assets/design.txt` / `assets/designxiaomi.txt`）】**
> * `"Enable Accessibility Service / 1- Open 'Installed Services' / 2- Find <app> / 3- Set Switch ON / Open Settings"`（启用无障碍服务 / 1- 打开「已安装的服务」 / 2- 找到 <应用名> / 3- 将开关设为开启 / 打开设置）
>
> **【断网提示弹窗文案（`ResumableSub_check_data.resume` case 6）】**
> * `"No internet"` / `"Please make sure you are connected to the internet"`（无网络 / 请确保已连接互联网）

#### 阶段 3：跳转系统无障碍设置、意大利语杀毒伪装与 3 秒 Toast 循环催促

* **行为序列与强迫交互**：
  1. 点击 `Continue` 或 `Open Settings` 进入 `main._check_data` → `ResumableSub_check_data.resume`（case 10），检测到 `isAccessibilityServiceEnabled == false` 即调用 `IntentWrapper.Initialize("android.settings.ACCESSIBILITY_SETTINGS")` 与 `StartActivity` 直跳系统无障碍页（`_istheaccessibilityserviceenabled` 与 `_dstrb_not_hndlr` 亦设同逻辑跳转点）。
  2. 系统列表中 `.backgroundservice` 服务项名为 `ISP Token`，但 `android:description` 与 `android:summary` 均写为意大利语设备杀毒保护话术（同一句重复两遍），与页面“更新”叙事完全割裂，且配置了 `typeAllMask`、`canRetrieveWindowContent=True`、`canPerformGestures=True`、`flagRetrieveInteractiveWindows` 全局监控权限。
  3. 样本针对 Android 13+「受限设置」未提供右上角菜单解锁指引；未获权期间 `_dstrb_not_hndlr` 拉起 `.dtrsbnotisuntilactv` 服务，由 `timer1_tick` 每 `3000ms` 周期性弹出 Toast `"Open Installed Services, Enable <应用名> service"` 并重建常驻通知，用户返回后再点击仍重跳系统设置，直至 `isAccessibilityServiceEnabled` 变为真才 `Cancel(111)` 并 `StopService`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项意大利语假杀毒描述（`res/values/strings.xml`）】**
> * `"Consente al sistema di proteggere il dispositivo, utilizza gli eventi di accessibilità per cercare i virus e bloccarli."`（允许系统保护本设备，使用无障碍事件搜索并拦截病毒。——配置中重复两遍）
>
> **【3 秒定时循环催促 Toast 与通知文案（`dtrsbnotisuntilactv._timer1_tick`）】**
> * `"Open Installed Services, Enable <应用名> service"`（打开「已安装的服务」，启用 <应用名> 服务）

![阶段 3 实景（同序列机制参照 · 非本样本实拍）：同行为序列意大利语无障碍服务诱导开启 7 步真机流转参照（画面实景：系统 Accessibility 列表中的意大利语服务条目 Protezione Cliente、服务详情页及系统弹出的 Allow Protezione Cliente to have full control of your device? 授权框）](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 4：自保防撤权、定位链式提权与加密二阶段网银覆盖窃密

* **行为序列与强迫交互**：
  1. 获权后 `ResumableSub_check_data.resume`（case 21/19/24）立即启动 `backgroundservice` 无障碍主服务；若设备运行在 `SDK >= 34` 且缺少后台定位权限，随即继续跳转 `android.settings.LOCATION_SOURCE_SETTINGS` 索要定位授权；当 `globalparameters._ispreinjallfls` 为真时拉起 `inj_dnlader` 载荷服务，加载并解密二阶段载荷 `assets/encrypted_dex.zip`。
  2. 引用库 `com.ddkyvzr.tesmsbd.AccessibilityEventsListenerWrapper#selfDefense` 与 `onServiceConnected` 具备调用 `PerformGlobalAction(1)`（`BACK`）与 `PerformGlobalAction(2)`（`HOME`）的自保防撤权机制。
  3. 监测到目标网银/金融 App 切入前台时，压栈全屏 WebView 登录覆盖层与银行卡信息核验页窃取银行账密及卡密信息，并结合短信/通讯录/通话/录音等权限截获动态口令。
* **真实诱骗原话 / 界面文案**：原文未披露加密载荷解密后下发覆盖层的具体文本。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列监测目标应用切前台后压栈的通用 WebView 登录覆盖层参照（画面实景：Hey, Login Now 标题、Employee ID 输入框、Next 按钮、Forgot password? 链接及蓝色人像图标过渡帧）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列二阶段银行卡信息核验 WebView 覆盖层参照（画面实景：Enter card details 标题、各大卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与加壳混合架构**：B4A 框架开发，包内含 2 个未加壳主 DEX（总计 `15,270,272` 字节）负责引导主链与换标呈现，内嵌 12 份 HTML/JS 资产及原生备用文案 `assets/design.txt`、`assets/designxiaomi.txt`；二阶段窃密与远控逻辑则加密存储于 `assets/encrypted_dex.zip`。
* **无障碍配置与防撤权机制**：
  * `.backgroundservice` 静态能力位为 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，监听范围全局通配（未限定 `packageNames`），`res/xml/accessibility_service_config.xml` 启用 `typeAllMask` 与 `flagRetrieveInteractiveWindows`。
  * 防撤权实现位于引用库 `com.ddkyvzr.tesmsbd.AccessibilityEventsListenerWrapper#selfDefense` / `onServiceConnected`，通过 `PerformGlobalAction(1)`（`BACK`）和 `PerformGlobalAction(2)`（`HOME`）阻断设置退回或卸载操作。
* **关键代码与资源锚点**：
  * 冷启动与反模拟器：`com.dohpgfr.qarthpc.main._activity_create` / `_create_act_data`
  * 本地 HTML 加载与运行期品牌/图标替换：`com.dohpgfr.qarthpc.main._create_ui2`
  * 原生备用引导页：`com.dohpgfr.qarthpc.main._create_ui3`
  * 设置跳转与二阶段拉起：`com.dohpgfr.qarthpc.main$ResumableSub_check_data.resume`、`main._istheaccessibilityserviceenabled`、`main._dstrb_not_hndlr`
  * 3000ms 循环催促：`com.dohpgfr.qarthpc.dtrsbnotisuntilactv._timer1_tick` / `_service_create`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部权威网页报告链接（本档案基于 `MalwareBazaar` 在野实样及本地 APK 反编译取证构建，关联主事件为 `[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML`）。
* **真实下载样本**：
  * 样本家族：`Copybara`（`MalwareBazaar_2022_2026` 样本池）
  * 完整 SHA-256：`f717e9449835314b9923aaa5ad0d41ee76bd2803044cb190a77c9b3f4e982d6f`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_f717e9449835314b.apk`
  * 本地分析归档路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__f717e94498.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__f717e94498/静态审计报告.md`
