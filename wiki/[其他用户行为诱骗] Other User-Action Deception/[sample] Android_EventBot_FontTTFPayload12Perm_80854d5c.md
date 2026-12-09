# [sample] EventBot 银行木马伪装 Antivirus 将 RC4 载荷藏于字体文件并以 15 秒不可取消悬浮弹窗逼开无障碍案（80854d5c）

* **攻击类型**：Android 移动银行木马（`EventBot` 家族）· 假冒杀毒软件 `Antivirus`，将 RC4 加密 JAR 核心载荷伪装为字体文件 `assets/fonts/default.ttf`，冷启动闪退隐身，随后每 15 秒后台循环弹出不可取消系统级 WebView 图文教程弹窗强迫开启无障碍服务，获权后以任务锁定、全屏悬浮遮罩与按键吞噬阻止撤权，并窃取金融输入与短信验证码。
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池，同池 `EventBot` 样本共 124 例，关联母事件 `EventBot` 家族主要针对欧美金融机构用户；原档案未披露该单包具体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`EventBot`（样本配置 `botnetID=antik101`）
  * **伪装名称与无障碍服务名**：桌面显示名与系统无障碍列表服务名均伪装为 `Antivirus`（`android:label` 复用 `@string/app_name`，无障碍服务类 `com.example.eventbot.events`）
  * **包名与运行环境**：`com.example.eventbot`（`targetSdk=21`，体积 `2,060,441` 字节）
  * **签名证书主题**：泄露 AOSP 测试密钥证书（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View`）
  * **C2 / Gate 域名与加密密钥**：`ora.blindsidefantasy.com`（使用 `cfg.gatePublicKey` `7e89013d…ffd63` 对核心载荷进行 RC4 解密）
  * **高危权限与能力**：清单核心轮廓标注 12 项权限、二进制清单实测共 16 项权限，涵盖 `BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听未限定 `packageNames`）、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`BROADCAST_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`，并具备 `MediaProjection` 录屏能力
  * **SHA-256**：`80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/EventBot_80854d5c3571a795.apk`；本地实验库 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__80854d5c35.apk`；本地静态审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35\静态审计报告.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动隐身退场与字体文件 RC4 解密装载

* **行为序列与强迫交互**：
  1. 样本以杀毒软件 `"Antivirus"` 身份诱导安装后，用户点击桌面图标触发 `com.example.eventbot.MainActivity.onCreate`，程序仅调用 `startService` 拉起后台 `com.example.eventbot.service` 并立即执行 `finish()` 退出主界面，令用户误以为应用闪退或后台静默完成初始化，桌面不保留任何可操作界面。
  2. 后台 `service.onCreate` 调用 `loadLib` / `fallbackLib`，读取 `cfg.gatePublicKey`（`7e89013d…ffd63`）对伪装成字体资源的 `assets/fonts/default.ttf` 进行 RC4 解密，释放出内嵌 JAR 包 `libgoogle.jar`，随后通过 `DexClassLoader` 动态加载其中内层 `classes.dex` 的 `com.lib` 控制模块。
* **真实诱骗原话 / 界面文案**：
  * 桌面与启动标签呈现伪装名 `"Antivirus"`（直译：杀毒软件）；本阶段启动后无交互式页面文字展示。

#### 阶段 2：每 15 秒弹出不可取消系统级 WebView 图文引导弹窗

* **行为序列与强迫交互**：
  1. 动态加载的 `com.lib.requestPermissions` 后台线程在 `while(true)` 死循环中以 `permissionsDelay = 15` 秒为周期（`Thread.sleep(permissionsDelay * 1000)`）轮询 `isA11y(context, a11yClassName)`，检查自身无障碍服务是否已启用。
  2. 一旦检测到未授权，线程调用 `requestA11yAlertActivity()` 以 `mode=2` 启动 `com.example.eventbot.activity`（`Theme.AppCompat.Light.NoActionBar.FullScreen`），经 `doActivity(case 2)` 调用 `com.lib.requestA11yAlert`。
  3. 弹窗通过 `Window.setType(2003)`（`TYPE_SYSTEM_ALERT`）以系统级悬浮 `AlertDialog` 形式跨界面覆盖弹出，且设置 `setCancelable(false)`，不提供任何“取消”“跳过”或“稍后再说”出口；对话框内置 `WebView` 加载 `res/values/strings.xml` 中硬编码的 `hint_text` 内联 HTML，展示故障恐吓语、两步文字指示及 `assets/1.jpg`、`assets/2.jpg` 系统设置操作截图教程，底部仅保留唯一正向按钮 `hint_button`（`"Open Antivirus"`）。
* **真实诱骗原话 / 界面文案**：

> **【系统级不可取消 AlertDialog 内联 HTML 引导文案（`res/values/strings.xml`）】**
> * `hint_text`：`"Antivirus will not work correctly. 1. Select Antivirus in Settings 2. Turn on it"`（直译：Antivirus 将无法正常工作。1. 在设置中选择 Antivirus；2. 打开它。）
> * `hint_button`（唯一按钮）：`"Open Antivirus"`（直译：打开 Antivirus）

#### 阶段 3：跳转系统无障碍设置与 15 秒无限拒权循环重拉

* **行为序列与强迫交互**：
  1. 受害者点击唯一按钮 `"Open Antivirus"` 后，回调 `com.lib$3.onClick` 以 flags `0x54000000` 直接调用 `startActivity("android.settings.ACCESSIBILITY_SETTINGS")` 跳转至系统无障碍设置页。
  2. 在系统无障碍服务列表中，该服务条目显示为 `"Antivirus"`，系统详情页展示 `@xml/accessibility_config` 引用的 `accessibility_config_text` 说明文案，以“无法正常工作”胁迫用户开启开关。
  3. 由于代码不存在 `onResume` 退让或拒权退出逻辑，一旦用户拒绝授权或按返回键退出设置页，后台 `requestPermissions` 线程会在下一个 15 秒周期再次检测到 `isA11y` 为 `false`，立即重新拉起同一不可取消弹窗，形成持续骚扰与逼迫闭环直至用户授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项与服务说明原文（`@xml/accessibility_config` / `accessibility_config_text`）】**
> * 服务列表名称：`"Antivirus"`（直译：杀毒软件）
> * 服务说明原文：`"You must enable Antivirus in order to get full functionality of the application. Antivirus will not work correctly."`（直译：你必须启用 Antivirus 才能获得本应用的完整功能，否则 Antivirus 将无法正常工作。）

#### 阶段 4：获权后全屏遮罩、按键吞噬、假系统更新变脸与金融窃密

* **行为序列与强迫交互**：
  1. 用户开启无障碍服务后，`events.onServiceConnected` 触发 `com.lib.doAutorun`：当 `isA11y` 为真且 `isNeedPinned(pinnedPrefs)` 满足时，调用 `showPinnned()` → `makePinned()` 执行 `startLockTask()` 锁定当前任务栈，并调用 `hidePinnedHint()` 通过 `WindowManager.addView` 添加 `y` 偏移为负值的全屏悬浮 `WebView` 覆盖整块屏幕（具体 HTML 与背景色由 `pinnedPrefs` 动态下发）。
  2. 与此同时，程序置位 `blockHardwareButtons=true`，由 `com.lib.BlockHardwareButtons` 在 `onKeyEvent` 中拦截并吞噬返回键与音量键等物理按键；`com.lib.unDeleteA11y`、`unDeleteA11yV2` 与 `activatePinned` 持续读取窗口文本并通过 `performAction(16)` 自动点击系统确认弹窗按钮，阻止用户关闭无障碍权限或卸载应用；`events.onAccessibilityEvent` 与 `onAccessibilityEvent` 在 `service.isRunning` 为 `false` 时反复 `startService` 保持后台常驻。
  3. 此外，`res/values/strings.xml` 的 `banner_text` 内置了黑底白字全屏旋转加载页内联 HTML，用于在交互关键期进行“系统正在更新”变脸遮挡；获权后木马利用全局无障碍节点监听（`AccessibilityNodeInfo`）、`MediaProjection` 录屏以及短信读取/接收/广播权限拦截银行凭据与短信一次性验证码。
* **真实诱骗原话 / 界面文案**：

> **【全屏假系统更新变脸遮挡页文案（`res/values/strings.xml` `banner_text` 内联 HTML）】**
> * `"System updating, please wait..."`（直译：系统正在更新，请稍候……）
>
> **【补充说明】**
> * 获权后 `hidePinnedHint` 展示的全屏悬浮 `WebView` 内容及背景色由 `pinnedPrefs` 动态下发，静态包内未见固定提示正文。

---

### 真实样本静态逆向与代码对抗特征

* **外层加载器与字体文件 RC4 载荷伪装**：外层 `classes.dex`（单 DEX，非壳化，体积 `2,752,452` 字节）不含主要引导逻辑，仅作为加载器运行；核心 `com.lib` 控制模块经 RC4 加密（密钥为 `cfg.gatePublicKey`，即 `7e89013d…ffd63`）伪装存储于 `assets/fonts/default.ttf`，运行期由 `com.example.eventbot.service.loadLib` / `fallbackLib` 解密释放为 `libgoogle.jar` 后经 `DexClassLoader` 动态加载。
* **关键类与代码锚点**：`com.example.eventbot.MainActivity#onCreate`、`com.example.eventbot.service#loadLib`、`com.example.eventbot.service#fallbackLib`、`com.lib#requestPermissions`、`com.lib#requestA11yAlertActivity`、`com.lib#doActivity`、`com.lib#requestA11yAlert`、`com.lib$3#onClick`、`com.lib#doAutorun`、`com.lib#showPinnned`、`com.lib#makePinned`、`com.lib#hidePinnedHint`、`com.lib#BlockHardwareButtons`、`com.lib#unDeleteA11y`、`com.lib#unDeleteA11yV2`、`com.lib#activatePinned`、`com.example.eventbot.events#onServiceConnected` / `onAccessibilityEvent`。
* **资源与签名混淆特征**：Manifest 声明 16 项权限（旧版摘要按核心轮廓统计为 12 项），包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`BROADCAST_SMS`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_COMPANION_RUN_IN_BACKGROUND`；签名使用泄露的 AOSP 测试密钥；包名 `com.example.eventbot` 与界面伪装身份 `Antivirus` 完全背离。
* **静态分析边界**：静态字节层命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection` 及 `password`/`login`/`signin`/`bank`/`webview` 等金融窃密关联字符串；因静态分析未联网运行，包内未提取到固定 URL 列表或独立覆盖层 HTML 文件，`pinnedPrefs` 动态遮挡页面与远端 C2（`ora.blindsidefantasy.com`）下发指令需运行期进一步观测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [EventBot: A New Mobile Banking Trojan is Born（Cybereason 原始家族来源标识）](https://www.cybereason.com/blog/eventbot-a-new-mobile-banking-trojan-is-born)
* **真实下载样本**：
  * **样本实体（`EventBot` · `Antivirus`）**
    * 完整 SHA-256：`80854d5c3571a7952059893135cca2653449607258a61200112158e7b4181b05`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/EventBot_80854d5c3571a795.apk`
    * 本地实验库与审计路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\EventBot__80854d5c35.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\EventBot__80854d5c35\静态审计报告.md`
