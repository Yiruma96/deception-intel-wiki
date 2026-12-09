# [sample] Ghimob 巴西银行木马伪装葡语版 Google Defender 借显式回退双路径强跳及加密词库逼开无障碍案（2add8850）

* **攻击类型**：Android 移动银行木马（`Ghimob` / `Tetrade` 家族）· 冒充葡语版官方安全工具 `Google Defender`，采用资源名运行时拼接 + Base64 + 字母位移加密全部引导文本，冷启动隐藏主界面按钮并优先以显式组件名（失败回退隐式 Intent）无取消出口强跳系统无障碍设置，拒权则循环重拉并辅以通知栏召回，获权后连发 `BACK/HOME` 弹出设置页并禁用桌面图标实施网银窃密。
* **活跃时间与地区**：2020 年（归档于 `MalRadar_2014_2021` 样本池，同池 `Ghimob` 样本共 4 例；葡语界面主要面向巴西移动银行用户，关联母事件 `BanBra` / `Ghimob` 巴西银行木马系列；原档案未披露该单包具体感染量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`Ghimob`
  * **伪装名称与无障碍服务名**：桌面显示名与系统无障碍列表条目名均为 `Ative o Google Defender`（无障碍服务 `com.intelsyss.plugins.a2y` 未声明 `android:label` 与 `android:description`，列表回落显示应用名）
  * **包名与运行环境**：`com.intelsyss.plugins`（`targetSdk=27`，体积 `1,018,197` 字节）
  * **签名证书信息**：APK 元数据记录为调试签名 `Common Name: Android Debug, Organization: Android, Country: US`（二进制打包结构检测显示证书条目为空）
  * **高危权限与能力**：早期轮廓标注 8 项权限、二进制 Manifest 实测共 11 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`（`canRetrieveWindowContent=True`、`canPerformGestures=True`、`isAccessibilityTool=False`，全局通配监听未限定 `packageNames`）、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD`、`GET_ACCOUNTS`（未声明 `SYSTEM_ALERT_WINDOW`，但无障碍服务内部通过 `WindowManager` 构造 `FrameLayout` 悬浮层）
  * **SHA-256**：`2add88505e9050a1c9e5887a9d9b52be30068cc14bba002f40be15e0be307630`
  * **本地归档路径**：样本总库 `样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ghimob_2add88505e9050a1.apk`；本地实验库 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__2add88505e.apk`；本地静态审计目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__2add88505e\静态审计报告.md`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装“激活 Google Defender”冷启动、反沙箱自杀与隐藏控件

* **行为序列与强迫交互**：
  1. 样本以 `"Ative o Google Defender"` 伪装为 Google 官方安全防护工具诱导用户安装。用户点击图标冷启动 `com.intelsyss.plugins.m1x.onCreate` 后，程序首先执行反模拟器与反调试检测（`l()`、`isDebuggerConnected`、`FLAG_DEBUGGABLE`），一旦命中分析环境即调用 `killProcess` 终止自身。
  2. 通过环境检测后，程序加载布局 `2131296284`，主动调用 `setVisibility(8)` 隐藏界面中的操作按钮（如 `ATIVAR`、`DESATIVAR`），令用户无可操作控件，同时在后台通过 `n()` → `b.a` 收集设备信息、账户信息及已安装应用列表并回传至服务端。
* **真实诱骗原话 / 界面文案**：

> **【桌面显示名与隐藏布局按钮文案（`resources.arsc` / `AndroidManifest`）】**
> * 应用与任务栏显示名：`"Ative o Google Defender"`（直译：激活 Google Defender）
> * 布局状态与按钮词：`"ATIVAR"`（直译：开启/激活）、`"DESATIVAR"`（直译：关闭/停用）、`"ATIVADO"`（直译：已开启）、`"DESATIVADO"`（直译：已关闭）

#### 阶段 2：`onResume` 加密 Toast 提示与显式优先、隐式回退的双路径强跳

* **行为序列与强迫交互**：
  1. 进入 `com.intelsyss.plugins.m1x.onResume` 后，程序调用 `m1x.o` 读取 `Settings.Secure` 的 `accessibility_enabled` 与 `enabled_accessibility_services` 核验自身无障碍服务是否开启；若已启用则直接隐藏视图并调用 `finish()` 退出，证明主界面不承载任何正常业务功能。
  2. 若无障碍服务未启用，程序先弹出一个 Toast 提示（引自加密字符串资源 `2131427472`，运行期由 `x.b.D` 解密显示），随后不提供任何确认或取消按钮，直接调用 `startActivityForResult(..., 333)` 跳转系统无障碍设置页。
  3. 跳转目标优先采用 `x.b.D(this, 12)` / `(13)` / `(14)` 解密得到的显式 `action` 与 `component` 直达无障碍设置页；若因厂商 ROM 页面差异抛出异常，则自动回退至隐式 `action` `x.b.D(this, 21)` 兜底跳转。在系统无障碍服务列表中，条目名称显示为 `"Ative o Google Defender"` 且刻意缺失 `android:description` 说明。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表呈现与加密提示说明】**
