# [事件] Hqwar加壳投放器伪装Google Play Protect与运营商服务更新诱开无障碍投放银行木马案

* **攻击类型**：Android 高危权限诱导 / 多态加壳投放器（Dropper）与无障碍服务滥用（银行木马及云端 DEX 加载载体）
* **活跃时间与地区**：2016 年（`Tordow` 关联样本）至 2019–2020 年（`Hqwar` 与 `Wotby` 活跃样本）；面向全球、欧洲（含奥地利等德语区支付品牌 `PayLife` 目标）及土耳其（`Servis Güncellemesi` 运营商与金融服务更新目标）Android 用户。（原始公开报告未披露具体总发案数与涉案金额）
* **涉事软件与样本**：
  * **Hqwar 变体 1（冒充 Google Play Protect）**：应用桌面名 `Google Play Service`，无障碍服务名 `Google Play Protect`，包名 `com.fqaqkdwn.uhkshvhv`（2019 年，`targetSdk 28`，416,091 字节），服务类名 `com.fqaqkdwn.uhkshvhv.IFBInWN`，Application 入口 `com.ianigyp.nranmg.RUptMi`；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`；SHA-256：`7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6` · 本地总库路径：[Hqwar_7c2edd827709df4a.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_7c2edd827709df4a.apk)
  * **Hqwar 变体 2（冒充土耳其语“服务更新”）**：应用桌面名与无障碍服务名均为 `Servis Güncellemesi`，包名 `com.xhqlob.doscby`（2019 年，615,917 字节），服务类名 `com.xhqlob.doscby.qxRjxBp`，Application 入口 `com.ertinsit.lcipdp.iemSotG`；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CALL_PHONE`；SHA-256：`579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5` · 本地总库路径：[Hqwar_579fe1f6a9991a92.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_579fe1f6a9991a92.apk)
  * **Hqwar 变体 3（仿冒 `android.support` 命名空间）**：应用桌面名与无障碍服务名均为 `Servis Güncellemesi`，包名 `com.wdgrlnjoufx.qdlijknlopte`（2019 年，611,691 字节）；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`；SHA-256：`d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03` · 本地总库路径：[Hqwar_d20e9a10e37a3109.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_d20e9a10e37a3109.apk)
  * **Hqwar 变体 4（冒充欧洲支付品牌 PayLife）**：应用桌面名 `PayLife Kartensicherheit`，无障碍服务名 `PayLife`，包名 `com.pagkijxim.tycdlm`（2019 年，466,620 字节）；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`；SHA-256：`89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270` · 本地总库路径：[Hqwar_89f6e2ecfbd60f4e.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_89f6e2ecfbd60f4e.apk)
  * **关联样本 Tordow（云端 DEX 加载器）**：桌面名 `Android Security Update`，启动 Activity 名 `Android Policy Monitor`，无障碍服务名 `com.API2.DummyAccessibility`，包名 `com.example.raccoonapi2`（2016 年，`targetSdk 23`，265,768 字节），签名证书 `CN=Android Debug, O=Android, C=US`；硬编码 C2：`http://5.45.70.34/cryptocomponent.1`（及 `.md5`）；高危权限：`BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`；SHA-256：`c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50` · 本地总库路径：[Tordow_c86f3ea9002ca83f.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Tordow_c86f3ea9002ca83f.apk)
  * **关联样本 Wotby（白牌 ODM 证书伪装系统设置）**：桌面名 `Settings`，包名 `com.android.settings`（2020 年，`targetSdk 25`，37,823,070 字节），声明 `sharedUserId="android.uid.system"` 与 `coreApp="true"`，签名证书 `Email=teleepoch@teleepoch.com, CN=teleepoch, OU=SoftwareDept, O=Teleepoch, L=Shenzhen`；高危权限：`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`READ_CONTACTS`、`CALL_PHONE`（78 项系统级权限声明）；SHA-256：`fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed` · 本地总库路径：[Wotby_fe1e6cff49e218e2.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Wotby_fe1e6cff49e218e2.apk)
  * **关联样本 Pipe（系统级插件加载器）**：冒用 `com.android.settings` 与 `android.uid.system` 及泄露 AOSP 测试密钥云端加载二阶段 DEX；SHA-256：`11879714f901affc81bcd739056f3854e1aedebebe2a10bdea6aaaf6187ea53a` · 本地总库路径：[Pipe_11879714f901affc.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Pipe_11879714f901affc.apk)

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高伪装入口投递与冷启动脱壳 / 自隐身驻留

* **行为序列与强迫交互**：
  1. 攻击者面向不同区域金融与移动用户群体，将投放器（Dropper）分别伪装为 Google 官方安全组件（`Google Play Service` / `Google Play Protect`）、土耳其语运营商或系统更新程序（`Servis Güncellemesi`）、奥地利等欧洲地区支付安全工具（`PayLife Kartensicherheit`），或系统核心应用（`Android Security Update`、`Settings`）。
  2. 在 `Hqwar` 系列样本中，所有业务类、无障碍服务实现、引导弹窗与跳转逻辑均被剥离出明文 `classes.dex`。应用冷启动后先于任何界面触发 `Application.onCreate()`：
     * `7c2edd82` 经 `com.ianigyp.nranmg.RUptMi.onCreate` 读取 19 字节指针文件 `unknown/include/last.b16`，定位并调用 32 个同名重载混淆方法 `kBSUFVbtSvlb` 解密运行高熵密文 `unknown/include/monthly.b32`（188,346 字节）。
     * `579fe1f6` 经 `com.ertinsit.lcipdp.iemSotG.onCreate` 调用脱壳桩 `FVMTRPjXwtPN.GNiTtOAS` 读取 `unknown/templates/.config` 指向的 `unknown/templates/main.tpl`（233,208 字节高熵密文）。
     * `d20e9a10` 将真实反射装配类藏入仿冒官方支持库的 `android.support.*` 命名空间；`89f6e2ec` 则在启动时从字节数组解密并反射装载二阶段模块。
  3. 在同源对比样本中，`Wotby`（`fe1e6cff`）以深圳白牌方案商 `Teleepoch` 证书签发 `com.android.settings`，通过 `activity-alias`（`Settings`）抢占桌面启动器与 `android.settings.SETTINGS` 入口，冷启动由 `com.sek.dap.Apps.onCreate()` 解密 `/.err8.log` 并将 `/.e9.jar`、`/.e9.dex` 通过 `BaseDexClassLoader` 注入 `pathList`；`Tordow`（`c86f3ea9`）则在 `com.API2.MainActivity.onCreate` 中立即调用 `PackageManager.setComponentEnabledSetting(..., COMPONENT_ENABLED_STATE_DISABLED, DONT_KILL_APP)` 禁用自身桌面图标并执行 `Intent(ACTION_MAIN, CATEGORY_HOME)` 跳回桌面，后台由 `My2Service` 与 `Loader.run` 持续从 `http://5.45.70.34/cryptocomponent.1` 拉取并解密 `DEX_API.apk`（`com.raccoon.Accessibility`）。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面图标与入口伪装文案】**
