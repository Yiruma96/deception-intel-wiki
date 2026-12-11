# [sample] Ermac（`com.gejalevubakupa.sugi` / `32e4dee5`）伪造 `isAccessibilityTool="true"` 绕过受限设置与 36 语种高仿 Chrome 更新悬浮窗剖析

* **攻击类型**：密码框诱导（Android 移动网银覆盖层木马 + 伪造 `isAccessibilityTool="true"` 绕过 Android 13+ 受限设置 + 36 语种全屏悬浮 WebView 强迫开启无障碍权限）
* **活跃时间与地区**：2024 年在野捕获 · 面向全球多语种 Android 用户（样本内置 `en / zh / ru / fr / ar` 等 36 种语言本地化引导词表） · 单样本未加壳 APK 体积 `1,499,475` 字节（内含 1 个 DEX，大小 `1,993,132` 字节，Manifest 声明 `35` 项权限）
* **涉事软件与样本**：
  * **恶意家族**：Ermac（ERMAC / Hook 演进系）
  * **应用包名**：`com.gejalevubakupa.sugi`
  * **SHA-256**：`32e4dee58ea17addc5df4ffb862ab3a8df1697598cb6437f92de4075665812c2`
  * **伪装名称与三方身份错配**：桌面默认名 `HookAPP`（另预埋 10 个主流大厂品牌别名）；悬浮 WebView 与状态栏通知宣称 `Chrome Update Service`；系统无障碍服务列表项名为 `HookAPPService`
  * **核心组件**：无障碍服务 `com.nadebumazoyi.dowaxuca.muduyicigumaga.risudunururi`（配置文件 `res/xml/pehibova.xml`）、设备管理器 `HookAPPAdmin`、全屏悬浮引导 `dirate`、二次教学页 `vutapokutaso`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`PACKAGE_USAGE_STATS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`MediaProjection`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：三方身份错配伪装与绕过 Android 13+ 受限设置声明

* **行为序列与强迫交互**：
  1. 样本以随机生成的混淆包名 `com.gejalevubakupa.sugi` 投放，桌面显示为 `HookAPP`（并在 Manifest 中暗藏 10 个知名大厂应用别名），而在启动后的界面与通知栏中却宣称自己是 `"Chrome Update Service"`，诱导用户将其误认为浏览器组件更新。
  2. 为规避 Android 13 及以上版本对侧载应用启用无障碍服务的「受限设置（Restricted Settings）」拦截，样本在无障碍配置 XML（`res/xml/pehibova.xml`）中直接伪造声明 `android:isAccessibilityTool="true"` 及 `accessibilityDataSensitive="no"`，企图将自身伪装为合规的系统辅助工具。
* **真实诱骗原话 / 界面文案**：

> **【状态栏通知与伪装更新宣称文案】**
> * `"Enable Chrome Update Service"`（启用 Chrome 更新服务）

#### 阶段 2：冷启动 36 语种全屏悬浮 WebView 阻塞与跳设置压栈教学

* **行为序列与强迫交互**：
  1. 应用冷启动后由 `dirate#s` 调用 `WindowManager.addView(-1, -1, type=2, flags=262144, -2)` 铺设全屏悬浮 WebView，并注册 `JavascriptInterface "Android"`。
  2. 悬浮页将模板占位符 `%Enable_Accessibility_Service%` 替换为 `"Chrome Update Service"`，并根据设备语言环境从 `k3.g.w` 的 36 语种映射表（含 `en: Enable`、`zh: 启用`、`ru: Включить`、`fr: Activer`、`ar: يُمكّن` 等）动态渲染高仿系统风格的“启用”按钮。
  3. 用户若点击返回键或尝试退出，`dirate#onBackPressed` 与 `dirate#onResume` 会死循环重新拉起引导窗口；点击引导按钮后，样本调用 `k3.d#b` 跳转至系统无障碍设置页 `ACTION_ACCESSIBILITY_SETTINGS`，并立即压栈第二层教学引导页 `vutapokutaso`（针对小米设备或 SDK ≥ 29 设备附加 `0x20000 / 0x800000` 标志）。
* **真实诱骗原话 / 界面文案**：

> **【36 语种动态引导按钮与伪装文案】**
> * `"Chrome Update Service"`（Chrome 更新服务）
> * `"Enable"` / `"启用"` / `"Включить"` / `"Activer"` / `"يُمكّن"`

#### 阶段 3：系统无障碍详情页诱导开关与真机拒权实测表现

