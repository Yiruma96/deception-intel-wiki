# [sample] Android Copybara 仿冒意大利邮政银行（My Poste）运行期动态换标 HTML 木马实样（61d38064）

* **攻击类型**：移动网银覆盖层钓鱼与无障碍滥用（冷启动全屏本地 HTML 假更新引导 + 运行期字符串/图标动态替换 + 回调重跳循环 + 链式多权限收割与加密二阶段覆盖）
* **活跃时间与地区**：2025 年 · 意大利（针对意大利邮政银行 My Poste 用户） · 单包实样取证
* **涉事软件与样本**：伪装应用「`My Poste`」（仿冒意大利邮政银行服务与 Google Chrome 浏览器更新） · 包名 `com.yymcbqm.nssaqwb` · 目标版本 `SDK 33` · 恶意家族 `Copybara` · 签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California`（泄露 AOSP 测试密钥） · 声明 46 项（Manifest 实测 35 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`QUERY_ALL_PACKAGES`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` · 无障碍服务类 `.backgroundservice` · 体积 `12,048,264` 字节 · SHA-256 `61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60` · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_61d3806415988b20.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒邮政银行诱装与冷启动模拟器对抗

* **行为序列与强迫交互**：
  1. 恶意安装包对外使用意大利邮政银行服务名称「`My Poste`」（包名 `com.yymcbqm.nssaqwb`，`targetSdk 33`，泄露 AOSP 测试公钥签名）。
  2. 用户点击桌面图标启动 Launcher Activity `.main` 后，`onCreate` 阶段立即调用 `_create_act_data()` 进行模拟器检测；若命中模拟器环境，应用弹出 Toast `"App can't work on Emulators"` 后随即调用 `ExitApplication` 退出以规避沙箱分析。
  3. 真机环境下，`_create_act_data()` 检查 `!_isactive_acc()` 判定无障碍尚未启用，先弹出拼接 Toast 提示启用 `My Poste` 服务，随后在 `_intdesignver == 0` 分支调用 `_create_ui2()`（另有 `_create_ui3()` 读取 `design.txt`/`designxiaomi.txt` 的原生备用分支）。
* **真实诱骗原话 / 界面文案**：

> **【反模拟器提示与冷启动 Toast 引导文案】**
> * `"App can't work on Emulators"`（应用无法在模拟器上运行——仅模拟器分支触发）
> * `"Open Installed Services, Enable My Poste service"`（打开已安装的服务，启用 My Poste 服务）

#### 阶段 2：全屏本地 HTML 动态换标假更新教程与强制联网

* **行为序列与强迫交互**：
  1. `_create_ui2()` 使用 `WebViewWrapper` 以 100% 宽高全屏覆盖 `main` Activity 并置顶（`BringToFront`），按系统语言从 `assets/pg-{en,it,es,de,pt,se,fl,gr}.html` 加载本地 HTML 教程（HTML 头部声明 `lang="tr"`，内嵌 `[ddd]` 背景 JPEG、`logo` 与 `loading.gif` 等 base64 图片）。
  2. 静态 HTML 原文为「`Chrome Update` / `Update your Google Chrome.`」四步安装教程；运行期在 `LoadHtml(strReplace3)` 前，代码执行 `replace("Chrome Update", B4AApplication.getLabelName())` 与 `replace("Google Chrome", B4AApplication.getLabelName())`，将标题与待激活选项统一改写为 `My Poste`，并将 `appiconhere` 替换为应用自身图标 base64（若直接从包内静态提取 HTML，图标位则呈未注入状态且标题仍显示 `Chrome Update`）。
  3. 页面仅提供一个唯一蓝色 `Continue`（不同语种对应本地化文本）按钮，无取消、关闭或跳过出口；点击后进入 `main$ResumableSub_check_data#resume`，若无网络则弹出 `"No internet"` 对话框阻断并强制联网。
* **真实诱骗原话 / 界面文案**：

