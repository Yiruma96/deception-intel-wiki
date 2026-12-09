# [sample] SpyNote 远控木马伪装 Avast 诱导开启 Android 无障碍服务与后台常驻实测样本（produces.amber.ultra / 94a3b1fc）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用与远控木马（设备管理器防卸载 + 跨窗通知催权）
* **活跃时间与地区**：2025-01-29（MalwareBazaar 首次捕获）· 在野公开样本（界面采用英语引导话术，内置 Yandex 静态地图接口）
* **涉事软件与样本**：伪装应用 `Avast`（原始文件名 `Avastavv.apk`、体积 `40,509,787` 字节）；包名 `produces.amber.ultra`（主组件路径前缀 `produces.amber.bmhdormajmedhcyhihvutwwngtdaildnxsqxavxqtsykrxeojs2`）；恶意家族 `SpyNote`（归属 `SpyNote / SpyMax` 家族，含 `CraxsBrowser` 远控组件）；外联及代码特征 URL `https://github.com/REAndroid/APKEditor`、`https://static-maps.yandex.ru/1.x/?ll=%.6f`；高危权限（共声明 31 项权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`FOREGROUND_SERVICE`）；SHA-256 `94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_94a3b1fc8303_94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1.zip`（密码 `infected`）及 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_94a3b1fc83032323.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒杀毒品牌入驻与初始化

* **行为序列与强迫交互**：
  1. 样本以知名安全软件 `Avast`（`Avastavv.apk`）为桌面名称与图标伪装诱骗受害者下载安装（`minSdk=21`、`targetSdk=29`）。
  2. 安装后通过 `MainActivity`、`WakeupActivity` 与 `initializeService` 启动驻留，准备引导进入无障碍及设备管理器授权流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：应用内仿系统无障碍引导页诱导点击

* **行为序列与强迫交互**：
  1. 应用运行后弹出全屏仿系统无障碍教程页（对应 `activity_req_access.xml`、`miui_access_act.xml` 等布局），页面顶部仿照系统设置栏显示 `Accessibility` 与灰色开关及手指点击示意图标，中部展示橙色 `Avast` 图标。
  2. 页面中央以深蓝色背景高亮列出三步开启指引，要求用户点击底部蓝色 `Enable` 按钮前往系统「已下载服务」中启用 `Avast`。
* **真实诱骗原话 / 界面文案**：

> **【应用内仿系统无障碍引导页文案（本样本实采截图核验）】**
> * `"Accessibility"`（无障碍，仿系统顶部栏标题）
> * `"This App Request Accessibility Service: • Click on Enable • Go to Downloaded Service • Enable [Avast]"`（本应用请求无障碍服务：• 点击 Enable • 前往已下载服务 • 启用 [Avast]）
> * `"Enable"`（启用，底部蓝色操作按钮）

![阶段 2 实景（本机实拍）：SpyNote 伪装 Avast 展示应用内仿无障碍引导页，呈现橙色图标、深蓝底三步英文指引与蓝色 Enable 按钮](../../../../assets/samples/android/94a3b1fc8303_emu_step1.png)

#### 阶段 3：系统设置页跨窗悬浮通知压栈与后台保活催权

* **行为序列与强迫交互**：
  1. 当用户跳转至系统无障碍服务列表页时，同序列攻击行为会在系统设置页顶部并发压栈白色悬浮通知卡片（提示「更新 / 需要注意」）持续催促授权，并联动请求忽略电池优化（`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`）允许应用始终在后台运行，同时通过 `RequestAdmin`、`RequestInstallPrim` 等组件申请设备管理器与安装包安装权限。
  2. 获权后立即启动黑屏或悬浮遮罩（`FloatingView`）并阻断返回，阻止用户撤回权限。
* **真实诱骗原话 / 界面文案**：