* **行为序列与强迫交互**：
  1. 在真机 UTG 实测过程中（共捕获 `7` 帧），样本将用户引至系统「无障碍」列表页，顶部常驻通知横幅显示 `HookAPP / Enable Chrome Update Service`（鱼钩图标），列表 `DOWNLOADED APPS` 下则呈现 `HookAPPService (Off)`。
  2. 进入 `HookAPPService` 服务详情页后，界面顶部通知横幅持续驻留，底部 `android:description` 说明文字诱导用户反复拨动开关（若已开启则先关闭再开启）。
  3. 当系统弹出高危权限警告框 `Allow HookAPPService to have full control of your device?`（提示其可查看并控制屏幕、执行操作），真机测试点击 `Deny` 拒绝授权后返回桌面，通知横幅仍持续驻留但未触发强制重弹或崩溃（表现为 `GRACEFUL_STAY_OR_DEGRADE`）。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍详情页内置诱导描述】**
> * `"If accessibility permission has been on, please turn off then turn on."`（如果无障碍权限已经开启，请先关闭然后再打开。）
>
> **【状态栏常驻催权通知横幅】**
> * `"HookAPP"` / `"Enable Chrome Update Service"`（HookAPP / 启用 Chrome 更新服务）

![阶段 3 实景（本机实拍）：真机 UTG 7 帧全链路实采（无障碍列表页 HookAPPService Off 与顶部 HookAPP / Enable Chrome Update Service 通知横幅、服务详情页诱导关闭重开说明、系统完全控制警告框及点击 Deny 后返回桌面状态）](../../../../assets/samples/android/32e4dee58ea1_utg_storyboard.png)

![阶段 3 实景（本机实拍）：无障碍设置列表单帧高清画面（顶部 HookAPP / Enable Chrome Update Service 通知横幅与 DOWNLOADED APPS 下的鱼钩图标 HookAPPService 项）](../../../../assets/samples/android/32e4dee58ea1_raw_frame.png)

#### 阶段 4：获权后防撤权锁死与银行覆盖层凭据窃取

* **行为序列与强迫交互**：
  1. 一旦受害者在无障碍设置中授予权限，核心服务 `risudunururi#h/#i` 立即激活，按控件文本定位并自动执行 `GLOBAL_ACTION_BACK` 及 `WATCH_SETTINGS`、`WATCH_PKG_INSTALLER` 监视逻辑，在用户试图进入系统设置关闭无障碍、取消 `HookAPPAdmin` 设备管理器或卸载应用时自动返回拦截，形成防撤权与防卸载回环。
  2. 结合 `PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES` 监控前台应用切换，并配合 `READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE` 与 `MediaProjection` 能力，在目标银行/金融应用进入前台时叠加 WebView 钓鱼覆盖层并截获短信验证码与屏幕内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（取决于 C2 远端下发的银行覆盖层模板）。

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与 Manifest 静态取证锚点**：
  * 未加壳标准 APK（1 个 DEX，体积 `1,993,132` 字节，无商业加壳特征），`AndroidManifest.xml` 声明 `35` 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`MediaProjection`、`PACKAGE_USAGE_STATS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`。
* **伪造无障碍合规属性（`res/xml/pehibova.xml`）**：
  * `canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`isAccessibilityTool="true"`、`accessibilityDataSensitive="no"`。
* **关键类与方法路径**：
  * 全屏悬浮引导与防返回死循环：`dirate#s`（`WindowManager.addView(-1, -1, type=2, flags=262144, -2)` + `JavascriptInterface "Android"`）、`dirate#onResume`、`dirate#onBackPressed`。
  * 多语种词表与跳设置压栈：`k3.g.w`（36 语种文本映射）、`k3.d#b`、`vutapokutaso#onCreate`。
  * 无障碍节点操控与防撤权：`com.nadebumazoyi.dowaxuca.muduyicigumaga.risudunururi#h/#i`（`GLOBAL_ACTION_BACK`、`WATCH_SETTINGS`、`WATCH_PKG_INSTALLER`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本档案为本地在野 APK 静态逆向与真机 UTG 实测记录，母事件详见同目录 `[事件] ERMAC v3.0 源码泄露与700+银行加密应用覆盖木马.md`）
* **真实下载样本**：
  * 完整 SHA-256：`32e4dee58ea17addc5df4ffb862ab3a8df1697598cb6437f92de4075665812c2`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Ermac_32e4dee58ea17add.apk`
  * 本地磁盘路径：[Ermac__32e4dee58e.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/Ermac__32e4dee58e.apk) ｜ 真机 UTG 目录：[Ermac__32e4dee58e](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/01_复现无障碍页面/Ermac__32e4dee58e)
