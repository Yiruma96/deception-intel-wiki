# [sample] Android Copybara 仿冒意大利数字银行证书（Certificato HYPE）动态换标 HTML 覆盖木马实样（8b6d047c）

* **攻击类型**：移动网银覆盖层钓鱼与无障碍滥用（冷启动全屏本地 HTML 假更新引导 + 运行期动态换标 + 3 秒 Toast 循环催促 + 远端下发悬浮叠层与网银账密覆盖）
* **活跃时间与地区**：2024 年 · 意大利（针对意大利数字银行 HYPE 用户） · 单包实样取证
* **涉事软件与样本**：伪装应用「`Certificato HYPE`」（仿冒意大利 HYPE 电子钱包/银行证书助手及 Google Chrome 官方更新） · 包名 `com.orijucaroma.newicon` · 目标版本 `SDK 33` · 恶意家族 `Copybara` · 签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`（泄露 AOSP 测试密钥） · 声明 44 项（Manifest 实测 35 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` · 无障碍服务类 `.backgroundservice` · 体积 `8,644,754` 字节 · SHA-256 `8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3` · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_8b6d047c9a1985c0.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒银行安全证书诱装与冷启动阻断

* **行为序列与强迫交互**：
  1. 恶意包以意大利热门数字银行 HYPE 的安全证书名义伪装为「`Certificato HYPE`」（包名 `com.orijucaroma.newicon`，`targetSdk 33`，泄露 AOSP 测试密钥签名），全部 Activity 统一打 `Certificato HYPE` 标签，且 LAUNCHER 入口设置了 `excludeFromRecents` 以隐藏最近任务痕迹。
  2. 用户冷启动点击桌面图标后，`com.orijucaroma.newicon.main._create_act_data` 先执行模拟器环境检测，若命中模拟器则弹出 Toast 提示并立即调用 `ExitApplication` 退出以规避沙箱分析。
  3. 真机环境中，应用零步进入权限索取流程：`_create_act_data` 内的 `_isactive_acc()` 反射调用 `isAccessibilityServiceEnabled` 判定无障碍未开启后，立即弹出顶部原生 Toast 指示用户前往「已安装的服务」启用自身。
* **真实诱骗原话 / 界面文案**：

> **【反沙箱退出提示与冷启动顶部 Toast 催促文案】**
> * `"App can't work on Emulators"`（应用无法在模拟器上运行——仅模拟器检测分支触发）
> * `"Open Installed Services, Enable <应用名> service"`（打开「已安装的服务」，启用 <应用名> 服务）

#### 阶段 2：运行期动态换标 HTML 假更新引导与网络校验拦截

* **行为序列与强迫交互**：
  1. 当 `_vvvvvvvvvv3 == 0` 时，`_create_act_data` 末尾调用 `_create_ui2()` 加载全屏 `WebView`（注入 `B4A` JS 桥），依据 `Locale.getDefault().getLanguage()` 选用 `assets/pg-{en,de,it,es,pt,fl,gr,se}.html`（缺省回落 `pg-en.html`）。
  2. 该 HTML 模板原文写死为「`Chrome Update` / `Google Chrome`」三步更新教程，在 `LoadHtml` 前由 `Application.getLabelName()` 将模板内的 `"Chrome Update"` 与 `"Google Chrome"` 全局替换为 `"Certificato HYPE"`，并将 `appiconhere` 替换为应用自身图标 base64，从而在不修改静态模板的前提下实现任意银行品牌换皮；若走 `_vvvvvvvvvv3 != 0` 分支，则由 `_create_ui3()` 从 `assets/db.db` 读取文案替换 `<app>` 占位符并渲染原生三段式引导与深蓝色 `lblsettings` 按钮。
  3. 引导页仅提供一个蓝色 `Continue` 按钮（绑定 `B4A.CallSub('check_data')`），全程无取消、关闭或跳过出口；点击 `Continue` 后进入 `main$ResumableSub_check_data#resume`，若当前无网络连接则弹出 `"No internet"` 对话框阻断并要求联网后继续。
