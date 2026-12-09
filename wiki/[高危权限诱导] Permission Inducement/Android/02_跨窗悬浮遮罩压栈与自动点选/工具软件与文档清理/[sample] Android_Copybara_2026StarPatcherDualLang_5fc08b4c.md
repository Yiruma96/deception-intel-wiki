# [sample] Android Copybara 伪装「Star Patcher」跨语种变脸 HTML 诱导（意语假 Chrome 更新 / 英语假 Shizuku 集成）与全屏悬浮窗催权案

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用、跨语种差异化身份伪装、后台通知高频重拉与全屏悬浮 WebView 遮罩催权
* **活跃时间与地区**：2026 年归档（`MalwareBazaar_2022_2026` 样本池） · 跨语种多地区（内置意大利语、西班牙语、德语、英语等本地化诱导页） · 未加壳标准 APK，体积 `4,731,711` 字节（单一 `classes.dex` 体积 `5,169,520` 字节）
* **涉事软件与样本**：
  * **伪装应用名 / 包名**：`Star Patcher` / `com.ilmybnlapp.apk`（`targetSdkVersion=33`，基于 B4A 框架开发）
  * **伪装无障碍服务名 / 服务类**：`Star Patcher`（系统无障碍列表描述为意大利语杀毒防护文案）/ `.backgroundservice`
  * **签名证书**：泄露的 AOSP 测试签名证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）
  * **恶意家族**：`Copybara`
  * **关联远端下发机制**：远端 Broker 通过 `_ws_send_lockscreen_overlay_url` 动态下发全屏悬浮窗遮罩 URL
  * **声明高危权限（Manifest 实测 35 项权限，初筛口径含衍生项共 44 项）**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`
  * **样本 SHA-256**：`5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_5fc08b4c4197d940.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨语种动态换标与双面身份伪装诱导下载

* **行为序列与强迫交互**：
  1. 样本桌面显示名称为 `Star Patcher`（包名 `com.ilmybnlapp.apk`），包内 `assets/` 目录预置了多套按系统语言区分的本地 HTML 诱导页面（`pg-it.html`、`pg-es.html`、`pg-de.html`、`pg-en.html` 等），并通过 `assets/design.txt` 与针对小米机型的 `assets/designxiaomi.txt` 配置多语言分步引导文案。
  2. 同一份诱导入口会根据设备系统语言呈现截然不同的伪装身份：在意大利语等欧洲语言环境下，页面伪装为「Google Chrome 更新」，要求用户点击继续完成更新安装；在英语环境下，则伪装为「Shizuku LP 集成工具」，声称因近期 Android 更新限制，必须通过启用该服务才能配合 ADB/Shizuku 编辑其他应用内存及 Google Play 商店等系统应用。
  3. 样本在加载本地 HTML 前，会在运行期把模板中的 `"Chrome Update"` / `"Google Chrome"` 占位符动态替换为应用自身名称 `Star Patcher`，并将自身应用图标以 Base64 形式内嵌进页面中。
* **真实诱骗原话 / 界面文案**：

> **【意大利语本地化引导页伪装更新文案（`assets/pg-it.html`）】**
> * `"Aggiorna il tuo Google Chrome."`（“更新你的 Google Chrome。”）
> * `"Fare clic sul pulsante \"Continua\" e seguire i passaggi di installazione."`（“点击「继续」按钮并按照安装步骤操作。”）
> * 按钮：`"Continua"` / `"Apri le impostazioni"`（“继续” / “打开设置”）
>
> **【英语本地化引导页 Shizuku LP 集成伪装文案（`assets/pg-en.html`，真机运行实采可见）】**
> * `"Shizuku LP Integration"`（“Shizuku LP 集成”）
> * `"Required to edit other apps memory with ADB/Shizuku after recent android updates. Also needed to edit system apps like the Google Playstore."`（“近期 Android 更新后，通过 ADB/Shizuku 编辑其他应用内存所必需；编辑 Google Play 商店等系统应用也需要它。”）

#### 阶段 2：冷启动全屏 WebView 显性教唆忽视风险并引导三步开启无障碍