> * 无障碍列表条目名：`"Ative o Google Defender"`（直译：激活 Google Defender，无功能说明文本）
> * `onResume` 弹窗 Toast 提示语源自加密资源 `2131427472`（由 `x.b.D` 运行期解码为葡语引导提示，静态未还原明文）。

#### 阶段 3：拒权返回死循环与通知栏后台持续拉回

* **行为序列与强迫交互**：
  1. 当用户在系统无障碍设置页拒绝授权或直接按返回键离开时，`m1x.onActivityResult` 捕获 `requestCode == 333` 且 `result != RESULT_OK`，立即调用 `startActivityForResult(..., 20)` 以隐式 `action`（`x.b.D(this, 21)`）再次将用户拉回系统无障碍设置页。
  2. 每次界面切回 `m1x.onResume` 也会再次无条件重跳设置页，完全不存在“取消”或“跳过”退出通道。
  3. 与此同时，程序调用 `x.b.I` 利用加密字符串构造 `NotificationChannel` 与常驻通知栏消息，其点击 `PendingIntent` 指回 `m1x` 入口，在后台持续催促并拉回用户重复进入授权流程。
* **真实诱骗原话 / 界面文案**：
  * 原文未还原明文话术（通知栏渠道名、通知正文及拒权引导提示均存放于 `resources.arsc` 自定义加密字符串池中，需运行期经 `x.b.D` 解码）。

#### 阶段 4：获权瞬间 `BACK/HOME` 退场、藏匿图标与全量无障碍窃密

* **行为序列与强迫交互**：
  1. 受害者一旦开启无障碍开关，`com.intelsyss.plugins.a2y.onServiceConnected` 立即连续执行 `performGlobalAction(1)`（`BACK`）与 `performGlobalAction(2)`（`HOME`），瞬间将用户从系统设置页弹出至桌面，阻止其当场反悔关闭。
  2. 紧接着，木马调用 `setComponentEnabledSetting(m1x, COMPONENT_ENABLED_STATE_DISABLED)` 禁用桌面启动 Activity `m1x`，使应用图标从桌面彻底消失，截断用户后续重新进入应用关闭服务的常规路径。
  3. 同时将无障碍服务配置为 `eventTypes=-1`、`flags=119` 开启全局事件监听，并通过 `getSystemService("window")` 准备 `WindowManager` + `FrameLayout` 悬浮层（字段 `a` / `b`）；`a2y.onAccessibilityEvent` 持续过滤目标银行包名，借助 5 秒 `Timer` 抓取控件文本与 `beforeText` 键盘/输入记录，并在事件文本命中加密字符串 `2131427472` 时调用 `a2y.w()` 介入设置页干预，结合 `dispatchGesture` 实施后台自动操作与网银盗刷。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露获权后自绘 `FrameLayout` 悬浮层展示的具体文案（其文本同样源自自定义加密字符串资源，静态未还原）。

---

### 真实样本静态逆向与代码对抗特征

* **自定义字符加密词库**：DEX 未加壳且控制流完整可见，但所有引导文案与跳转目标参数均通过 `x.b.D(ctx, idx)` 与 `x.b.u` 进行混淆存储——运行时先动态拼接资源名取串，再依次执行 Base64 解码与字母位移反算，以此规避静态明文规则扫描。
* **关键类与代码锚点**：`com.intelsyss.plugins.m1x#onCreate`、`com.intelsyss.plugins.m1x#onResume`、`com.intelsyss.plugins.m1x#o`、`com.intelsyss.plugins.m1x#onActivityResult`、`com.intelsyss.plugins.m1x#n`、`com.intelsyss.plugins.a2y#onServiceConnected`、`com.intelsyss.plugins.a2y#onAccessibilityEvent`、`com.intelsyss.plugins.a2y#w`、`x.b#D`、`x.b#u`、`x.b#I`、`res/xml/serviceconfig.xml`。
* **权限轮廓与静态边界**：二进制 Manifest 实测声明 11 项权限（早期轮廓记录为 8 项），包含 `BIND_ACCESSIBILITY_SERVICE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`DISABLE_KEYGUARD` 与 `GET_ACCOUNTS`，且无 `SYSTEM_ALERT_WINDOW` 权限与本地覆盖层 HTML 资产；字节检索命中 `AccessibilityService`、`dispatchGesture` 与 `AccessibilityNodeInfo`，UI 关键词仅见通用字符串而缺乏独立伪造密码框 HTML 资源，后台操作与动态提示层需在真机运行期解密观测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ghimob: Tetrade Threat Mobile Devices（Securelist 原始家族分析）](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228/)
* **真实下载样本**：
  * **样本实体（`Ghimob` · `Ative o Google Defender`）**
    * 完整 SHA-256：`2add88505e9050a1c9e5887a9d9b52be30068cc14bba002f40be15e0be307630`
    * 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ghimob_2add88505e9050a1.apk`
    * 本地实验库与审计路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Ghimob__2add88505e.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\03_未跑通_仅静态审计\Ghimob__2add88505e\静态审计报告.md`