* **真实诱骗原话 / 界面文案**：

> **【全屏本地 HTML 假更新与分步安装引导文案（`assets/pg-en.html` 及 `pg-de.html`，运行期替换为 `Certificato HYPE`）】**
> * `"Chrome Update"`（Chrome 更新——运行期替换为 `Certificato HYPE`）
> * `"Update your Google Chrome."`（请更新您的 Google Chrome。——运行期替换为 `Certificato HYPE`）
> * `"Click the \"Continue\" button and follow the installation steps."`（点击「继续」按钮并按照安装步骤操作。）
> * `"1 Open settings"` / `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."` / `"3 Activate the \"Google Chrome\" option."` / `"Continue"`（1 打开设置 / 2 在无障碍中打开「已下载的服务」或「已安装的服务」部分。 / 3 激活「Google Chrome（运行期显示为 Certificato HYPE）」选项。 / 继续）
> * `"Klicken Sie auf die Schaltfläche „Weiter“ und folgen Sie den Installationsschritten. / Einstellungen öffnen / Öffnen Sie in Barrierefreiheit den Abschnitt „Heruntergeladene Dienste“ oder „Installierte Dienste“. / Aktivieren Sie die Option „Google Chrome“. / Weitermachen"`（德语版模板：点击「继续」按钮并按照安装步骤操作。/ 打开设置 / 在无障碍中打开「已下载的服务」或「已安装的服务」。/ 激活「Google Chrome」选项。/ 继续）
>
> **【断网阻断弹窗文案（`ResumableSub_check_data#resume`）】**
> * `"No internet"` / `"Please make sure you are connected to the internet"`（无网络 / 请确认已连接网络）

![阶段 2 实景（本机实拍）：Certificato HYPE 真机运行 8 帧 UTG 流转，展示伪造 HYPE 证书更新页、三步无障碍引导、唯一 Continue 按钮以及点击后弹出的 No internet / Please make sure you are connected to the internet 弹窗](../../../../assets/samples/android/8b6d047c9a19_utg_storyboard.png)

#### 阶段 3：跳转系统无障碍设置、双语假杀毒掩饰与 3 秒 Toast 循环催促

* **行为序列与强迫交互**：
  1. 联网校验通过后，`ResumableSub_check_data#resume`（以及 `main._istheaccessibilityserviceenabled`）反射检测 `isAccessibilityServiceEnabled == false`，立即通过 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转至系统无障碍设置页。
  2. 系统无障碍列表中 `.backgroundservice` 服务项显示为 `Certificato HYPE`，但其 `android:description` 采用英意双语“系统查杀病毒保护”话术，与前端引导页“证书/浏览器更新”叙事及自身 `canRetrieveWindowContent=True` 读屏能力均存在明显矛盾。
  3. 该样本目标版本为 `SDK 33` 却未针对 Android 13+「受限设置」提供解锁教学；用户只要未开启权限而返回应用，`_create_act_data` 便重新拉起引导页，点击 `Continue` 再次跳转系统设置，同时导出服务 `com.orijucaroma.newicon.dtrsbnotisuntilactv` 在 `globalparameters._isacc_noti_disturb` 为真时以 `3000ms` 定时器（`timer1_tick`）无限循环弹出 `"Open Installed Services, Enable <应用名> service"` Toast 催促，直至内部开关位 `_vvvvv7` 置真才停止服务。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项双语假杀毒描述（`res/values/strings.xml`）】**
> * `"Allows the system to secure your device, It uses the accessibility events to search for viruses and stop them. (Consente al sistema di proteggere il tuo dispositivo, utilizza gli eventi di accessibilità per cercare virus e fermarli.)"`（允许系统保护您的设备，它使用无障碍事件搜索病毒并阻止它们。（意大利语同义重复））
>
> **【3 秒定时循环催促 Toast 文案（`dtrsbnotisuntilactv._timer1_tick`）】**
> * `"Open Installed Services, Enable <应用名> service"`（打开「已安装的服务」，启用 <应用名> 服务）