> **【系统设置页跨窗催权与后台保活授权文案（同序列机制实景参照截图核验）】**
> * `"Update"` / `"Attention required"`（更新 / 需要注意，系统设置页顶部叠加通知卡片）
> * `"Let app always run in background? Allowing Install-app to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（是否允许应用始终在后台运行？允许始终在后台运行可能会缩短电池续航。您稍后可在“设置 > 应用和通知”中更改此设置。按钮：`"Deny"` / `"Allow"`）

![阶段 3 实景（同序列机制参照）：系统无障碍列表页顶部叠加 Update / Attention required 跨窗通知卡片，中央弹出后台常驻授权弹窗（含 Deny / Allow 按钮）](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：全功能远控窃密与防卸载驻留

* **行为序列与强迫交互**：
  1. 无障碍服务（`AccessService`）启用后，木马联动 `KeyboardService`、`LocationService`、`CameraHandler`、`RequestScreenCap`、`CraxsBrowser`、`FirewallServices` 与 `MyJobService`、`BackgroundWorker` 在后台持续运行。
  2. 实施键盘记录、屏幕采集、前后摄像头偷拍、短信读写与发送、通讯录窃取、地理位置回传及恶意应用安装，并借助设备管理器（`RequestAdmin`）与 `RequestUninstall` 相关机制对抗卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与高危权限（共声明 31 项权限）**：
  * 应用显示名 `Avast`，包名 `produces.amber.ultra`，`minSdk=21`、`targetSdk=29`（未包含 Flutter `libapp.so`、UniApp 及内置 WebView 资产）。
  * 核心敏感权限包括：`android.permission.CALL_PHONE`、`android.permission.CAMERA`、`android.permission.FOREGROUND_SERVICE`、`android.permission.READ_CONTACTS`、`android.permission.READ_SMS`、`android.permission.RECORD_AUDIO`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.SEND_SMS`、`android.permission.SYSTEM_ALERT_WINDOW`。
* **无障碍配置与布局文件锚点**：
  * `resources.arsc/layout/activity_req_access.xml`
  * `AndroidManifest.xml/layout/miui_access_act.xml`（含 MIUI 专属引导布局）
  * `AndroidManifest.xml/xml/accessdiecrip.xml`
  * `classes.dex/xml-v22/accessdiecrip.xml`
* **核心组件拓扑**：
  * **Activities**：`produces.amber.bmhdormajmedhcyhihvutwwngtdaildnxsqxavxqtsykrxeojs2.RequestAdmin`、`installupdate`、`MainActivity`、`seyzoofftdvqmzujpzrnvvtyzyyovqgtcszoiyvtgxfaymsjxr20`、`FloatingView`、`wjbcywllmqlrhvwntgrydibuivuhvvehktwvjkzeoefmbsvsne4.CraxsBrowser`、`CameraActvity`、`RequestScreenCap`、`SecondActivity`、`WakeupActivity`、`RequestUninstall`、`RequestInstallPrim`。
  * **Services**：`produces.amber.bmhdormajmedhcyhihvutwwngtdaildnxsqxavxqtsykrxeojs2.bfrqdvnljrajsmtgatcfbrffxetddderenfkexkbbznmluqiri3.LocationService`、`MyJobService`、`AccessService`、`BackgroundWorker`、`fpamecjtdiiagxwytwqeokjohzzmscsofxpitkaimgimvxwwld38`、`FirewallServices`、`KeyboardService`、`initializeService`、`produces.amber.bmhdormajmedhcyhihvutwwngtdaildnxsqxavxqtsykrxeojs2.ncucydzeolnlmrvmgzsluovzmtlhrsabtholfgryhqyfjavbvl27ture`、`produces.amber.bmhdormajmedhcyhihvutwwngtdaildnxsqxavxqtsykrxeojs2.wjbcywllmqlrhvwntgrydibuivuhvvehktwvjkzeoefmbsvsne4.CameraHandler`。
* **代码提取特征 URL 与语义关键词**：
  * 提取的外部 URL：`https://github.com/REAndroid/APKEditor`、`https://static-maps.yandex.ru/1.x/?ll=%.6f`
  * DEX 字符串命中关键词：`accessibility, 无障碍, update, 更新, password, pin, cvv, otp, usdt, trc20, wallet, install, overlay, chrome, security, verify, bank, loan, credit`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（SHA-256: 94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1）](https://bazaar.abuse.ch/sample/94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1)
  * 样本静态提取关联 URL：[APKEditor（GitHub）](https://github.com/REAndroid/APKEditor)、[Yandex Static Maps 接口模板](https://static-maps.yandex.ru/1.x/?ll=%.6f)
* **真实下载样本**：
  * MalwareBazaar：[https://bazaar.abuse.ch/sample/94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1](https://bazaar.abuse.ch/sample/94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1)
  * SHA-256：`94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/SpyNote_94a3b1fc8303_94a3b1fc830323234f5ac6e69cf0840507c23e15bee5c8c3aa86fddaf61ef8b1.zip`（密码 `infected`）
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_94a3b1fc83032323.apk`