> **【全屏本地 HTML 假更新教程原文（英文 `pg-en.html`、意大利语 `pg-it.html` 及包内实提希腊语 `pg-gr.html`）】**
> * `"Chrome Update"` / `"Update your Google Chrome."` / `"Click the \"Continue\" button and follow the installation steps."` / `"1 Open settings"` / `"2 In Accessibility, open the \"Downloaded Services\" or \"Installed Services\" section."` / `"3 Activate the \"Google Chrome\" option."` / `"4 Continue"`（Chrome 更新 / 请更新你的 Google Chrome。/ 点击「继续」按钮并按安装步骤操作。/ 1 打开设置 / 2 在无障碍中打开「已下载的服务」或「已安装的服务」 / 3 激活「Google Chrome（运行期替换为 My Poste）」选项 / 4 继续）
> * `"Chrome Update"` / `"Aggiorna il tuo Google Chrome."` / `"Fare clic sul pulsante \"Continua\" e seguire i passaggi di installazione."` / `"1 Apri le impostazioni"` / `"2 In Accessibilità, apri la sezione \"Servizi scaricati\" o \"Servizi installati\"."` / `"3 Attiva l'opzione \"Google Chrome\"."` / `"4 Continua"`（意大利语版：Chrome 更新 / 请更新你的 Google Chrome。/ 点击「继续」按钮并按安装步骤操作。/ 1 打开设置 / 2 在无障碍中打开「已下载的服务」或「已安装的服务」。/ 3 激活「Google Chrome」选项。/ 继续）
> * `"Chrome Update"` / `"Ενημερώστε το Google Chrome σας."` / `"Κάντε κλικ στο κουμπί \"Συνέχεια\" και ακολουθήστε τα βήματα εγκατάστασης."` / `"1 Ανοίξτε τις ρυθμίσεις"` / `"2 Στην Προσβασιμότητα, ανοίξτε την ενότητα \"Ληφθείσες υπηρεσίες\" ή \"Εγκατεστημένες υπηρεσίες\"."` / `"3 Ενεργοποιήστε την επιλογή \"Google Chrome\"."` / `"Να συνεχίσει"`（希腊语版实提页面：Chrome 更新 / 请更新您的 Google Chrome。/ 点击「继续」按钮并按照安装步骤操作。/ 1 打开设置 / 2 在无障碍中打开「已下载的服务」或「已安装的服务」部分。/ 3 激活「Google Chrome」选项。/ 继续）
>
> **【强制联网弹窗文案（`ResumableSub_check_data#resume` case 6）】**
> * `"No internet"` / `"Please make sure you are connected to the internet"`（无网络 / 请确认已连接互联网）

![阶段 2 实景（本机静态提取）：包内提取的希腊语假 Chrome 更新本地 HTML 界面，顶部图标位为未注入前的裂图占位符，正文给出 3 步开启无障碍指引及唯一蓝色「Να συνεχίσει」（继续）按钮](../../../../assets/samples/android/61d380641598_apk_webview_overlay.png)

#### 阶段 3：跳转系统无障碍设置、反病毒描述错配与回调重跳循环

* **行为序列与强迫交互**：
  1. `main$ResumableSub_check_data#resume`（case 10）与 `main._istheaccessibilityserviceenabled` 检测 `isAccessibilityServiceEnabled` 为 `false` 后，调用 `Common.StartActivity` 发起 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 直跳系统无障碍列表。
  2. 系统列表中 `.backgroundservice` 条目名称为 `My Poste`，但 `android:description` 与 `android:summary` 却显示 `res/values/strings.xml` 第 3 行的意大利语反病毒保护话术（同句重复两遍），既与前端“浏览器更新”话术自相矛盾，又与桌面邮局品牌语义完全脱节；服务配置同时索取 `typeAllMask`、`canRetrieveWindowContent=True`、`canPerformGestures=True`、`flagRetrieveInteractiveWindows` 全局读取与手势控制能力。
  3. 样本未针对 Android 13+「受限设置」提供右上角菜单解锁教程；由于 `ResumableSub_check_data#resume` 在 `backgroundservice` 的 `connect_to_server_broker`、`get_myipaddress` 等后台回调中被反复调用，只要无障碍未开启（记录 `isAccActive : false`），用户返回应用后即被再次拉起跳转 `ACCESSIBILITY_SETTINGS`。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项意大利语反病毒伪装描述（`res/values/strings.xml#L3`）】**
> * `"Consente al sistema di proteggere il dispositivo, utilizza gli eventi di accessibilità per cercare i virus e bloccarli. (Consente al sistema di proteggere il dispositivo, utilizza gli eventi di accessibilità per cercare i virus e bloccarli)."`（允许系统保护本设备，使用无障碍事件查找并阻止病毒。（同句重复一遍））

#### 阶段 4：链式索权、加密二阶段载荷装载与网银覆盖窃密