* **行为序列与强迫交互**：
  1. 用户冷启动主入口 `com.ilmybnlapp.apk.main` 后，`onCreate` 依次调用 `_create_act_data` 与 `_create_ui2`，直接加载全屏 WebView（挂载 B4A `DefaultJavascriptInterface` JS 桥），不提供任何跳过、取消或关闭出口，页面底部仅有一个蓝色的 `"Continue"`（或 `"Apri le impostazioni"`）主按钮。
  2. 在英语版 `Shizuku LP Integration` 页面中，文案明确教唆用户忽视系统无障碍权限的风险说明，谎称应用并不使用读屏与模拟点击功能，只是为了让 Android 允许修改其他应用内存与系统应用才必须开启该服务；页面下方以 1–3 步编号指导用户打开设置、进入 `"Downloaded Services"` 或 `"Installed Services"` 并激活 `"Star Patcher"`。
  3. 在真机/模拟器无网络环境下点击 `"Continue"` 后，页面反复弹出仅带单一 `"OK"` 按钮（无取消键）的 `"No internet"` 阻断对话框。正常联网点击后，JS 桥触发 `_lblsettings_click` → `_check_data` → `ResumableSub_check_data#resume`，在检测到 `isAccessibilityServiceEnabled` 为 `false` 后直接发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 跳转。
* **真实诱骗原话 / 界面文案**：

> **【英语引导页教唆忽视无障碍风险与分步操作原话（`assets/pg-en.html` 及真机实采画面）】**
> * `"Click the \"Continue\" button and follow the steps to enable the service. The normal functions of the service (reading the screen and emulating taps) is not used by this app, but the service must exist for android to let us edit other apps memory and edit any system apps."`（“点击「继续」按钮并按步骤启用该服务。本应用并不使用该服务的正常功能（读取屏幕与模拟点击），但为了让 Android 允许我们编辑其他应用内存和系统应用，该服务必须存在。”）
> * `"1 Open settings"`（“1 打开设置”）
> * `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."`（“2 在无障碍设置中，打开「已下载的服务」或「已安装的服务」部分。”）
> * `"3 Activate the \"Star Patcher\" option."`（“3 激活「Star Patcher」选项。”）
> * 按钮：`"Continue"`（“继续”）
>
> **【通用配置分步教学文案（`assets/design.txt`，小米机型通过 `assets/designxiaomi.txt` 将服务列表名称替换为“已下载的服务”）】**
> * `"Enable Accessibility Service to enable Shizuku integration — 1- Open 'Installed Services' 2- Find <app> 3- Set Switch ON — Open Settings"`（“启用无障碍服务以启用 Shizuku 集成——1-打开「已安装的服务」 2-找到本应用 3-把开关打开——打开设置”）
>
> **【运行期无网环境阻断弹窗（`5fc08b4c4197` 真机实采画面）】**
> * `"No internet"`（“无网络连接”）
> * `"Please make sure you are connected to the internet"`（“请确保您已连接到互联网”）
> * 按钮：`"OK"`（“确定”，无取消按钮）

![阶段 2 实景（本机实拍）：Copybara（Star Patcher）真机运行冷启动全屏 WebView 展示「Shizuku LP Integration」三步教学页及「No internet」单按钮阻断循环](../../../../assets/samples/android/5fc08b4c4197_utg_storyboard.png)

#### 阶段 3：系统无障碍页杀毒文案错配伪装、5 秒节流通知轰炸与全屏悬浮遮罩催权

* **行为序列与强迫交互**：
  1. 跳转进入系统 `ACCESSIBILITY_SETTINGS` 列表后，`.backgroundservice` 在列表中的显示名称为 `Star Patcher`，但 `res/values/strings.xml` 中的 `accessibility_service_description` 却无视英语界面的 Shizuku 借口，统一使用**意大利语杀毒防护文案**谎称用于搜索和拦截病毒。此外，`res/xml/accessibility_service_config.xml` 中的 `settingsActivity` 刻意指向不存在的 `com.com.android.rr.main`。
  2. 若用户未授权即返回或切走，后台服务 `backgroundservice._service_create` 中的 `_checkifserviceisenabled` 会持续检测无障碍状态，一旦未开启便通过 `CallSubDelayed2` 重新拉起无障碍设置跳转，同时调用 `_createnotification_alert` 以 5 秒节流周期（`_periodbetween`）反复推送带提示音与震动的通知，点击通知落地 `forc_activateacc` 继续强迫开启权限；另内置 `perm_notiacc`、`perm_activateoverlay`、`perm_startactwritesy`、`perm_unknownapps` 与 `openapp_sett`（跳转 `ACTION_APPLICATION_DETAILS_SETTINGS` 应用详情页）承接其余受限权限申请。
  3. 攻击者还可通过远端 Broker 指令调用 `_ws_send_lockscreen_overlay_url` → `_samsung_overlay_pans_url`，利用 `WindowManager.addView`（`TYPE_APPLICATION_OVERLAY` / 旧版 `2002`）在屏幕上方叠加偏移且超高的全屏悬浮 WebView 遮罩（`y=-250`、高度 `+400`，具体引导页面内容由远端 URL 下发），并强制将设备 `screen_brightness` 设为 `1` 拉满亮度持续催办。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述（`res/values/strings.xml` `accessibility_service_description`）】**
