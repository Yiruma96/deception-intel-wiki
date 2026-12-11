# [sample] Android SpyNote（com.syria.tel / Android）`gp="11111"` 全开位掩码与零说明无障碍死循环劫持案

* **攻击类型**：高危权限诱导 · Android 远控木马、零引导透明入口死循环强跳无障碍、自禁用桌面图标防撤权与二阶段 APK 投放
* **活跃时间与地区**：2020 年样本（`MalRadar_2014_2021` 样本池，包名关联中东叙利亚电信主题 `com.syria.tel`） · 未加壳单 DEX 标准 APK，包体 `776,283` 字节（单一 `classes.dex` 体积 `591,784` 字节，`targetSdkVersion=22`）
* **涉事软件与样本**：
  * **伪装应用名 / 无障碍列表服务名 / 包名**：`Android` / `Android`（`res/values/strings.xml` `@string/app_name` 与 `@string/s` 同设为 `"Android"`）/ `com.syria.tel`
  * **签名证书**：无 / 未解析 V1 签名证书
  * **恶意家族**：`SpyNote`
  * **C2 基础设施**：`82.137.218.185`（硬编码于 `res/values/strings.xml` `@string/h`）
  * **高危权限与组件**：Manifest 核心权限集口径 `51` 项（离线字节清单声明 `35` 项），包含 `BIND_ACCESSIBILITY_SERVICE`（`com.syria.tel.cctu1`，未声明 `android:description`）、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS` 等
  * **样本 SHA-256**：`4da62e68027d73abc9734b46b9dedd72fac2a529c7ad9cee5cc79e34979975ba`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_4da62e68027d73ab.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中东电信包名伪装「Android」与运行时权限审查页集中索权

* **行为序列与强迫交互**：
  1. 样本以电信主题包名 `com.syria.tel` 交付，将桌面应用名（`@string/app_name`）与无障碍服务名称（`@string/s`）统一伪装为 `"Android"` 以冒充系统组件，并设置 `targetSdkVersion=22`。
  2. 在真机/模拟器实采中，首次启动即弹出浅色主题系统运行时权限审查页 `Choose what to allow Android to access`，默认全部勾选 `Camera`、`Files and media`、`Call logs`、`Contacts`、`Microphone`、`SMS`、`Phone`、`Location` 等 8 项高危权限开关，诱导用户点击 `Continue` 放行。
* **真实诱骗原话 / 界面文案**：

> **【应用与服务伪装名称（`res/values/strings.xml`）】**
> * 桌面名与无障碍列表服务名（`@string/app_name` / `@string/s`）：`"Android"`
>
> **【真机运行时权限审查页文案（`4da62e68027d` 实采画面）】**
> * 页面标题：`"Choose what to allow Android to access"`（“选择允许 Android 访问的内容”）
> * 底部按钮：`"Cancel"` / `"Continue"`（“取消” / “继续”）

![阶段 1 实景（本机实拍）：com.syria.tel 冒充 Android 触发系统运行时权限审查页，默认全开相机、文件、通话记录、通讯录、麦克风、短信、电话与定位权限开关](../../../../assets/samples/android/4da62e68027d_emu_step1.png)

#### 阶段 2：冷启动透明入口解析 `gp="11111"` 全开位掩码死循环直跳无障碍设置

* **行为序列与强迫交互**：
  1. 唯一 Launcher Activity `com.syria.tel.cctu7` 在 Manifest 中声明为 `Theme.Translucent.NoTitleBar` 且 `excludeFromRecents=true`，其 `onCreate()` 与 `onResume()` 均不调用 `setContentView()`，无任何 AlertDialog、Toast、WebView、Overlay 或引导说明文案，仅调用私有方法 `c()` → `b()` 启动线程 `cctu7$1.run()`。
  2. `cctu7$1.run()` 读取 `res/values/strings.xml` 中的 5 位控制位掩码 `gp="11111"`（第 0 位=禁用启动器组件，第 1 位=跳无障碍设置，第 2 位=抓取应用图标，第 3 位=申请设备管理器，第 4 位=root 探测）。当 `gp.charAt(1)=='1'` 且无障碍服务尚未连接（`!cctu11.j`）时，直接构造 `Intent("android.settings.ACCESSIBILITY_SETTINGS")` 并以 `FLAG_ACTIVITY_NEW_TASK`（`268435456`）强拉系统无障碍设置页。
  3. 系统无障碍列表中出现名称为 `"Android"`、且完全缺失 `android:description` 用途说明的裸服务条目；用户若拒绝开启并按返回键离开设置页，会立刻触发 `cctu7.onResume()` 再次执行 `c()` → `b()` → `cctu7$1.run()` 无条件重跳设置页，形成无计数器上限、无取消/跳过出口的死循环。与此同时，当 `gp.charAt(3)=='1'` 时同步触发 `ACTION_ADD_DEVICE_ADMIN` 申请设备管理器权限。
* **真实诱骗原话 / 界面文案**：应用侧全程无任何自定义引导或解释文案；系统无障碍设置列表仅呈现无描述的 `"Android"` 条目。

#### 阶段 3：同序列跨窗通知提示卡与后台常驻放行参照

* **行为序列与强迫交互**：
  1. 在同序列系统无障碍列表与跨窗催权机制参照场景中，系统无障碍设置页上方可并发叠加顶部通知卡片（`"Update / Attention required"`）并串接后台运行授权请求框（`"Let app always run in background?"`），持续压迫用户完成无障碍开关启用与后台驻留授权。
* **真实诱骗原话 / 界面文案**：

> **【同序列系统无障碍列表与跨窗催权参照界面文案（`d079d95e295d` 参照画面）】**
> * 顶部通知卡片：`"Update"` / `"Attention required"`（“更新 / 需要关注”）
> * 后台常驻弹窗：`"Let app always run in background?"`（“允许应用始终在后台运行吗？”），选项 `"Deny"` / `"Allow"`（“拒绝” / “允许”）

![阶段 3 实景（同序列机制参照）：系统无障碍服务列表页顶部并发叠加跨窗通知提示卡与后台常驻权限请求弹窗的同序列参照画面](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 4：获权瞬间自禁用桌面图标防撤权、全事件窗口窃密与二阶段 APK 投放

* **行为序列与强迫交互**：
  1. 一旦用户在系统无障碍列表中开启 `"Android"` 服务，系统回调 `com.syria.tel.cctu1.onServiceConnected()`，将 `cctu11.j` 置为 `true` 并调用 `cctu1.b()` → `cctu1.a()`，按 `gp.charAt(0)=='1'` 执行 `PackageManager.setComponentEnabledSetting(ComponentName(ctx, cctu7.class), COMPONENT_ENABLED_STATE_DISABLED=2, DONT_KILL_APP=1)` 禁用入口组件 `cctu7`，瞬间抹除桌面图标以阻断用户回退撤权。
  2. 服务 `cctu1` 以 `eventTypes=-1`（`TYPE_ALL`）和 `flags=89` 在 `onAccessibilityEvent()` 中持续抓取任意前台应用窗口的全部文本（`AccessibilityEvent.getText()`）、包名及应用图标，写入外置存储 `config<日期>.log` 并通过 `cctu11` 上报通道回传 C2 `82.137.218.185`。
  3. 当 `gp.charAt(4)=='1'` 时通过 `Runtime.exec("su")` 执行 `screencap` 探测 root 权限；此外，线程 `cctu7$2.run()` 还会从 `res/raw` 提取内嵌 APK 落盘为 `base.apk`，并通过 `application/vnd.android.package-archive` 系统安装器或 `pm install -r` 投递二阶段载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **容器与可读性**：未加壳标准单 DEX APK（1 个明文 `classes.dex` 共 `591,784` 字节，无商用加壳特征），无 `assets/` HTML 引导页，无障碍跳转、位掩码解析与图标隐藏逻辑均明文可读（仅 `cctu7.c()` 反编译存在 JADX 指令回退但控制流完整清晰）。
* **5 位字符串位掩码开关体系与混淆手法**：
  * **位掩码开关 `gp="11111"`**：将配置开关隐藏在 `res/values/strings.xml` 的普通字符串 `gp` 中按字符位解析（`charAt(0)`=隐藏启动图标、`charAt(1)`=跳转无障碍设置、`charAt(2)`=抓应用图标、`charAt(3)`=申请设备管理器、`charAt(4)`=root 探测），与同家族变体形成地下构建器位掩码对照。
  * **身份伪装与组件名混淆**：无障碍服务 `com.syria.tel.cctu1` 与桌面 `app_name` 同取 `"Android"`，彻底省略 `android:description`（静态能力位 `canRetrieveWindowContent=False`、`canPerformGestures=False`、`isAccessibilityTool=False`，全局通配监听窗口）；核心 Activity 与服务类均以 `cctuN` 系列命名混淆。
* **核心代码与机制锚点**：
  * **冷启动死循环跳转**：`com.syria.tel.cctu7.onCreate()` / `onResume()` -> `cctu7.c()` -> `cctu7.b()` -> `cctu7$1.run()`（判定 `gp.charAt(1)=='1' && !cctu11.j` 拉起 `ACCESSIBILITY_SETTINGS`）。
  * **获权自隐藏与全事件窃密**：`com.syria.tel.cctu1.onServiceConnected()` -> `cctu1.a()`（禁用 `cctu7`）；`cctu1.onAccessibilityEvent()`（写入 `config<日期>.log` 并回传 `res/values/strings.xml` `@string/h="82.137.218.185"`）。
  * **二阶段载荷投递**：`cctu7$2.run()` 将 `res/raw` 内嵌安装包释放至 `base.apk` 并拉起安装。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Nation-State Mobile Malware Targets Syrians with COVID-19 Lures (Lookout, MalRadar 样本同源标识)](https://blog.lookout.com/nation-state-mobile-malware-targets-syrians-with-covid-19-lures)
* **真实下载样本**：
  * 样本来源：`MalRadar_2014_2021` 样本池
  * 样本 SHA-256：`4da62e68027d73abc9734b46b9dedd72fac2a529c7ad9cee5cc79e34979975ba`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SpyNote_4da62e68027d73ab.apk`