* **行为序列与强迫交互**：
  1. 获权后 `ResumableSub_check_data#resume` 立即执行 case 21 `Common.StartService(backgroundservice)`；若设备为 `SDK >= 34` 且缺少后台定位权限，触发 case 19 跳转 `android.settings.LOCATION_SOURCE_SETTINGS` 链式索取后台定位；当 `ispreinjallfls` 为真时触发 case 24 启动 `inj_dnlader` 载荷服务。
  2. Manifest 另预设大量统一使用 `My Poste` 标签的权限向导 Activity（`.perm_activateoverlay`、`.perm_startactdevmang`、`.perm_unknownapps`、`.req_all_perms`、`.forc_activateacc`），分别用于诱导开启悬浮窗、设备管理器、未知来源应用安装等权限；且 DEX 中包含 `GLOBAL_BACK`、`GLOBAL_HOME`、`GLOBAL_RECENTS`、`PERFORM_GLOBAL_ACTION`、`WATCH_SETTINGS` 相关防撤权组件能力。
  3. 二阶段加密载荷 `assets/encrypted_dex.zip` 与 `_strapp_url` 远程 URL 分支在运行期接管后，可在监测到目标银行/邮政 App 切前台时压栈 WebView 登录及卡密核验覆盖层，并利用短信、通讯录、通话、录音等权限窃取凭据与验证码。
* **真实诱骗原话 / 界面文案**：原文未披露加密载荷解密后或 `_strapp_url` 远端页面具体文本。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列监测目标应用切前台后压栈的通用 WebView 登录覆盖层参照（画面实景：Hey, Login Now 标题、Employee ID 输入框、Next 按钮、Forgot password? 链接及蓝色人像图标过渡帧）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列二阶段银行卡信息核验 WebView 覆盖层参照（画面实景：Enter card details 标题、各大卡组织图标、Card number 输入框及蓝色 Continue 按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **基础架构与混合载荷**：B4A 框架开发，含 2 个未加壳主 DEX（总计 `15,270,332` 字节），内嵌 12 份 HTML/JS 资产（`assets/pg-{en,it,es,de,pt,se,fl,gr}.html` 等）以及用于混淆的 `assets/design.txt` / `designxiaomi.txt`；二阶段载荷以密文形式藏于 `assets/encrypted_dex.zip`，另存在 `_strapp_url` 远程 URL 打开分支。
* **多语言与运行期动态换标机制**：
  * HTML 源码声明 `lang="tr"`，内容却随系统语言切换英/意/西/德/葡/瑞/芬/希多语版本；
  * `main#_create_ui2` 在加载本地 HTML 前执行字符串替换 `replace("Chrome Update", B4AApplication.getLabelName())`、`replace("Google Chrome", B4AApplication.getLabelName())` 及 `appiconhere` base64 图标替换，使同一份模板可批量伪装成任意银行或邮局服务；
  * 无障碍配置 `res/xml/accessibility_service_config.xml` 声明 `typeAllMask`、`canRetrieveWindowContent=True`、`canPerformGestures=True`、`flagRetrieveInteractiveWindows`，而 `isAccessibilityTool` 为 `False`。
* **关键代码与资源锚点**：
  * 冷启动入口与模拟器阻断：`com.yymcbqm.nssaqwb.main#_create_act_data`
  * 全屏 HTML 动态换标：`com.yymcbqm.nssaqwb.main#_create_ui2` + `assets/pg-en.html`
  * 设置跳转、重跳循环与二阶段启动：`com.yymcbqm.nssaqwb.main$ResumableSub_check_data#resume`、`main#_istheaccessibilityserviceenabled`
  * 链式权限向导组件：`.perm_activateoverlay`、`.perm_startactdevmang`、`.perm_unknownapps`、`.req_all_perms`、`.forc_activateacc`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部权威网页报告链接（本档案基于 `MalwareBazaar` 在野实样及本地 APK 反编译取证构建，关联主事件为 `[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML`）。
* **真实下载样本**：
  * 样本家族：`Copybara`（`MalwareBazaar_2022_2026` 样本池）
  * 完整 SHA-256：`61d3806415988b203fdb11594836203501b956c01b7c551e8dff307e2b46eb60`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Copybara_61d3806415988b20.apk`
  * 本地分析归档路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Copybara__61d3806415.apk`、`无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/03_未跑通_仅静态审计/Copybara__61d3806415/静态审计报告.md`