> * `"Consente al sistema di proteggere il dispositivo, utilizza gli eventi di accessibilità per cercare i virus e bloccarli."`（“允许系统保护本设备，使用无障碍事件查找并拦截病毒。”）
>
> **【拒权返回后 5 秒循环催办通知（`com.ilmybnlapp.apk.backgroundservice#_checkifserviceisenabled`）】**
> * 标题：`"Important"`（“重要”）
> * 正文：`"Activate Permission"`（“激活权限”）

![阶段 3 实景（同机制系统界面参照）：Android 系统 Accessibility 已下载服务列表、服务详情页及「Allow ... to have full control of your device?」系统终态授权确认框参考流转](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：获权后启动注入下载模块与持久化远控驻留

* **行为序列与强迫交互**：
  1. 一旦用户开启 `Star Patcher` 无障碍服务，`backgroundservice._service_create` 立即完成初始化并持有 `WakeLock` 持久化驻留，同时拉起 `inj_dnlader`、`inj_dnlader2` 与 `managerservice` 等注入下载及远程管理服务。
  2. 结合 `accessibility_service_config.xml` 申请的 `typeAllMask`、`canRetrieveWindowContent=true`、`flagRetrieveInteractiveWindows` 及全局动作/设置监听能力（`GLOBAL_BACK/HOME/RECENTS`、`WATCH_SETTINGS`、`WATCH_PKG_INSTALLER`），配合声明的 `BIND_DEVICE_ADMIN`、短信/通话/通讯录/录音/相机及安装未知应用权限，木马可在后台监听设置页与安装器界面，实施远控指令执行与敏感数据窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`res/xml/accessibility_service_config.xml` 与组件身份背离**：
  * 服务声明类名 `com.ilmybnlapp.apk.backgroundservice`，静态配置 `canRetrieveWindowContent="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`，事件掩码覆盖全量界面事件（`typeAllMask`）与 `flagRetrieveInteractiveWindows`。
  * `settingsActivity` 指向虚构包名 `com.com.android.rr.main`，并通过大量近义混淆组件（如 `perm_*`、`inj_dnlader`、`faknotiactivity` 等）掩护真实入口。
* **DEX 静态提取的核心代码锚点**：
  * **跨语种模板动态换标**：`com.ilmybnlapp.apk.main#_create_ui2` 按系统语言读取 `assets/pg-it.html` / `pg-en.html` / `pg-es.html` / `pg-de.html`，动态替换 `Chrome Update` / `Google Chrome` 占位符并注入自身图标 Base64；`_design2_map_strings` 读取 `assets/design.txt` 与针对小米的 `assets/designxiaomi.txt`。
  * **JS 桥跳转与 5 秒循环催办**：`com.ilmybnlapp.apk.main#_lblsettings_click` → `_check_data` → `ResumableSub_check_data#resume` 检测无障碍状态并拉起 `android.settings.ACCESSIBILITY_SETTINGS`；`com.ilmybnlapp.apk.backgroundservice#_checkifserviceisenabled` 与 `#_createnotification_alert` 实现 5 秒节流通知重弹，点击跳转 `forc_activateacc`。
  * **远端全屏悬浮遮罩与强提亮**：`com.ilmybnlapp.apk.backgroundservice#_ws_send_lockscreen_overlay_url` 接收远端 Broker 下发 URL，调用 `#_samsung_overlay_pans_url` 以 `TYPE_APPLICATION_OVERLAY`（2032/2002）挂载全屏启用 JS 的 WebView 遮罩（`y=-250`，高度 `+400`）并将 `screen_brightness` 强制写为 `1`。
* **本地磁盘资产统计**：APK 内共含 1 个未加壳 DEX（`5,169,520` 字节），内嵌 HTML/JS 资产 `12` 份。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无对应单一公开事件报告链接（本档案为 `MalwareBazaar` 在野实样静态逆向与真机实采分析）
* **真实下载样本**：
  * 样本来源：`MalwareBazaar`（`MalwareBazaar_2022_2026` 样本池）
  * 样本 SHA-256：`5fc08b4c4197d94016ec27e3cf09d4943891921519b489ade3c9494d71fe4715`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Copybara_5fc08b4c4197d940.apk`
