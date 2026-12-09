# [sample] TOASTAMIGO 360 加固加壳变体伪装应用锁并硬编码无障碍分步诱导实测样本（com.goami.applocker / 1ecdaa38）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（360 加固壳隐蔽载荷 + 硬编码分步教学 + 旁路唤醒通道）
* **活跃时间与地区**：2017 年（MalRadar `2014–2021` 样本池 `MR_159`，同池同家族样本共 44 个；关联趋势科技 Toast Overlay 研究）· 面向英语用户的 Android 设备生态
* **涉事软件与样本**：伪装应用 `Smart AppLocker`（双启动别名均显示为 `Smart AppLocker`，宣称通用应用锁工具）；包名 `com.goami.applocker`（`targetSdkVersion=24`）；恶意家族 `TOASTAMIGO`；加壳壳层 `com.qihoo.util.StubApp1555239919`（配套 `7.0 MB` 加密载荷 `assets/slogan.gpt` 及多架构 `assets/libjiagu.so`、`libjiagu_a64.so`、`libjiagu_ls.so`、`libjiagu_x64.so`、`libjiagu_x86.so`）；无障碍服务类 `com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（定向监听 `com.miui.home`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.sec.android.app.launcher`、`com.bbk.launcher2`、`com.oppo.launcher`）；共现高危权限 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS`、`CAMERA`、`GET_TASKS` / `REAL_GET_TASKS`、`READ_PHONE_STATE`；SHA-256 `1ecdaa38b5bb203cc7684b4bb74f46a4433b778c58d0e7d581e10164f9b71298`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_1ecdaa38b5bb203c.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：360 加固加壳与双启动别名伪装入驻

* **行为序列与强迫交互**：
  1. 样本以常见应用锁工具 `Smart AppLocker` 的名义入驻设备，在清单中配置双启动别名：`LAUNCHER` 入口指向壳组件 `com.qihoo.util.StartActivity`（设置 `noHistory=true` 与 `excludeFromRecents=true` 隐藏最近任务痕迹），`MAIN` 入口指向 `com.goami.applocker.AppLocker.ApplicationListActivity`（`singleInstance`），两者共用桌面名称 `Smart AppLocker`。
  2. 真实业务代码（`com.goami.applocker.*` 与 `com.luna.powersaver.gp.*`）被完全剥离出 `classes.dex` 并加密封装于 `7.0 MB` 的 `assets/slogan.gpt` 文件中，仅在 `classes.dex` 保留 360 加固壳 `com.qihoo.util` 的 7 个引导类。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：冷启动解密加载与硬编码分步文字教学诱导

* **行为序列与强迫交互**：
  1. 正常设备冷启动后，壳入口 `StubApp1555239919` 调用 `libjiagu*.so` 解密 `assets/slogan.gpt` 并移交主界面 `ApplicationListActivity`；检测到无障碍未开启时，引用 `res/values/strings.xml` 中硬编码的分步路径教学文本诱导用户前往系统设置开启 `App Locker` 无障碍服务，资源中未见任何「取消」或「跳过」语义文案，亦无替代降级方案。
  2. 包内另包含透明主题 Activity `com.goami.applocker.accessibility.activity.InstallRecommandActivity` 与 `InterstitalActivity`（均配置 `Theme.Translucent.NoTitleBar` 与 `excludeFromRecents`），可在诱导流程中插入推荐安装或广告浮层；若用户未开启即返回，资源中预置对应的 Toast 提示文案再次催促。
  3. 在模拟器动态测试环境下，启动 `com.goami.applocker` 后因加固壳运行环境不兼容立即崩溃并弹出 `"Smart AppLocker keeps stopping"` 系统对话框，返回桌面后多次尝试唤起推荐页及服务页均未能完成渲染。
* **真实诱骗原话 / 界面文案**：

> **【应用内硬编码分步教学弹窗与 Toast 催权文案（静态资源 `res/values/strings.xml` 核验）】**
> * `"This device version is above Android 4.0.3 .Please Go Setting->AccessibilityService->App Locker and Open it."`（本设备版本高于 Android 4.0.3。请进入 设置->无障碍服务->App Locker 并将其打开。—— `alp_42447968_cmd_android_m_above`，L85）
> * `"Find Setting->AccessibilityService->App Locker and Open it."`（找到 设置->无障碍服务->App Locker 并将其打开。—— `alp_42447968_cmd_android_m_above_toast`，L235）
> * `"Accessibility"` / `"observe"`（无障碍 / 观察监听 —— `powersaver_title_accessibility_text` L136-L137、`powersaver_accessibility_observe_text` L111）

![阶段 2 实景（本机实拍）：TOASTAMIGO 加壳样本（1ecdaa38b5bb）真机模拟器 8 帧 UTG 实测记录，冷启动触发 Smart AppLocker keeps stopping 崩溃并返回桌面](../../../../assets/samples/android/1ecdaa38b5bb_utg_storyboard.png)

#### 阶段 3：系统无障碍列表弱化展示与完全控制授权目标页

* **行为序列与强迫交互**：
  1. 用户按分步指引进入系统 `android.settings.ACCESSIBILITY_SETTINGS` 列表页时，因无障碍服务 `MyAccessibilityServiceTmp` 未设独立 `android:label`，系统列表直接回退显示应用名 `Smart AppLocker`。
  2. 列表项与详情页展示 `res/xml/phone_accessibility.xml` 引用的弱化说明文本，将底层声明的全量窗口读取与按键过滤能力轻描淡写为「在 Android 4.0.3 及以上版本轻松锁定应用」，诱导用户通过系统终态完全控制确认弹窗完成授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表服务描述弱化文案（静态资源 `res/values/strings.xml` 核验）】**
> * `"The service for the purpose of Android 4.0.3 and above to lock apps easily."`（本服务用于在 Android 4.0.3 及以上版本轻松锁定应用。—— `accessibility_service_description`，L83）

![阶段 3 实景（同序列系统机制参照）：Android 系统无障碍设置列表及 Allow ... to have full control of your device? 终态完全控制确认弹窗交互参照（以 BetterLauncher 9 帧实测画面为例展示目标系统授权页结构）](../../../../assets/samples/android/69f1433daddd_utg_storyboard.png)

#### 阶段 4：旁路唤醒驻留与定向 OEM/安装器监听

* **行为序列与强迫交互**：
  1. 除应用主流程外，Manifest 额外声明导出服务 `com.luna.powersaver.gp.service.GuardService` 与广播接收器 `CPlusReceiver`（监听 `BOOT_COMPLETED`、`CONNECTIVITY_CHANGE`、`USB_STATE` 以及自定义 `com.luna.powersaver.gp.ACTION_CLOCK`、`ACTION_OPEN_RECORD`），构建独立于主界面的旁路后台唤醒通道。
  2. 一旦无障碍服务获权绑定，`MyAccessibilityServiceTmp` 即定向监听小米、vivo、OPPO、三星桌面启动器、系统设置、Google Play 商店与系统包安装器，配合 `SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`WRITE_SETTINGS` 与 `GET_TASKS` 实施界面覆盖、安装劫持与静默配置修改。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **360 加固壳与内存动态加载架构**：
  * `classes.dex` 仅包含 `com.qihoo.util` 命名空间下的 7 个壳类（包括 `com.qihoo.util.StubApp1555239919`、`QHDialog`、`QhJobService`、`StartActivity`、`LsActivity`、`SoService`、`CommonActivity`、`CommonService(exported=true)`、`CommonProvider(exported=true)`）。
  * 真实业务 DEX 代码以 `7.0 MB` 加密载荷 `assets/slogan.gpt` 存储，由 `assets/libjiagu.so`、`libjiagu_a64.so`、`libjiagu_ls.so`、`libjiagu_x64.so`、`libjiagu_x86.so` 在运行期解密加载，导致诱导弹窗点击回调、是否死循环重跳与获权后执行逻辑在静态 DEX 层被遮蔽。
