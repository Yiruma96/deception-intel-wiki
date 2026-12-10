# [sample] SpyNote 假冒 Blockchain 空服务名与 15/25 轮询全屏强拉样本（02944967）

* **攻击类型**：高危权限诱导 · 假冒加密钱包应用、高仿系统无障碍设置页与全屏通知轮询强拉（SpyNote 远控木马）
* **活跃时间与地区**：2026 · 含英文、中文、土耳其语及阿拉伯语多语言通知文案在野捕获（MalwareBazaar 样本池，具体感染量与波及区域未披露）
* **涉事软件与样本**：伪装品牌与桌面名 `Blockchain`（内嵌 `Play Store` 标签 `CameraActvity` 及 Binance/Crypto/Gate/Trust 等钱包 WebView 界面）· 包名 `com.fees.claim` · 恶意家族 **SpyNote** · 无障碍服务名留空（`AccessService` 未设 `android:label`，`android:description` 为 `"..."`，`settingsActivity` 指向无效包 `com.eagle.*`）· 声明权限 `32` 项（含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`、`READ_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`）· SHA-256 `02944967154e515f87bb411641edd9931ea6b4a4088ab73efe87cbe7b9d5b592`（本地归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_02944967154e515f.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Blockchain 伪装启动、自启索权与设备管理器激活

* **行为序列与强迫交互**：
  1. 样本桌面图标与名称冒用 `Blockchain`，内部配置双 `activity-alias`（`FirstLauncherAlias` 标签为空格且禁用、`SecondLauncherAlias`），并夹带标注为 `Play Store` 的 `CameraActvity` 及多款加密货币钱包 WebView 界面。
  2. 点击桌面图标启动透明主题 `MainActivity`（`Theme.Translucent.NoTitleBar`）后，记录屏幕尺寸并执行 `Anti_emu()`/`isEmu_DIV_ID_lator()` 反模拟器检测（命中则提示 `AsknoEmu` 并退出）；正常环境则以 `NEW_TASK|CLEAR_TASK` 跳转至无布局 `SecondActivity`，解密 `PacketClass.FTX0`–`FTX3` C2 配置并拉起后台服务 `initializeService`。
  3. 在中文系统环境下，`SecondActivity.onCreate` 弹出原生 `AlertDialog` 要求授予自启动与后台运行权限（仅单确认按钮 `"好的"`）；真机测试 UTG 同时捕获到 `DeviceAdminAdd` 设备管理器激活页面，以保护应用为名索要 `Erase all data`（清除所有数据）与 `Lock the screen`（锁定屏幕）高危权限。
* **真实诱骗原话 / 界面文案**：

> **【中文环境自启动请求弹窗与设备管理器激活页文案】**
> * 「AccessService应用程序请求自动启动和在后台运行权限才能正常工作」（按钮：「好的」）
> * `"Activate device admin app? Blockchain — Click on Activate button to secure your application."`（是否激活设备管理应用？Blockchain —— 点击激活按钮以保护您的应用。）

![阶段 1 实景（本机实拍）：SpyNote 假 Blockchain 样本（02944967154e）真机 UTG 实测画面，前 7 帧为桌面抽屉搜索“Blockchain”及组件跳转探针，第 8 帧直接拉起“Activate device admin app?”索要清除数据与锁屏权限](../../../../assets/samples/android/02944967154e_utg_storyboard.png)

#### 阶段 2：后台 15/25 轮询与「继续安装」常驻全屏通知强拉

* **行为序列与强迫交互**：
  1. `BackgroundWorker.onHandleIntent` 进入无退出条件的 `while(true)` 无限循环，每轮休眠 `utilities.speedTime` 毫秒后调用 `isAccessibilityServiceEnabled(ctx, AccessService.class)` 检测无障碍是否已开启。
  2. 若未开启且 `NeedSuper()` 与亮屏条件为真，计数器 `Trys` 累加至阈值（MIUI 机型 `25` 次、其他机型 `15` 次）即发出 `setFullScreenIntent` + `setOngoing(true)`、`category="sys"` 的不可滑动清除全屏通知，同时直接 `startActivity` 将透明无障碍引导页强行压栈至前台，随后 `cancelnotification` 并进入下一轮计数。
* **真实诱骗原话 / 界面文案**：

> **【常驻全屏通知多语言诱骗文案】**
> * `"Continue installing"` / `"Click Here to Continue installing"`（继续安装 / 单击此处继续安装）
> * 「继续安装 / 单击此处继续安装」
> * `"kuruluma devam et"`（土耳其语：继续安装）
> * `"مواصلة التثبيت"`（阿拉伯语：继续安装）

![阶段 2 机制参照（同序列跨窗催权与保活弹窗参照）：系统设置列表页顶部叠加白色“Update / Attention required”通知横幅，中央弹出“Let app always run in background?”后台保活授权框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：高仿系统无障碍设置页与 MIUI 纯图分步教学

* **行为序列与强迫交互**：
  1. 引导 Activity `zgozvdaumbithjiidvaegtdxzaebjockkvfsyahfskbodtvjcj20`（`Theme.Translucent.NoTitleBar`、`android:label=" "`、`excludeFromRecents=true`）在非 MIUI 设备上加载高仿系统页面 `activity_req_access.xml`：顶部标题 `"Accessibility"`，仿系统列表项显示应用图标、`"Blockchain"`、假开关 `@drawable/toggle` 与箭头 `@drawable/rpand`，下方为蓝底三步教学及 `"Enable"` 按钮。
  2. 在 MIUI 设备（`Tools.isMIUI() == true`）上切换加载 `miui_access_act.xml`，整页以预置系统开启流程截图 `@drawable/en_access` 作为背景，仅附带单个按钮（`"Next"` / `"下一个"` / `"التالي"`）规避纯文本检测。
  3. 界面无任何「取消」或「跳过」出口；页面上的 `backbtn`、`switchbtn`、`okbtn` 与 `myicon` 全部绑定至同一个 `Oklistner` 跳转监听器。
* **真实诱骗原话 / 界面文案**：

> **【高仿无障碍引导页与 MIUI 分支按钮原文】**
> * `"Accessibility"`（无障碍）
> * `"Blockchain"`
> * `"To unlock premium feature,  Follow these steps 1. Click on Enable Button 2. Go to Installed services / Apps 3. Enable Highlighted App"`（为解锁高级功能，请按以下步骤：1. 点击启用按钮 2. 进入『已安装的服务 / 应用』 3. 启用高亮的应用）
> * `"Enable"`（启用）
> * `"Next"` / 「下一个」 / `"التالي"`（下一步）

#### 阶段 4：三级深链跳转系统设置与空名称、省略号描述致盲

* **行为序列与强迫交互**：
  1. 任意控件被点击后，`zgozvda...20$2.onClick` 按三级降级链路直跳系统设置：首先尝试三星专属 `com.samsung.accessibility.installed_service`；失败则退回 `android.settings.ACCESSIBILITY_SETTINGS` 并携带 `android.intent.extra.COMPONENT_NAME` 直指 `com.fees.claim/...AccessService`；再失败则使用 `:settings:fragment_args_key` 深链定位服务。
  2. 系统「已安装的服务」列表中，`AccessService` 未配置 `android:label` 导致服务名留空或仅显示包名，`android:description` 为 `@string/Descrip`（实测值仅为 `"..."`），且 `android:settingsActivity` 指向不存在的 `com.eagle.*` 包前缀使设置入口必失败，剥夺用户知情核查能力。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表展示摘要】**
> * `"..."`（服务描述仅三个省略点，未披露任何权限用途）

#### 阶段 5：拒权死循环重拉与获权后自动点按保活、全量窃密

* **行为序列与强迫交互**：
  1. 若用户在系统设置页拒绝或直接按返回退出，`BackgroundWorker` 轮询检测到服务仍未启用，在累计满 `15`/`25` 轮后再次通过全屏通知与 `startActivity` 强拉引导页，形成无法退出的闭环。
  2. 一旦获权，`AccessService` 注册 `typeAllMask` 全局事件监听与 `flagRetrieveInteractiveWindows` 窗口读取权限，调用 `MIUIpreformbattery`、`oppobat...preform`、`Clickallowsalow`、`Clickotherpermissions`、`Clickpopup` 自动点击电池优化与系统授权弹窗，并具备 `blockBack`、`SendMeHome`、`performGlobalAction`（`GLOBAL_ACTION_BACK`/`HOME`）拦截返回与防撤权能力，同时暴露 `screenShot`、`readAllTextOnScreen`、`enterText`、`sendSMS`、`unlockScreen` 及针对加密钱包余额与支付界面的窃取接口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：APK 体积 `4,660,698` 字节，含 `1` 个未加壳 `classes.dex`（`5,388,600` 字节），无商用加壳特征；`AndroidManifest.xml` 声明 `32` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`REQUEST_INSTALL_PACKAGES`。
* **伪装与配置残缺对抗**：无障碍服务 `AccessService` 缺失 `android:label`、`description` 仅 `"..."`；`settingsActivity` 指向不存在的 `com.eagle.*ozivaerhbutemhzokmcjuhrgufezrzidycdrlubqehjzmmdguk17`；引导 Activity 设置 `android:label=" "`、`excludeFromRecents=true` 与透明主题隐藏任务栈痕迹；双 `activity-alias` 与超长随机拼接串（如 `bquzdz...55` 作为插入符）用于还原系统设置 Action 字符串。
* **核心代码与资源锚点**：
  * `com.fees.ttxjwgufnyngkzawfubjkjorxxabsgsrkdfkbeiyakchqgvlym2.MainActivity.onCreate` / `SecondActivity.onCreate`
  * `com.fees.ttxjwgufnyngkzawfubjkjorxxabsgsrkdfkbeiyakchqgvlym2.zgozvdaumbithjiidvaegtdxzaebjockkvfsyahfskbodtvjcj20.onCreate` / `$2.onClick`
  * `com.fees.ttxjwgufnyngkzawfubjkjorxxabsgsrkdfkbeiyakchqgvlym2.izslnugibofsewfchgnsgwkoulrdrnjwlcnzwkhncjuoskhsxn3.BackgroundWorker.onHandleIntent` / `AccessService`
  * `res/layout/activity_req_access.xml`、`res/layout/miui_access_act.xml`、`res/xml/accessdiecrip.xml`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地实采恶意样本静态逆向与真机 UTG 实测的独立样本档案，未关联外部公开网页报告。
* **真实下载样本**：
  * 来源样本池：MalwareBazaar 在野捕获样本（`2026`）
  * 完整 SHA-256：`02944967154e515f87bb411641edd9931ea6b4a4088ab73efe87cbe7b9d5b592`
  * 本地归档路径：
    * [SpyNote_02944967154e515f.apk](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_02944967154e515f.apk)（`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_02944967154e515f.apk`）
    * [SpyNote__0294496715 静态审计与 UTG 实测目录](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/SpyNote__0294496715)