> * `"Google Play Service"`（Google Play 服务 — `Hqwar` 样本 `7c2edd82` 桌面显示名）
> * `"Servis Güncellemesi"`（服务更新 — `Hqwar` 样本 `579fe1f6`、`d20e9a10` 桌面显示名）
> * `"PayLife Kartensicherheit"`（PayLife 银行卡安全 — `Hqwar` 样本 `89f6e2ec` 桌面显示名）
> * `"Android Security Update"` / `"Android Policy Monitor"`（安卓安全更新 / 安卓策略监控器 — `Tordow` 样本 `c86f3ea9` 桌面名与启动 Activity 名）
> * `"Settings"`（设置 — `Wotby` 样本 `fe1e6cff` 桌面名）

![阶段 1 实景（本机实拍）：Tordow 云端 DEX 加载器（c86f3ea9）在应用抽屉显示 Android Security Update 伪装图标，点击后冷启动自隐藏且无任何应用内界面呈现](../../../../assets/samples/android/c86f3ea9002c_utg_storyboard.png)

#### 阶段 2：冷启动直跳系统无障碍列表与“空描述”盲区诱导

* **行为序列与强迫交互**：
  1. `Hqwar` 二阶段载荷在内存完成解密后，跳过应用内前置说明页或白底提示页，直接拉起系统无障碍设置页 `Settings$AccessibilitySettingsActivity`。
  2. 在系统 `DOWNLOADED APPS`（已下载的服务）列表中，恶意无障碍服务直接冒用系统安全或支付品牌名称，且在配置文件（如 `res/xml/hpgdxqwezny.xml`、`res/xml/vyklwvyuouh.xml`）中**彻底省略 `android:description` 字段**（`Tordow` 则填入无意义占位词 `"description"`）。
  3. 受害者点进服务详情页时，系统仅渲染出服务启用开关与 `"No description provided."`（未提供说明），在缺少功能风险说明的状态下诱导用户开启开关。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表与服务详情页展示文案】**