#### 阶段 4：无障碍获权接管、远端悬浮叠层与银行 WebView 覆盖窃密

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，`ResumableSub_check_data#resume`（case 11–16）立即通过 `Common.StartService` 拉起无障碍主服务 `.backgroundservice`，并在 `globalparameters._vvvvvvv1` 为真时启动 `inj_dnlader` 注入式二阶段载荷服务，另配合 `perm_activateoverlay` 引导申请 `SYSTEM_ALERT_WINDOW` 权限及 `PERFORM_GLOBAL_ACTION` / `WATCH_SETTINGS` 防撤权机制。
  2. `backgroundservice._show_ovr` 读取远端下发配置文件 `internal/show_over.txt`（含 `toptitle`、`bottomtitle`、`imgurl`、`bcolor`）构造悬浮叠层，当侦测到目标移动银行/支付 App 切入前台时，压栈全屏 WebView 登录及银行卡核验覆盖层窃取账户密码与卡密信息。
  3. 同步借助声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO` 与 `REQUEST_INSTALL_PACKAGES` 权限拦截短信验证码并外传敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露远端 `show_over.txt` 与二阶段网银注入页面的具体下发文本。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列监测目标应用切前台后压栈的通用 WebView 登录覆盖层参照（画面实景：Hey, Login Now 标题、Employee ID 输入框、Next 按钮、Forgot password? 链接及蓝色人像图标过渡帧）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列二阶段银行卡信息核验 WebView 覆盖层参照（画面实景：Enter card details 标题、各大卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **开发框架与 DEX 结构**：基于 B4A（Basic4Android）构建，含 2 个未加壳标准 DEX（总计 `15,257,712` 字节），无商用加壳特征；内嵌 12 份 HTML/JS 资产（`assets/pg-{en,de,it,es,pt,fl,gr,se}.html` 等）以及存储原生备用页文案的 `assets/db.db`。
* **动态换标与多方身份错配**：
  * 桌面与全部 Activity 统一显示为 `Certificato HYPE`，HTML 模板却硬编码 `Chrome Update` / `Google Chrome`，运行期通过 `Application.getLabelName()` 动态替换文本并将 `appiconhere` 替换为本应用图标 base64；
  * `res/xml/accessibility_service_config.xml` 中的 `android:settingsActivity` 残留第三方包名 `com.com.androidrr.main`，与自身包名 `com.orijucaroma.newicon` 不一致；
  * `.backgroundservice` 静态能力位为 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，而列表描述伪称为病毒查杀工具。
* **关键代码与资源锚点**：
  * 冷启动与模拟器检测：`com.orijucaroma.newicon.main._create_act_data`
  * WebView 动态换标引导：`com.orijucaroma.newicon.main._create_ui2` + `assets/pg-en.html`
  * 原生备用引导：`com.orijucaroma.newicon.main._create_ui3` / `_lblsettings_click`
  * 跳转设置与获权后载荷拉起：`com.orijucaroma.newicon.main$ResumableSub_check_data#resume`、`com.orijucaroma.newicon.main._istheaccessibilityserviceenabled`
  * 3 秒循环催促服务：`com.orijucaroma.newicon.dtrsbnotisuntilactv._timer1_tick` / `_service_create`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部权威网页报告链接（本档案基于 `MalwareBazaar` 在野实样及本地 APK 反编译/真机 UTG 实测构建，关联主事件为 `[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML`）。
* **真实下载样本**：
  * 样本家族：`Copybara`（`MalwareBazaar_2022_2026` 样本池）
  * 完整 SHA-256：`8b6d047c9a1985c0c15ef0452828e8a77270fe122f51b953d16f0d81c507cce3`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_8b6d047c9a1985c0.apk`
  * 本地分析归档路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__8b6d047c9a.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/Copybara__8b6d047c9a/静态审计报告.md`
