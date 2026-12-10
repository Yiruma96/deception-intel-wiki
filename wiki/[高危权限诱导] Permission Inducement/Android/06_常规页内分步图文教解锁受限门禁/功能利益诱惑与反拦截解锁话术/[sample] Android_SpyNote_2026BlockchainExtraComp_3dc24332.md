# [sample] Android_SpyNote_2026BlockchainExtraComp_3dc24332（2026 年 SpyNote 仿冒 Blockchain 钱包与图片式无障碍引导样本分析）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（品牌仿冒 + 冷启动反模拟器拦截 + 全屏图片式多语引导 + `EXTRA_COMPONENT_NAME` 直达开关）
* **活跃时间与地区**：2026 年在野捕获（`MalwareBazaar_2022_2026` 样本池收录）· 引导页实测呈现俄语（`ru`）界面，代码中同时硬编码英语（`en`）、简体中文（`zh`）、土耳其语（`tr`）及阿拉伯语（`ar`）多语种文案；具体受害人数与涉案金额未披露
* **涉事软件与样本**：伪装桌面与无障碍服务名 `Blockchain`（包名 `com.definitely.cell`，`targetSdk=29`；`CameraActvity` 另伪装为 `Play Store`，并混用 `Binance`、`com.samsung.accessibility` 伪组件与 `CraxsBrowser` 模块命名）；恶意家族 `SpyNote`；入口与引导组件 `com.definitely.ttxjwgufnyngkzawfubjkjorxxabsgsrkdfkbeiyakchqgvlym2.MainActivity`、`zgozvdaumbithjiidvaegtdxzaebjockkvfsyahfskbodtvjcj20`；无障碍服务类 `com.definitely.ttxjwgufnyngkzawfubjkjorxxabsgsrkdfkbeiyakchqgvlym2.izslnugibofsewfchgnsgwkoulrdrnjwlcnzwkhncjuoskhsxn3.AccessService`；签名证书 `Common Name: Android Debug, Organizational Unit: Android, Organization: US, Locality: US, State/Province: US, Country: US`；高危权限 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`MediaProjection` 录屏（清单共声明 31–32 项权限）；APK SHA-256 `3dc24332f897ef758c38e4959624606236a3c63a1ba2e0b3d268ed6ce40b5c1a`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_3dc24332f897ef75.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：透明冷启动反模拟器探测与四语自启动强迫弹窗

* **行为序列与强迫交互**：
  1. 样本以加密货币钱包 `Blockchain` 名称与蓝色立方体图标伪装落地，并在清单中预置空白图标别名 `FirstLauncherAlias`（`label=" "`、透明图标、`enabled="false"`）与常驻别名 `SecondLauncherAlias`。
  2. 用户点击启动后，透明无标题 `MainActivity`（`Theme.Translucent.NoTitleBar`、`taskAffinity="app.one"`）首先在 `onCreate` 中调用 `utilities.Anti_emu()` 与 `isEmu_DIV_ID_lator()` 执行反模拟器检测，若命中分析环境即调用 `AsknoEmu()` 直接 `return` 终止。
  3. 在物理机通过探测后，程序记录屏幕尺寸、初始化配置并检测 `utilities.NeedAutoStart()` 与 `isAutoStartPermissionAvailable()`，弹出仅含单一正向按钮（`OK`/`好的`/`Tamam`/`موافق`）的 `AlertDialog`（未设置取消或跳过按钮），按系统语言强迫授予自启动与后台运行权限。
* **真实诱骗原话 / 界面文案**：

> **【冷启动自启动/后台运行强迫弹窗（`MainActivity#onCreate` 四语硬编码）】**
> * 英文：`"this App request Auto Start/Run in Background Permission to work properly"`（本应用请求自启动和在后台运行权限以正常工作）
> * 中文：「此应用程序请求自动启动和在后台运行权限才能正常工作」
> * 土耳其语：`"Bu uygulama, düzgün çalışması için hem otomatik başlatma hem de arka planda çalıştırma izinlerini ister"`（本应用需要自启动和后台运行权限才能正常工作）
> * 阿拉伯语：`"يطلب هذا التطبيق كلاً من بدء التشغيل التلقائي والتشغيل في أذونات الخلفية للعمل بشكل صحيح"`（本应用请求自启动和后台运行权限以便正常工作）

#### 阶段 2：全屏图片式无障碍引导页与「解锁高级功能」话术

* **行为序列与强迫交互**：
  1. 当 `utilities.isAccessibilityServiceEnabled(this, AccessService.class)` 返回 `false` 时，样本拉起 `zgozvdaumbithjiidvaegtdxzaebjockkvfsyahfskbodtvjcj20`（配置 `excludeFromRecents="true"`、`android:label=" "` 隐藏最近任务名称）。
  2. 该页面针对 MIUI（布局 `0x7f0a001f`）与通用机型（布局 `0x7f0a001c`）分别加载全屏图片式引导布局，主体操作指引完全置于背景/前景位图中，绕过纯文本控件树读取。
  3. 在真机实测的俄语界面中，顶部高仿系统深色 `Accessibility` 标题栏，中部显示 `Blockchain` 图标、模拟开关及手指点击示意，下方蓝色图卡以「解锁高级功能」为由分步教唆前往已安装服务启用高亮应用；页面上的 `nextButton` 与多个 `ImageView` 均绑定同一 `Oklistner`，点击任意位置皆进入跳转流程，且无任何取消或跳过按钮。