> * `"Google Play Protect"`（Google Play 保护机制 — `Hqwar` 样本 `7c2edd82` 无障碍服务名）
> * `"Servis Güncellemesi"`（服务更新 — `Hqwar` 样本 `579fe1f6`、`d20e9a10` 无障碍服务名）
> * `"PayLife"`（PayLife 支付服务 — `Hqwar` 样本 `89f6e2ec` 无障碍服务名）
> * `"No description provided."`（未提供说明 — `Hqwar` 样本 `7c2edd82`、`579fe1f6`、`d20e9a10`、`89f6e2ec` 真机详情页因缺失 `android:description` 由系统呈现的空白状态）
> * `"description"`（描述 — `Tordow` 样本 `c86f3ea9` 资源键 `description_that_shows_on_the_accessibility_page` 填入的无意义占位符）

![阶段 2 实景（本机实拍）：Hqwar 样本（7c2edd82）冒充 Google Play Protect 现身系统无障碍列表并触发完全控制设备系统警告框，服务详情页显示 No description provided.](../../../../assets/samples/android/7c2edd827709_utg_storyboard.png)

![阶段 2 实景（本机实拍）：Hqwar 样本（7c2edd82）系统无障碍列表单帧实景，DOWNLOADED APPS 首项展示 Google Play Protect](../../../../assets/samples/android/7c2edd827709_raw_frame.png)

![阶段 2 实景（本机实拍）：Hqwar 样本（d20e9a10）在系统无障碍列表以土耳其语 Servis Güncellemesi（服务更新）呈现且详情页无任何描述](../../../../assets/samples/android/d20e9a10e37a_utg_storyboard.png)

#### 阶段 3：系统高危完全控制警告框与拒权降级转索电池优化白名单

* **行为序列与强迫交互**：
  1. 当点击进入服务开关后，Android 系统弹出标准高危授权确认框，明确提示该服务可读取屏幕全部内容并代为执行操作（`View and control screen` / `View and perform actions`）。
  2. 真机动态实测显示，当受害者在系统完全控制警告框点击 `Deny` 拒绝开启无障碍权限后：
     * `Google Play Protect` 样本（`7c2edd82`）回落桌面呈现优雅停留；
     * 土耳其语 `Servis Güncellemesi` 样本（`579fe1f6`、`d20e9a10`）与欧洲支付品牌 `PayLife` 样本（`89f6e2ec`）**均在 2 秒内无缝切换拉起系统忽略电池优化白名单弹窗（`RequestIgnoreBatteryOptimizations`）**，在桌面上方弹出 `"Let app always run in background?"` 对话框，试图优先获取后台无限驻留与豁免休眠资格，为下一轮定时拉起或诱导授权保留控制权。
* **真实诱骗原话 / 界面文案**：