* **无障碍配置与能力超配（`res/xml/phone_accessibility.xml`）**：
  * 服务声明：`com.goami.applocker.AppLocker.MyAccessibilityServiceTmp`（受 `BIND_ACCESSIBILITY_SERVICE` 保护，未设 `android:label`）。
  * 核心属性：`typeAllMask`、`canRetrieveWindowContent="true"`、`canRequestFilterKeyEvents="true"`、`canPerformGestures="false"`、`isAccessibilityTool="false"`、`android:description="@string/accessibility_service_description"`。
  * 定向监听包名（`packageNames`）：`com.miui.home`、`com.umiplus.screenlock`、`com.android.vending`、`com.android.settings`、`com.android.packageinstaller`、`com.google.android.packageinstaller`、`com.sec.android.app.launcher`、`com.bbk.launcher2`、`com.oppo.launcher`。
* **Manifest 关键组件与资源锚点**：
  * 入口及透明中间页：`com.qihoo.util.StartActivity`、`com.goami.applocker.AppLocker.ApplicationListActivity`、`com.goami.applocker.accessibility.activity.InstallRecommandActivity`、`InterstitalActivity`。
  * 旁路驻留组件：`com.luna.powersaver.gp.service.GuardService`、`CPlusReceiver`。
  * 硬编码资源锚点：`res/values/strings.xml` 第 `L83` 行（`accessibility_service_description`）、第 `L85` 行（`alp_42447968_cmd_android_m_above`）、第 `L235` 行（`alp_42447968_cmd_android_m_above_toast`）、第 `L111` / `L136-L137` 行（`powersaver_*`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Toast Overlay Weaponized to Install Android Malware in a Single Attack Chain（Trend Micro）](https://www.trendmicro.com/en_us/research/17/k/toast-overlay-weaponized-install-android-malware-single-attack-chain.html)
* **真实下载样本**：
  * SHA-256：`1ecdaa38b5bb203cc7684b4bb74f46a4433b778c58d0e7d581e10164f9b71298`
  * 本地载荷路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/TOASTAMIGO_1ecdaa38b5bb203c.apk`