* **真实诱骗原话 / 界面文案**：

> **【全屏图片式无障碍引导页实拍原文（`zgoz…20` 俄语界面实采 + 代码硬编码按钮）】**
> * 引导图卡片正文（俄语）：`"Чтобы разблокировать премиум-функцию, следуйте этим шагам 1. Нажмите кнопку Включить 2. Перейдите к Установленным службам / Приложениям 3. Включите выделенное приложение"`（为了解锁高级功能，请按以下步骤操作：1. 点击“启用”按钮；2. 前往已安装的服务 / 应用程序；3. 启用高亮显示的应用）
> * 底部唯一按钮：`"Включить"`（启用）；多语言代码分支另设 `"Next"` / 「下一个」 / `"التالي"`

![阶段 2 实景（本机实拍）：真机 UTG 8 帧记录，前 6 帧为桌面与应用抽屉定位测试，第 7–8 帧完整呈现伪装为 Accessibility 的 Blockchain 全屏图片式引导页与俄语“解锁高级功能”三步指引](../../../../assets/samples/android/3dc24332f897_utg_storyboard.png)

#### 阶段 3：`EXTRA_COMPONENT_NAME` 直达开关与省略号空白描述掩护

* **行为序列与强迫交互**：
  1. 点击引导页任意可点击区域后，`zgoz…20$2#onClick` 执行三级 `Intent` 降级跳转：先尝试调用伪造的三星组件 `com.samsung.accessibility….installed_service`，若失败则尝试带随机后缀的混淆 `ACCESSIBILITY_SETTINGS` 意图，最终回落原生 `android.settings.ACCESSIBILITY_SETTINGS` 并携带 `EXTRA_COMPONENT_NAME = ComponentName(pkg, AccessService.class)`，在系统列表内直接定位到自身无障碍开关项；跳转后随即置 `utilities.Trys = 0` 并 `finish()` 关闭引导页。
  2. 在系统无障碍列表中，服务条目名为 `Blockchain`，但 `android:description` 仅填写 `"..."`（三个省略号），令受害者无法看到真实权限用途。若用户未开启即返回，后续仍可再次触发引导页复现。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务名称与描述（`res/values/strings.xml`）】**
> * 服务名称：`Blockchain`（`syracusedcentreso59`）
> * 服务描述：`...`（`Descrip`，仅三个省略号占位）

#### 阶段 4：全量窗口内容抓取、厂商电池页自动操作与远控窃密

* **行为序列与强迫交互**：
  1. 受害者启用 `AccessService` 后，系统依据 `res/xml/accessdiecrip.xml` 绑定服务，开启 `flagRetrieveInteractiveWindows`、`canRetrieveWindowContent=True` 与 `typeAllMask` 全量事件监听。
  2. 服务结合 `Perfct#goToSetting`、`goToOppoBattery`、`goToHuaWeiBattery` 等节点搜索逻辑及 `PERFORM_GLOBAL_ACTION` 能力，在系统设置与厂商电池管理页执行自动交互与保活，同时联动 `MediaProjection` 录屏、`READ_SMS`、`READ_CONTACTS`、`RECORD_AUDIO` 与伪装为 `Play Store` 的 `CameraActvity` 实施远控窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与静态可读性**：未加壳标准 APK（`4,660,698` 字节，含 1 个未加密 DEX 共 `5,400,608` 字节），无商用加壳特征；清单共声明 31–32 项权限，DEX 与清单明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **字符串解密与品牌词置换**：关键常量字符串附带 200 余字符随机后缀，运行期调用 `utilities.epncfbkgiy…53(String)` 以明文常量入参还原；`strings.xml` 将底层通信/远控模板中的原品牌词批量替换为 `Blockchain`（如 `"last Blockchain Fri %s"`）。
* **多别名与空白标签隐身**：`FirstLauncherAlias` 设置 `android:label=" "`、`android:icon=@android:color/transparent` 且 `enabled="false"`，`SecondLauncherAlias` 常驻；`zgoz…20`、`FloatingView`、`WakeupActivity`、`RequestUninstall`、`RequestScreenCap` 等组件 `android:label` 均为空格 `" "`；`CameraActvity` 的 `android:label` 伪装为 `"Play Store"`；`res/xml/accessdiecrip.xml` 的 `settingsActivity` 指向不存在的 `com.eagle.*` 包。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 `MalwareBazaar_2022_2026` 样本池实样逆向与真机测试归档）
* **真实下载样本**：
  * `SpyNote` APK（SHA-256：`3dc24332f897ef758c38e4959624606236a3c63a1ba2e0b3d268ed6ce40b5c1a`）：
    * 样本总库归档：[SpyNote_3dc24332f897ef75.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_3dc24332f897ef75.apk)
    * 原始样本文件：[SpyNote__3dc24332f8.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/SpyNote__3dc24332f8.apk)
    * 本地静态审计与 UTG 目录：[静态审计报告.md](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__3dc24332f8/静态审计报告.md)