> **【系统原生授权与电池白名单转跳弹窗】**
> * `"Allow Google Play Protect to have full control of your device?"`（允许 Google Play Protect 完全控制您的设备吗？ — `7c2edd82` 系统高危授权框）
> * `"Allow Servis Güncellemesi to have full control of your device?"`（允许 Servis Güncellemesi 完全控制您的设备吗？ — `579fe1f6`、`d20e9a10` 系统高危授权框）
> * `"Allow PayLife to have full control of your device?"`（允许 PayLife 完全控制您的设备吗？ — `89f6e2ec` 系统高危授权框）
> * `"Let app always run in background? Allowing Servis Güncellemesi to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？允许 Servis Güncellemesi 始终在后台运行可能会缩短电池续航…… — `579fe1f6`、`d20e9a10` 拒权 2 秒后转跳弹窗）
> * `"Let app always run in background? Allowing PayLife Kartensicherheit to always run in the background may reduce battery life."`（允许应用始终在后台运行吗？允许 PayLife Kartensicherheit 始终在后台运行可能会缩短电池续航。 — `89f6e2ec` 拒权 2 秒后转跳弹窗）

![阶段 3 实景（本机实拍）：Hqwar 土耳其语样本（579fe1f6）在无障碍授权弹窗被点 Deny 拒绝后，2 秒内立即转跳系统 Let app always run in background 电池白名单弹窗](../../../../assets/samples/android/579fe1f6a999_utg_storyboard.png)

![阶段 3 实景（本机实拍）：Hqwar 支付伪装样本（89f6e2ec）冒充 PayLife 诱开无障碍并在拒权后立即转跳 PayLife Kartensicherheit 后台保活白名单弹窗](../../../../assets/samples/android/89f6e2ecfbd6_utg_storyboard.png)

#### 阶段 4：无障碍与高危权限协同下的银行木马窃密与界面覆盖

* **行为序列与强迫交互**：
  1. 一旦用户开启无障碍服务，其配置的通配监听（`typeWindowContentChanged | typeWindowStateChanged`、`flagIncludeNotImportantViews`、`flagReportViewIds`）与 `canRetrieveWindowContent=true` 随即生效，持续读取前台银行客户端、应用商店及系统安全界面内容。
  2. 结合 Manifest 同步声明的 `SYSTEM_ALERT_WINDOW`（悬浮窗覆盖）、`PACKAGE_USAGE_STATS`（应用使用统计）、`SMS_DELIVER` / `RECEIVE_SMS` / `SEND_SMS`（短信收发与 OTP 验证码拦截，如 `579fe1f6` 注册 `svzikosxo.XFywTLdKTA` 短信接收器）、`READ_CONTACTS`、`RECORD_AUDIO` 与 `CALL_PHONE`，恶意二阶段载荷可实时窃取银行凭证与双因素短信验证码，并投递透明/全屏覆盖层（如 `Tordow` 包内预置的俄语来电浮层 `res/layout/info.xml` 与 `agreement.xml`）。
* **真实诱骗原话 / 界面文案**：

> **【关联样本内置二阶段掩护/浮层预置文案（`Tordow` `c86f3ea9`）】**
> * `"Android Security Update"` / `"The GNU General Public License is a free, copyleft license for software and other kinds of works."` / `"Accept"`（`res/layout/agreement.xml` 内置免责掩护页与接受按钮）
> * `"Номер телефона звонящего"` / `"Закрыть"`（来电者电话号码 / 关闭 — `res/layout/info.xml` 俄语来电信息全屏浮层）

---

### 真实样本静态逆向与代码对抗特征

* **全量高熵密文包裹与空壳布局对抗（`Hqwar`）**：
  * `7c2edd82` 明文 `classes.dex` 仅含 41 个混淆类（`com.ianigyp.nranmg`、`com.mrbtolwomd`），对 `AccessibilityService`、`DexClassLoader`、`getAssets`、`ACTION_ACCESSIBILITY_SETTINGS` 检索全部零命中；全部 16 个 `res/layout` 文件均为空壳根节点，包内无 `res/values/strings.xml` 与 `assets/` HTML。`RUptMi.onCreate` 经 32 个同名重载方法 `tDrycEXjvZ.kBSUFVbtSvlb` 读取 `unknown/include/last.b16`（19 字节路径指针）解密 `unknown/include/monthly.b32`（188,346 字节，含 4 字节小端长度头 `188342`）。
  * `579fe1f6` 明文 `classes.dex` 仅 26 个类，由 `iemSotG.onCreate` 与 `FVMTRPjXwtPN.GNiTtOAS` 读取 `unknown/templates/.config` 指向的 `unknown/templates/main.tpl`（233,208 字节）。
  * `d20e9a10` 将反射装载与引导逻辑隐藏于仿冒官方支持库的 `android.support` 命名空间。
* **隐身跳板 Activity 阵列与模板残留配置**：
  * `7c2edd82`、`579fe1f6`、`89f6e2ec` 在 `AndroidManifest.xml` 中均声明十余个 `android:label=""`、`android:excludeFromRecents="true"`（或 `Theme.NoDisplay` / `singleTask`）的隐身跳板 Activity（如 `ghahsb.*`），并统一配以 69 字节空白 PNG 图标（`res/drawable/zgcqisxuzp.png`），在任务切换列表与弹窗中呈现无名称空白条目。
  * 无障碍服务 XML 配置（如 `res/xml/hpgdxqwezny.xml`、`res/xml/vyklwvyuouh.xml`）均彻底省略 `android:description` 属性，却在 `android:settingsActivity` 残留无关模板工程路径 `"com.example.root.myapplication.MainActivity"`：
    ```xml
    <!-- res/xml/hpgdxqwezny.xml (Hqwar 7c2edd82) 核心特征还原 -->
    <accessibility-service
        android:accessibilityEventTypes="typeWindowContentChanged|typeWindowStateChanged"
        android:accessibilityFlags="flagIncludeNotImportantViews|flagReportViewIds"
        android:canRetrieveWindowContent="true"
        android:settingsActivity="com.example.root.myapplication.MainActivity" />
    <!-- 完全缺失 android:description，导致系统详情页展示 "No description provided." -->
    ```
* **三方身份割裂与反射/注入装载特征（`Tordow` / `Wotby`）**：
  * `Tordow`（`c86f3ea9`）呈现三套互不一致的身份：桌面名 `Android Security Update`、启动 Activity 名 `Android Policy Monitor`、无障碍服务名 `com.API2.DummyAccessibility`；`DummyAccessibility` 将 `onServiceConnected` 与 `onAccessibilityEvent` 全部反射转发至由 `CryptoUtil.decrypt` 解密 `http://5.45.70.34/cryptocomponent.1` 得到的 `DEX_API.apk` 中的 `com.raccoon.Accessibility` 类。
  * `Wotby`（`fe1e6cff`）以白牌 ODM 厂商 `Teleepoch` 证书签发 `com.android.settings`，利用 `com.sek.dap.a~e` 将加密资产伪装为字体与文本（`assets/ti.ttf`、`assets/wiz.txt`、`/.err8.log`），解密后写盘为 `/.e9.jar`、`/.e9.dex` 并经 `BaseDexClassLoader` / `pathList` 注入后反射调用 `com.sek.apps.AppsDataApplication.initData(Context)`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How Zimperium's z9 Detected Unknown Mobile Malware Overlooked by the AV Industry (Zimperium Labs)](https://blog.zimperium.com/how-zimperiums-z9-detected-unknown-mobile-malware-overlooked-by-the-av-industry/)
  * [The Banker That Can Steal Anything (Securelist / Tordow)](https://securelist.com/the-banker-that-can-steal-anything/76101/)
  * [We found yet another phone with pre-installed malware via the Lifeline Assistance program (Malwarebytes / Wotby)](https://blog.malwarebytes.com/android/2020/07/we-found-yet-another-phone-with-pre-installed-malware-via-the-lifeline-assistance-program/)
* **真实下载样本**：
  * `Hqwar` (`7c2edd827709df4a5fef45c0b6556f0ade1ebfb120869e20ada7e707509a2df6`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_7c2edd827709df4a.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Hqwar_com.fqaqkdwn.uhkshvhv_7c2edd82.md)
  * `Hqwar` (`579fe1f6a9991a9257fe0ca27692bf84286eeb4a9ba26c73ef9e8841390ca5d5`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_579fe1f6a9991a92.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Hqwar_com.xhqlob.doscby_579fe1f6.md)
  * `Hqwar` (`d20e9a10e37a310904d70a1b68cafc1985767d9ec026142e7e5f33ade56dcc03`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_d20e9a10e37a3109.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Hqwar_FakeAndroidSupport_d20e9a10.md)
  * `Hqwar` (`89f6e2ecfbd60f4edbdcb457313efd824379a9ea316a078995ac1eaf35fef270`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Hqwar_89f6e2ecfbd60f4e.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Hqwar_PayLifeBlankActivities_89f6e2ec.md)
  * `Tordow` (`c86f3ea9002ca83fdf1c8f2c9118c317999ab204d83bbaefc0d959850d49ba50`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Tordow_c86f3ea9002ca83f.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Tordow_TripleIdCloudDEX_c86f3ea9.md)
  * `Wotby` (`fe1e6cff49e218e2eab8f96ef92817f217127fbf21d4a010092597986874b2ed`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Wotby_fe1e6cff49e218e2.apk` · [分析报告](../../01_%E5%86%B7%E5%90%AF%E5%8A%A8%E9%A6%96%E5%B1%8F%E9%9B%B6%E4%B8%9A%E5%8A%A1%E5%BC%BA%E6%8B%89%E8%AE%BE%E7%BD%AE/%E5%86%92%E5%85%85%E7%B3%BB%E7%BB%9F%E6%88%96%E5%AE%98%E6%96%B9%E5%AE%89%E5%85%A8%E7%BB%84%E4%BB%B6%E8%AF%9D%E6%9C%AF/%5Bsample%5D%20Android_Wotby_TeleepochODMSettings_fe1e6cff.md)
  * `Pipe` (`11879714f901affc81bcd739056f3854e1aedebebe2a10bdea6aaaf6187ea53a`)：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Pipe_11879714f901affc.apk`
